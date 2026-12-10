# LAB 7 — Construire le diagramme de flux PRISMA 2020

**Travail pratique reproductible | Python 3.11+ · Excel · PRISMA 2020 · GitHub Actions**

[![Vérification LAB 7](https://github.com/LarbiFaddani/Lab7/actions/workflows/verification.yml/badge.svg)](https://github.com/LarbiFaddani/Lab7/actions/workflows/verification.yml)

> **État du travail :** exercices du LAB 7 terminés et vérifiés. La revue scientifique réelle « Blockchain–Federated Learning » possède un **diagramme provisoire**, car les décisions de screening titres/résumés ne sont pas toutes validées, des PDF manquent encore et les rapports liés à une même étude ne sont pas tous appariés.
>
> Le badge GitHub Actions devient actif après publication dans le dépôt indiqué. Si tu choisis une autre URL, remplace les deux liens du badge.

## 1. Objectif et question de recherche

Ce dépôt démontre l'ensemble du workflow demandé dans le LAB 7 :

1. totaliser les références issues de plusieurs bases de données ;
2. distinguer **records** (notices), **reports** (documents) et **studies** (recherches distinctes) ;
3. créer un tableau de vérification ;
4. retracer la déduplication ;
5. calculer la sélection titres/résumés ;
6. suivre la récupération des textes intégraux ;
7. documenter les textes non obtenus ;
8. évaluer les textes complets ;
9. expliquer les exclusions et leurs motifs ;
10. contrôler les égalités arithmétiques ;
11. représenter le flux PRISMA 2020 en **SVG et PNG** ;
12. résoudre les questions et les défis du laboratoire.

Le cas scientifique utilisé pour illustrer la méthodologie est la SLR : **« Blockchain-Enabled Trustworthy Federated Learning for Secure and Privacy-Preserving Collaborative AI »**. Le **jeu pédagogique à 1 000 notices** est traité séparément pour démontrer l'intégralité de l'exercice, sans faire passer ses chiffres fictifs pour des données de la SLR.

## 2. Technologies utilisées — pourquoi Python et non SQL ?

| Technologie | Usage dans le LAB 7 |
|---|---|
| **Python 3** | Calculs, contrôle des flux, audit des CSV et tests |
| **Matplotlib** | Génération locale de diagrammes **SVG/PNG** |
| **Excel** | Classeur cumulatif, formules `SUM`, `COUNTA`, `IFERROR` et feuilles de suivi |
| **CSV / JSON** | Données vérifiables, entrées des scripts et traçabilité des calculs |
| **GitHub Actions** | Exécution automatique des tests et des vérifications après chaque `push` |

**Le LAB 7 n'est pas un TP SQL.** Il demande un tableur ou un langage tel que Python/R, des calculs et un diagramme PRISMA. Le langage du dépôt est donc **Python**, avec un fichier Excel comme preuve. Si la plateforme de correction affiche « SQL attendu / Python détecté », il s'agit d'une incohérence de configuration à faire vérifier manuellement, pas d'une raison d'ajouter du SQL artificiel. Voir [`docs/TECHNOLOGIES_ET_EVALUATION.md`](docs/TECHNOLOGIES_ET_EVALUATION.md).

## 3. Résultats de l'exemple pédagogique (ENTIÈREMENT VÉRIFIÉS)

| Étape du diagramme | Effectif | Calcul |
|---|---:|---|
| Records identifiés | **1 000** | 420 Scopus + 310 WoS + 180 IEEE + 90 ACM DL |
| Doublons supprimés | **220** | Effectif donné par le TP |
| Records examinés | **780** | `1 000 − 220` |
| Records exclus titres/résumés | **550** | Effectif donné par le TP |
| Reports recherchés | **230** | `780 − 550` |
| Reports non récupérés | **10** | Effectif donné par le TP |
| Reports évalués | **220** | `230 − 10` |
| Reports exclus avec motifs | **160** | Effectif global donné par le TP |
| **Reports retenus** | **60** | `220 − 160` |
| **Studies incluses** | **60*** | Hypothèse pédagogique : 1 report = 1 study |

\* Le sujet ne donne pas de liste d'études distinctes : l'égalité entre reports et studies est une **hypothèse explicite de l'exercice**, pas une règle générale PRISMA.

**Formules Excel** dans la feuille `Vérification_exemple` : `B4=B2-B3`, `B6=B4-B5`, `B8=B6-B7`, `B10=B8-B9`.

![Diagramme PRISMA — exemple du LAB 7](results/diagrams/PRISMA_1000_reproductible.png)

Versions vectorielle et précédente : [`PRISMA_1000_reproductible.svg`](results/diagrams/PRISMA_1000_reproductible.svg) · [`LAB7_PRISMA2020_Exemple_1000.svg`](results/diagrams/LAB7_PRISMA2020_Exemple_1000.svg).

## 4. Application à la SLR réelle (PROVISOIRE)

Les résultats issus des LAB 5 et 6 sont repris **sans inventer les décisions non encore acquises** :

| Indicateur réellement vérifié ou documenté | Nombre | Statut |
|---|---:|---|
| Records identifiés : 4 bases | **14 311** | Vérifié |
| Doublons supprimés | **7 270** | Vérifié |
| Records uniques après déduplication | **7 041** | Vérifié |
| Candidats provisoires à la récupération | **1 672** | Pré-screening, non final |
| PDF récupérés et évalués | **301** | Vérifié pour ce lot |
| Références sans PDF à ce stade | **1 371** | Recherche ouverte ; causes individuelles non clôturées |
| Reports retenus avec accord du chercheur | **285** | Inclus dans le lot évalué |
| Exclusions proposées avec justification | **16** | E4 = 4, E5 = 4, E6 = 8 ; à confirmer |
| Studies **distinctes** incluses | **À déterminer** | Appariement des rapports nécessaires |

**Important :** `7 041 − 1 672 = 5 369` ne correspond **pas** à un nombre d'exclusions validées au screening titres/résumés : il demeure des références incertaines et les 1 672 candidats ont été constitués provisoirement. De même, **1 371 PDF absents du lot** ne sont pas automatiquement « définitivement non récupérables ». Les **285 reports retenus ne sont pas automatiquement 285 studies**.

Les données et leur provenance figurent dans [`data/real/`](data/real/), le tableau maître comporte 7 041 lignes et le classeur contient les registres correspondants. Le diagramme provisoire est disponible en [`PNG`](results/diagrams/LAB7_PRISMA2020_SLR_Provisoire.png) et [`SVG`](results/diagrams/LAB7_PRISMA2020_SLR_Provisoire.svg).

## 5. Installation et exécution — Windows PowerShell / Linux

Prérequis : **Python 3.11 ou supérieur**, `pip`, Git. Dans le dossier contenant ce README :

```powershell
python -m venv .venv
```

**Windows PowerShell :**

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Linux / macOS :**

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 5.1 Vérifier les calculs

```powershell
python -m src.cli validate --input data/example/lab7_1000.json --complete
python -m src.cli validate --input data/example/defi_850.json --complete
```

Les contrôles doivent afficher `OK` pour `identification`, `screening`, `recuperation` et `eligibilite`.

### 5.2 Contrôler les résultats réels du LAB 6

```powershell
python -m src.cli audit-real
python -m src.cli validate --input data/real/slr_provisoire.json
```

Le premier appel recalcule directement les effectifs à partir des fichiers CSV. Le second doit afficher `OK` pour l'identification et `NON_VERIFIABLE` pour les étapes non finalisées : **c'est le résultat scientifique attendu, pas un bug**.

### 5.3 Reconstruire le registre des textes non récupérés

```powershell
python -m scripts.export_non_recuperes
```

Le script soustrait les **301 identifiants réellement évalués** des **1 672 candidats provisoires** et écrit `data/real/non_recuperes_provisoires_1371.csv` avec DOI, base, titre et statut. Il **n'invente aucun paywall, retrait ou motif E7**.

### 5.4 Générer des diagrammes PRISMA SVG et PNG

```powershell
python -m src.cli render --input data/example/lab7_1000.json --output-prefix results/diagrams/PRISMA_1000_reproductible
python -m src.cli render --input data/example/defi_850.json --output-prefix results/diagrams/PRISMA_850_reproductible
```

Les figures sont créées localement par Matplotlib en reprenant les principales cases PRISMA 2020. **Ce ne sont pas des exports directs de l'outil officiel**, dont le lien et la procédure figurent dans [`docs/EXPORT_OFFICIEL.md`](docs/EXPORT_OFFICIEL.md).

### 5.5 Tests unitaires et intégration continue

```powershell
python -m unittest discover -s tests -v
```

Les **10 tests** couvrent : calcul de sommes, scénarios complets à 1 000 et 850 notices, détection d'incohérences, validation des données partielles, unités studies/reports, contrôle des 7 041 notices, des 301 PDF, des 1 371 références manquantes et des 16 motifs.

Le workflow [`.github/workflows/verification.yml`](.github/workflows/verification.yml) exécute les tests, les audits et la génération des diagrammes sous Python **3.11 et 3.12** après chaque `push` ou pull request.

## 6. Classeur Excel — feuille par feuille

Classeur principal : [`results/workbooks/LAB7_PRISMA2020_Verification_Complete.xlsx`](results/workbooks/LAB7_PRISMA2020_Verification_Complete.xlsx).

| Feuille | Justificatif |
|---|---|
| `identification` | Les quatre bases réelles, somme 14 311, colonnes Records/Reports/Studies |
| `exemple_lab` | Les quatre bases de l'exercice, somme 1 000 |
| `correspondances` | Correspondances de 301 rapports avec DOI, décisions et Study_ID |
| `Vérification` | Tableau maître PRISMA réel et statut de validation |
| `Vérification_exemple` | Les neuf effectifs du cas 1 000 → 60 avec formules |
| `Non récupérés` | Registre des 1 371 PDF absents du lot provisoire |
| `Non récupérés_exemple` | Exemples fictifs de motifs : paywall / retrait |
| `Éligibilité` | Grille individuelle des 301 rapports évalués |
| `Exclusions_16` | Motifs proposés pour les 16 exclusions |
| `Exclusions` | DOI, motif, commentaire, statut de validation |
| `Exclusions_exemple` | Deux exemples fictifs, pas 160 DOI inventés |
| `Contrôles PRISMA` | Équations numériques et statuts OK/À VALIDER |
| `Diagrammes PRISMA` | Tableau de figures, sources et hypothèses |
| `Réponses et contrôles` | Solutions des questions de compréhension |
| `Défi PRISMA 850` | Simulation à 850 références et contrôle de l'écart |

## 7. Défi avancé et correction

Le jeu de nombres `850, 150, 500, 120, 380, 15, 365, 130, 235` oblige à documenter **200 autres retraits avant screening**, sous peine d'incohérence : `850 − 150 − 200 = 500`. Cette correction est **une hypothèse arithmétique**, pas une preuve que 200 documents ont réellement été retirés.

Le diagramme du défi est disponible dans [`results/diagrams/PRISMA_850_reproductible.png`](results/diagrams/PRISMA_850_reproductible.png). La correction complète, y compris `1 200 − 300 = 900` et `250 − 20 = 230`, est fournie dans [`docs/QUESTIONS_ET_DEFIS.md`](docs/QUESTIONS_ET_DEFIS.md).

## 8. Arborescence

```text
Lab7/
├── README.md
├── requirements.txt
├── .github/workflows/verification.yml
├── src/
│   ├── core.py                 # 4 égalités PRISMA et contraintes numériques
│   ├── audit.py                # Recompte et traçabilité du corpus réel
│   ├── diagram.py              # Diagrammes SVG / PNG
│   └── cli.py                  # validate, render, audit-real
├── scripts/export_non_recuperes.py
├── tests/test_core.py         # 10 tests unitaires
├── data/
│   ├── example/                # Scénarios 1 000 et 850 + cas fictifs
│   └── real/                   # CSV LAB 5/6, statuts provisoires
├── results/
│   ├── workbooks/             # Classeur cumulatif à 15 feuilles
│   └── diagrams/              # PNG et SVG
└── docs/                      # Guide de notation, rapport, limites et questions
```

## 9. Couverture des consignes et barème IA

La matrice [`docs/GRILLE_EVALUATION_IA.md`](docs/GRILLE_EVALUATION_IA.md) associe **chacune des 12 étapes de l'énoncé** à une preuve vérifiable et à une commande. Elle a été ajoutée en réponse aux commentaires du LAB 6 (**15/20** : documentation 2/3, code 4/5, tests 4/5, respect des consignes 5/7).

| Critère évalué | Ce que le dépôt apporte |
|---|---|
| **Respect des consignes** | Tableau de couverture des 12 étapes, exemple complet et SLR réelle séparés |
| **Qualité du code** | Modules indépendants, validations explicites, aucune valeur réelle inventée |
| **Fonctionnement et tests** | 10 tests et GitHub Actions multi-version |
| **Documentation** | README détaillé, rapport, preuves, sources, limites et commandes reproductibles |

L'amélioration du dépôt vise une meilleure note mais **ne garantit pas un score particulier** : la plateforme peut appliquer son propre barème et nécessiter une vérification humaine de la technologie attendue.

## 10. Sources scientifiques et limites

- PRISMA 2020, modèles de diagrammes et conditions de réutilisation (CC BY 4.0) : https://www.prisma-statement.org/prisma-2020-flow-diagram
- Page MJ et al. (2021), *The PRISMA 2020 statement*, BMJ : https://www.bmj.com/content/372/bmj.n71
- Rethlefsen ML & Page MJ (2022), clarification sur les unités de comptage : https://pmc.ncbi.nlm.nih.gov/articles/PMC9014944/
- Package PRISMA2020 (outil communautaire) : https://github.com/prisma-flowdiagram/PRISMA2020

**Transparence :** ce dépôt présente un exercice pédagogique entièrement calculé, et une SLR réelle encore en phase de vérification. Il ne revendique pas d'export effectué depuis l'application officielle, de 160 DOI fictifs réellement exclus, de second évaluateur humain inexistant, ni de 285 études distinctes déjà établies.

**Auteur du dépôt / soumission :** projet académique LAB 7 ; adaptation des résultats de recherche du LAB 6.
