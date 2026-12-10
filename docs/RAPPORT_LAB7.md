# Rapport de laboratoire — LAB 7 : PRISMA 2020

## Résumé

Ce laboratoire met en œuvre les étapes nécessaires à la préparation d'un diagramme PRISMA 2020 : identification, retrait des doublons, screening titres/résumés, récupération des textes, évaluation de l'éligibilité, motifs d'exclusion, inclusion et contrôles arithmétiques. Le jeu pédagogique complet permet de vérifier les calculs et de générer des diagrammes reproductibles. Les données de recherche Blockchain–Federated Learning illustrent les contraintes de traçabilité rencontrées dans une vraie SLR.

## 1. Identification des sources

Le jeu pédagogique contient 420 records Scopus, 310 WoS, 180 IEEE Xplore et 90 ACM DL : **1 000 records identifiés**. Le jeu réel comporte 3 751 Scopus, 2 416 WoS, 3 574 IEEE Xplore et 4 570 OpenAlex : **14 311 records identifiés**.

Le fichier `data/example/identification_bases.csv` et la feuille `exemple_lab` en donnent la preuve. `data/real/identification_bases.csv` fournit les quatre décomptes réels.

## 2. Records, Reports et Studies

- **Record** : notice bibliographique indexée, avec titre/résumé/DOI éventuels.
- **Report** : document présentant une étude (article de conférence, journal, prépublication, etc.) ; son PDF peut ne pas être récupéré.
- **Study** : étude scientifique sous-jacente, pouvant produire plusieurs rapports.

**Deux articles** présentant la même expérimentation peuvent représenter **deux Reports pour une seule Study**. La déduplication des records ne correspond pas à une déduplication automatique des studies.

## 3. Tableau de suivi

Le classeur `results/workbooks/LAB7_PRISMA2020_Verification_Complete.xlsx` contient les feuilles `Vérification` pour le corpus réel et `Vérification_exemple` pour les nombres pédagogiques. Il comprend également des correspondances bibliographiques et le statut de validation de chaque phase.

## 4. Déduplication

La phase de suppression des doublons conserve le compte unique : **1 000 − 220 = 780** records examinés dans l'exercice et **14 311 − 7 270 = 7 041** records uniques dans le corpus réel. Les notices sources sont conservées séparément pour permettre un audit.

## 5. Screening titres/résumés

**780 − 550 = 230** rapports candidats à la récupération. Les décisions préliminaires du corpus réel ne sont pas toutes validées ; aucun « nombre final d'exclusions au screening » n'a été dérivé des 1 672 candidats provisoires.

## 6. Récupération des textes intégraux

**230 − 10 = 220** rapports accessibles pour l'évaluation dans l'exercice. Dans la SLR, 301 PDF ont été récupérés dans un lot provisoire de 1 672 candidats ; 1 371 n'ont pas été trouvés à ce stade. Une absence de PDF n'est pas automatiquement une exclusion après éligibilité.

## 7. Registre « Non récupérés »

Le classeur et `data/real/non_recuperes_provisoires_1371.csv` identifient chaque référence du lot sans PDF avec DOI, base et titre. Aucun motif comme « paywall », « article retiré » ou « E7 » n'est attribué sans une preuve. Deux exemples fictifs de motifs figurent dans `data/example/non_recuperes_illustration.csv`.

## 8. Évaluation de l'éligibilité

Pour le jeu pédagogique : **220 rapports évalués**. Le jeu réel comprend une feuille `Éligibilité` contenant 301 rapports examinés et des colonnes de décision, justification et `Study_ID` pour le futur regroupement des publications liées.

## 9. Documentation des exclusions

**160 rapports exclus avec motifs** est un effectif pédagogique fourni par le sujet ; il n'existe pas de liste de 160 exclusions individuelles à inventer. Les deux lignes proposées dans l'énoncé sont conservées comme **exemples fictifs**.

Les données réelles proposent **16 exclusions** : E4 = 4 (contribution pertinente à la sécurité du FL insuffisante), E5 = 4 (études secondaires), E6 = 8 (contribution primaire évaluable ou type de publication non admissible). Ces propositions comportent une justification par article et une mention de validation humaine en attente.

## 10. Cohérence arithmétique

Quatre égalités vérifient le diagramme pédagogique :

```text
1 000 = 220 + 780
780 = 550 + 230
230 = 10 + 220
220 = 160 + 60
```

Les scripts lèvent une exception si une égalité n'est pas respectée. Par exemple, pour 950 identifiés et 200 doublons sans autre retrait, **750** records doivent être examinés, pas 800.

Dans le défi à 850 records, l'équation `850 = 150 + 200 + 500` nécessite **200 autres retraits avant screening**. Leur existence est hypothétique, et non un événement réel démontré.

## 11. Diagrammes SVG/PNG

Les fichiers de `results/diagrams` comprennent l'exemple à 1 000, le défi à 850 et une visualisation provisoire de la SLR réelle. `src/diagram.py` permet de recréer les deux diagrammes pédagogiques. Les figures **n'ont pas été exportées directement depuis l'interface officielle** : la procédure figure dans `EXPORT_OFFICIEL.md`.

## 12. Questions de compréhension et défis

Les réponses et les écarts sont consignés dans `QUESTIONS_ET_DEFIS.md`, notamment : 1 200 − 300 = 900 ; 250 − 20 = 230 **si 250 rapports sont recherchés et non déjà récupérés** ; la conservation des flux garantit traçabilité, absence de pertes et possibilité de reproduction.

## Résultats et limites

Le jeu pédagogique aboutit à **60 rapports inclus**, assimilés à **60 études par hypothèse**. Le corpus réel compte actuellement **285 rapports retenus parmi 301 évalués**, sous réserve de la confirmation des 16 exclusions proposées, du statut des PDF manquants et du regroupement des reports par study.

La reproductibilité technique est assurée par **10 tests unitaires** et des actions GitHub sur deux versions de Python. La validation scientifique du diagramme réel demeure une étape distincte.

## Bibliographie

- PRISMA 2020 Flow Diagram : https://www.prisma-statement.org/prisma-2020-flow-diagram
- PRISMA 2020 Statement, BMJ (2021) : https://www.bmj.com/content/372/bmj.n71
- Comptage records/reports/studies : https://pmc.ncbi.nlm.nih.gov/articles/PMC9014944/
