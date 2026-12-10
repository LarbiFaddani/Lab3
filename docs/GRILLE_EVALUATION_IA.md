# Guide de notation et preuves — LAB 7

Ce fichier vise à rendre **l'évaluation humaine ou automatisée** reproductible : pour chaque consigne, un chemin exact et un test possible sont fournis.

| Étape | Consigne officielle | Preuve principale | Vérification indépendante |
|---|---|---|---|
| 1 | Identification : 4 bases + somme | `data/example/identification_bases.csv`; feuille `exemple_lab` | `python -m src.cli validate --input data/example/lab7_1000.json --complete` |
| 2 | Distinguer records, reports, studies | `docs/RAPPORT_LAB7.md` §2 ; feuille `identification` | Comparer 3 unités distinctes dans l'Excel |
| 3 | Tableau `Vérification` | `results/workbooks/LAB7_PRISMA2020_Verification_Complete.xlsx` | Feuilles `Vérification`, `Vérification_exemple` |
| 4 | Déduplication : 1000−220=780 | `data/example/lab7_1000.json`; `src/core.py` | Test `test_example_complete_arithmetic` |
| 5 | Screening : 780−550=230 | `data/example/lab7_1000.json`; Excel | Contrôle `screening = OK` |
| 6 | Récupération : 230−10=220 | `data/example/lab7_1000.json` | Contrôle `recuperation = OK` |
| 7 | Feuille `Non récupérés` | Excel + `data/real/non_recuperes_provisoires_1371.csv` | `python -m scripts.export_non_recuperes` |
| 8 | Éligibilité : 220−160=60 | Feuille `Éligibilité` et `Vérification_exemple` | Contrôle `eligibilite = OK` |
| 9 | Feuille `Exclusions` et motifs | Excel, `data/real/exclusions_proposees_16.csv` | `python -m src.cli audit-real` |
| 10 | Quatre relations arithmétiques | Feuille `Contrôles PRISMA`, `src/core.py` | 10 tests dans `tests/test_core.py` |
| 11 | Diagramme SVG et PNG | `results/diagrams/PRISMA_1000_reproductible.svg` et `.png` | `python -m src.cli render ...` |
| 12 | Questions et défis | `docs/QUESTIONS_ET_DEFIS.md` et `docs/RAPPORT_LAB7.md` | Défi 850 : 200 retraits hypothétiques explicites |

## Ajustements faits suite à l'évaluation du LAB 6 (15/20)

**Respect des consignes (5/7 auparavant)** : toutes les étapes sont indexées ci-dessus, avec noms précis de fichiers et une distinction entre jeu d'exemple et données scientifiques.

**Qualité du code (4/5 auparavant)** : `core.py` pour calculs purs, `audit.py` pour la traçabilité, `diagram.py` pour la figure et `cli.py` pour l'exécution. Types et exceptions contrôlées. `null` signifie « non établi », et n'est jamais traité comme zéro.

**Fonctionnement/tests (4/5 auparavant)** : 10 tests exécutables hors Excel et CI sur deux versions de Python. Les diagrammes PNG et SVG se régénèrent depuis les JSON.

**Documentation (2/3 auparavant)** : README augmenté avec installation PowerShell/Linux, résultats, arborescence, formules, liens directs, provenance, limites, codes d'exclusion et sources PRISMA.

**Technologie SQL/Python :** voir `TECHNOLOGIES_ET_EVALUATION.md`. Cette alerte ne doit pas conduire à présenter le laboratoire comme une application SQL.

## Limites qui ne doivent pas être masquées

- Les **160 exclusions pédagogiques** sont un total fourni : seuls **deux exemples fictifs** de lignes sont fournis.
- L'exemple pédagogique suppose 1 rapport retenu = 1 étude distincte, mais cette égalité n'est **pas une règle**.
- Dans les données réelles, **1 672 candidats à la récupération** ne prouvent pas un screening titres/résumés terminé.
- Les **1 371 PDF absents** ne sont pas tous caractérisés par des tentatives de récupération définitives.
- Les **16 exclusions E4/E5/E6** sont proposées avec motifs mais demandent validation humaine.
- Les **285 rapports retenus** ne donnent pas encore un nombre d'études distinctes.
- Le diagramme n'a **pas été exporté directement** depuis le formulaire officiel PRISMA 2020.
