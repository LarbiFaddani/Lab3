# Matrice des consignes et preuves — LAB 3

Cette matrice permet à l'évaluateur de vérifier exactement où chaque consigne du LAB 3 est traitée. Elle reprend les **11 sections transmises**.

| # | Section de l'énoncé | Preuve précise | Statut |
|---:|---|---|---|
| 1 | Introduction et prérequis | `README.md` §1 et `docs/rapport_lab3.md` §I | Documenté |
| 2 | Analyse question → concepts | `docs/rapport_lab3.md` §II | Documenté |
| 3 | Identification des trois concepts | `docs/rapport_lab3.md` §III et JSON | Documenté |
| 4 | Mots-clés / synonymes / acronymes | `docs/rapport_lab3.md` §IV et JSON | Documenté |
| 5 | OR / AND / NOT | `docs/rapport_lab3.md` §V et `tests/test_strategy.py` | Testé localement |
| 6 | Guillemets et expressions | `docs/rapport_lab3.md` §VI | Documenté |
| 7 | Troncatures / jokers | `docs/rapport_lab3.md` §VI et `docs/adaptations_bases.md` | Documenté et rectifié |
| 8 | Groupes de concepts parenthésés | `queries/`, `lab3/strategy.py` | Testé localement |
| 9 | Requête large initiale / AND | `queries/blockchain_fl/Q1_generic.txt`; Android/Q1 | Construit |
| 10 | Test Scopus et appréciation des résultats | `docs/protocole_experimentation.md`, journal et grille | **Q0 exécutée sur 5 bases (Lab4, voir `docs/recherches_reellement_executees_lab4.md`) ; Q1–Q3 : tests en ligne à effectuer** |
| 11 | Requêtes intermédiaire/restrictive | `queries/blockchain_fl/Q2_scopus.txt`, `Q3_scopus.txt` | Construit, exécution à effectuer |

## Correspondance avec le barème antérieur LAB 6

Barème **observé** du LAB 6 (et non une grille officielle garantie pour LAB 3) :

| Rubrique | Résultat antérieur | Actions mises en place |
|---|---:|---|
| Respect des instructions | 5/7 | Traçabilité consigne→preuve, conservation Android et étude doctorale |
| Qualité du code | 4/5 | Fonctions Python réutilisables, validations et CLI |
| Tests / fonctionnement | 4/5 | 19 tests locaux + CI Python 3.11/3.12, audit des données |
| Documentation | 2/3 | Rapport, README, protocoles, journal, références |
| **Note de référence** | **15/20** | Aucune promesse de note au LAB 3 |

**Point de vigilance :** le précédent LAB 6 a reçu une alerte « SQL attendu, Python détecté ». Le LAB 3 transmis décrit surtout une **méthodologie de recherche bibliographique avec navigateur**. Le code Python livré ici est un outil auxiliaire de reproductibilité, non un langage de requêtage SQL et non une substitution à Scopus. Cela est explicitement indiqué pour éviter l'ambiguïté.

## Compléments recommandés avant soumission

1. Exécuter Q1/Q2/Q3 sur une base réellement accessible et documenter les résultats observés.
2. Enregistrer la date, les filtres, le mode et le nombre de résultats de chaque exécution.
3. Remplir la grille des 10 premiers résultats et la précision@10 réelle.
4. Ajouter les captures et les fichiers exportés dans `evidence/` si les règles de la base le permettent.
5. Vérifier que les fichiers générés par le code correspondent aux requêtes réellement employées (et conserver les variantes adaptées le cas échéant).
