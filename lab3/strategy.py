"""Moteur déterministe de requêtes. Aucun accès réseau; aucun résultat scientifique inventé."""
from __future__ import annotations
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATAFILE = ROOT / 'data' / 'strategy_definitions.json'
VERSIONS = {'Q1':'wide', 'Q2':'medium', 'Q3':'narrow'}


def load_definitions(path: Path = DATAFILE) -> dict:
    data = json.loads(path.read_text(encoding='utf-8'))
    validate_definitions(data)
    return data


def quote_term(term: str) -> str:
    """Encadre d'apostrophes doubles les expressions à plusieurs mots ou à trait d'union."""
    if any(ch in term for ch in ['"', '\n', '\r']):
        raise ValueError(f'Terme de recherche non pris en charge: {term!r}')
    if ' ' in term or '-' in term:
        return f'"{term}"'
    return term


def group(terms: list[str]) -> str:
    if not terms or any(not t.strip() for t in terms):
        raise ValueError('Un groupe doit contenir au moins un terme non vide.')
    if len(terms) != len(set(t.casefold() for t in terms)):
        raise ValueError('Un groupe contient des synonymes dupliqués.')
    return '(' + ' OR '.join(quote_term(t) for t in terms) + ')'


def query(topic: str, version: str, platform: str = 'generic', *, definitions: dict | None = None) -> str:
    """Les adaptations IEEE/ACM génériques restent des modèles NON testés sur plateforme."""
    data = definitions if definitions is not None else load_definitions()
    if topic not in data:
        raise ValueError(f'Topic inconnu: {topic}')
    if version not in VERSIONS and version not in ('Q0','QS'):
        raise ValueError(f'Version inconnue: {version}')
    if platform not in ('generic', 'scopus', 'wos'):
        raise ValueError('Seuls generic, scopus et wos possèdent une génération validée structurellement.')
    obj = data[topic]
    if version == 'Q0':
        if topic != 'blockchain_fl':
            raise ValueError('Q0 est la requête originale du sujet doctoral.')
        groups = ['(' + ' OR '.join('\"' + term + '\"' for term in obj['original'][c['id']]) + ')' for c in obj['concepts']]
    else:
        field = VERSIONS.get(version, 'medium')
        active_concepts = obj['concepts'][:2] if version == 'QS' else obj['concepts']
        groups = [group(c[field]) for c in active_concepts]
    body = '\nAND\n'.join(groups)
    if platform == 'generic':
        return body
    if platform == 'scopus':
        return 'TITLE-ABS-KEY(\n' + '\n'.join('  '+line for line in body.splitlines()) + '\n)'
    return 'TS=(\n' + '\n'.join('  '+line for line in body.splitlines()) + '\n)'


def validate_definitions(data: dict) -> None:
    for topic, obj in data.items():
        concepts = obj.get('concepts')
        if not isinstance(concepts, list) or len(concepts) != 3:
            raise ValueError(f'{topic}: exactement 3 concepts requis')
        if [x.get('id') for x in concepts] != ['C1','C2','C3']:
            raise ValueError(f'{topic}: IDs conceptuels attendus C1/C2/C3')
        for c in concepts:
            for v in VERSIONS.values():
                terms=c.get(v)
                if not isinstance(terms,list):
                    raise ValueError(f'{topic}: {c["id"]}/{v} manquant')
                group(terms)


def balanced_boolean(s: str, expected_groups: int = 3) -> bool:
    """Contrôle structurel simple, pas un parseur des plateformes externes."""
    if s.count('"') % 2 != 0:
        return False
    inner=s
    if s.startswith('TITLE-ABS-KEY(') or s.startswith('TS=('):
        inner=s[s.index('(')+1:-1]
    if not inner.strip().startswith('(') or len(re.findall(r'\n\s*AND\s*\n', inner)) != expected_groups-1:
        return False
    depth=0
    for ch in inner:
        depth += 1 if ch=='(' else -1 if ch==')' else 0
        if depth<0:return False
    return depth==0 and ' OR ' in s and ' NOT ' not in s


def export_queries(folder: Path, data: dict | None = None) -> list[Path]:
    defs = data if data is not None else load_definitions()
    emitted=[]
    for topic in defs:
        for version in (['Q0','Q1','Q2','Q3','QS'] if topic=='blockchain_fl' else ['Q1','Q2','Q3']):
            platforms=['generic','scopus','wos'] if topic=='blockchain_fl' else ['generic','scopus']
            for platform in platforms:
                txt=query(topic,version,platform,definitions=defs)+'\n'
                path=folder/topic/f'{version}_{platform}.txt'
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_text(txt,encoding='utf-8')
                emitted.append(path)
    return emitted


REQUIRED_JOURNAL_COLUMNS = [
    'execution_id','topic','database','query_version','query_file',
    'status','date_heure_iso','champs','filtres','nombre_resultats',
    'n_evalues','n_pertinents','precision_at_n','export_fichier','notes'
]

def audit_journal(filename: Path) -> list[str]:
    """Erreurs bloquantes de saisie; NON_EXECUTEE est autorisé et ne simule aucun résultat."""
    errors=[]
    with filename.open(encoding='utf-8-sig',newline='') as fd:
        reader=csv.DictReader(fd)
        if not reader.fieldnames or not set(REQUIRED_JOURNAL_COLUMNS).issubset(reader.fieldnames):
            return ['Colonnes du journal incomplètes.']
        ids=set()
        for no,row in enumerate(reader,start=2):
            key=row['execution_id'].strip()
            if not key or key in ids: errors.append(f'Ligne {no}: identifiant vide ou dupliqué')
            ids.add(key)
            status=row['status'].strip()
            if status not in ('NON_EXECUTEE','EXECUTEE'):
                errors.append(f'Ligne {no}: statut non reconnu')
                continue
            counts=['nombre_resultats','n_evalues','n_pertinents']
            if status=='NON_EXECUTEE':
                if any(row.get(k,'').strip() for k in counts+['precision_at_n','date_heure_iso']):
                    errors.append(f'Ligne {no}: données empiriques remplies alors que NON_EXECUTEE')
            else:
                if not row['date_heure_iso'].strip() or not row['champs'].strip() or not row['filtres'].strip():
                    errors.append(f'Ligne {no}: contexte de recherche incomplet')
                try:
                    total=int(row['nombre_resultats'])
                    if total<0: errors.append(f'Ligne {no}: nombre de résultats négatif')
                    n_raw,rel_raw,recorded=row['n_evalues'].strip(),row['n_pertinents'].strip(),row['precision_at_n'].strip()
                    if not (n_raw or rel_raw or recorded):
                        continue  # recherche exécutée, Precision@N pas encore évaluée : autorisé
                    n,rel=int(n_raw),int(rel_raw)
                    if n<0 or rel<0 or rel>n or n>total:
                        errors.append(f'Ligne {no}: nombres non cohérents')
                    expected=round(rel/n*100,2) if n else None
                    if expected is None and recorded:
                        errors.append(f'Ligne {no}: division par zéro')
                    elif expected is not None and (not recorded or abs(float(recorded)-expected)>.011):
                        errors.append(f'Ligne {no}: précision incorrecte (attendu {expected})')
                except (ValueError, TypeError):
                    errors.append(f'Ligne {no}: nombre ou précision invalide')
    return errors
