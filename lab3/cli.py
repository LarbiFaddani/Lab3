"""CLI du labo: génération, contrôle structurel et audit d'un journal éditable."""
import argparse
from pathlib import Path
from .strategy import ROOT,load_definitions,query,balanced_boolean,export_queries,audit_journal

def main(argv=None):
    parser=argparse.ArgumentParser(description='Outils LAB 3 — stratégie de recherche reproductible')
    subs=parser.add_subparsers(dest='command',required=True)
    subs.add_parser('validate',help='Valider les concepts et la syntaxe booléenne locale')
    subs.add_parser('list',help='Afficher les versions et périmètres')
    export=subs.add_parser('export-queries',help='Générer toutes les équations texte')
    export.add_argument('--out',type=Path,default=ROOT/'queries')
    audit=subs.add_parser('audit',help='Contrôler la cohérence du journal CSV')
    audit.add_argument('--csv',type=Path,default=ROOT/'data/journal_recherches.csv')
    args=parser.parse_args(argv)
    if args.command=='validate':
        defs=load_definitions()
        n=0
        for topic in defs:
            for version in (['Q0','Q1','Q2','Q3','QS'] if topic=='blockchain_fl' else ['Q1','Q2','Q3']):
                for platform in ['generic','scopus','wos']:
                    q=query(topic,version,platform,definitions=defs)
                    if not balanced_boolean(q,2 if version=='QS' else 3):
                        raise SystemExit(f'ERREUR: {topic}/{version}/{platform}')
                    n+=1
        print(f'OK : {n} requêtes correctement structurées (validation locale, pas recherche web).')
    elif args.command=='list':
        for topic,obj in load_definitions().items():
            print(f'{topic}: {obj["title"]} — ' + ('Q0 Q1 Q2 Q3 QS' if topic=='blockchain_fl' else 'Q1 Q2 Q3'))
    elif args.command=='export-queries':
        result=export_queries(args.out)
        print(f'{len(result)} fichiers écrits dans {args.out}')
    else:
        errors=audit_journal(args.csv)
        if errors:
            for err in errors:print('ERREUR:',err)
            raise SystemExit(1)
        print('OK : journal cohérent. Un statut NON_EXECUTEE ne constitue pas une recherche réalisée.')

if __name__=='__main__':main()
