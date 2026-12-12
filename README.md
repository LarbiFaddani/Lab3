# LAB 3 — Stratégie de recherche bibliographique reproductible

![Tests](https://img.shields.io/badge/tests-19%20tests-blue) ![Python](https://img.shields.io/badge/Python-3.11%2B-informational) ![Recherche](https://img.shields.io/badge/Q0%20ex%C3%A9cut%C3%A9e%20(Lab4)%3B%20Q1--Q3%20non%20ex%C3%A9cut%C3%A9es-orange)

**Sujet doctoral :** *Blockchain-Enabled Trustworthy Federated Learning for Secure and Privacy-Preserving Collaborative AI*  
**Exercice pédagogique du LAB :** *Détection des vulnérabilités Android par intelligence artificielle*.

> **État de preuve — à lire avant l'évaluation :** les stratégies Q0–Q3 et QS sont élaborées et vérifiées localement. **Seule Q0 a été réellement exécutée** (22–24 novembre 2026, Scopus, WoS, IEEE Xplore, ACM DL et OpenAlex), avec les nombres de résultats documentés dans le dépôt Lab4 : voir `docs/recherches_reellement_executees_lab4.md` pour les limites (requêtes reconstruites, filtres non harmonisés, aucune Precision@10). **Q1, Q2, Q3 et QS ne sont pas exécutées**, et leurs champs empiriques restent vides. Le nombre **450** appartient au scénario **fictif fourni dans l'énoncé**. Le travail devient pleinement reproductible sur une plateforme après l'exécution documentée des requêtes, la sauvegarde des paramètres et, si autorisé, des exports réels.

## 1. Objectifs pédagogiques

1. Décomposer une question scientifique en concepts indépendants.
2. Développer les synonymes et variantes sans mélanger les dimensions.
3. Construire les groupes avec `OR` puis les combiner avec `AND`.
4. Employer guillemets, troncatures et jokers avec prudence.
5. Comparer les trois stratégies **large Q1**, **intermédiaire Q2**, **restrictive Q3**.
6. Tester les résultats, quantifier la pertinence exploratoire et conserver un journal reproductible.

L'ancienne requête de l'étudiant est conservée en **Q0**. Une requête complémentaire de **sensibilité à deux concepts** est proposée en **QS**.

## 2. Pourquoi cette version est plus complète que la première

| Critère examiné | Preuve dans ce dépôt |
|---|---|
| Respect de toutes les sections reçues | `docs/rapport_lab3.md`, `docs/matrice_conformite.md` |
| Code clair et maintenable | `lab3/strategy.py` et `lab3/cli.py` |
| Fonctionnement et tests | `tests/test_strategy.py`, `.github/workflows/tests.yml` |
| Documentation | Ce README, protocoles, journal CSV, registre Excel |
| Aucune donnée empirique inventée | `docs/statut_des_preuves.md`, `data/scenario_simule.csv` |
| Adaptation Scopus/WoS/IEEE/ACM | `docs/adaptations_bases.md` |

Ce tableau est une correspondance explicative inspirée du **barème antérieur LAB 6 (5/7, 4/5, 4/5, 2/3, total 15/20)**, pas une garantie de note au LAB 3.

## 3. Structure du dépôt

```text
Lab3_Recherche_Bibliographique_Reproductible/
├── README.md
├── .github/workflows/tests.yml
├── data/
│   ├── strategy_definitions.json       # Source unique des concepts et synonymes
│   ├── journal_recherches.csv           # 5 exécutions réelles de Q0 + modèles non exécutés
│   ├── grille_pertinence_vide.csv       # Grille réelle vide : 10 résultats par version
│   └── scenario_simule.csv             # Exemple hypothétique 450 résultats
├── docs/
│   ├── recherches_reellement_executees_lab4.md  # Preuves et limites des 5 exécutions de Q0
│   ├── rapport_lab3.md                  # Rapport académique complet
│   ├── protocole_experimentation.md     # Comment exécuter Q1/Q2/Q3
│   ├── adaptations_bases.md            # Scopus, WoS, IEEE, ACM
│   ├── matrice_conformite.md            # Lien consignes → preuves
│   ├── statut_des_preuves.md            # Faits / simulations / inconnues
│   └── sources_officielles.md           # URLs des documentations vérifiées
├── evidence/
│   ├── captures_reelles/               # Captures utilisateur à déposer si disponibles
│   └── exports_bibliographiques/        # Exports légaux si disponibles
├── lab3/
│   ├── strategy.py                     # Générateur et audit déterministes
│   └── cli.py                          # Interface en ligne de commande
├── queries/
│   ├── android_example/                # Exemple obligatoire du LAB
│   └── blockchain_fl/                 # Q0, Q1, Q2, Q3, QS et adaptations
├── results/
│   └── Tableau_Suivi_LAB3.xlsx         # 7 feuilles de travail et suivi
└── tests/test_strategy.py              # 19 tests unitaires
```

## 4. Question de recherche et concepts

> How can blockchain and distributed ledger technologies enhance security, privacy, and trustworthiness in federated learning-based collaborative AI systems?

- **C1 — Technologie :** Blockchain / Distributed Ledger Technology.
- **C2 — Méthode :** Federated Learning et variantes.
- **C3 — Objectifs :** Security / Privacy / Trust.

Pourquoi ces trois concepts ? Parce qu'ils représentent des dimensions indépendantes ; `OR` élargit à l'intérieur d'une dimension, et `AND` oblige leur présence conjointe. Le vocabulaire détaillé figure dans `data/strategy_definitions.json` et `docs/rapport_lab3.md`.

## 5. Requêtes principales

Les expressions complètes sont fournies dans `queries/blockchain_fl/`.

**Q0 — Requête initialement soumise :**

```text
("blockchain" OR "distributed ledger")
AND ("federated learning" OR "federated machine learning")
AND ("security" OR "privacy" OR "trust" OR "data integrity" OR "poisoning attack")
```

**Q1 — Large :** synonymes étendus, incluant les variantes de blockchain, FL et propriétés de confiance.  
**Q2 — Intermédiaire :** vocabulaire plus ciblé et retrait de termes potentiellement ambigus.  
**Q3 — Restrictive :** termes fondamentaux et champs titre/résumé/mots-clés de Scopus.  
**QS — Sensibilité :** seulement blockchain + FL, pour rechercher les études pertinentes qui ne mentionnent pas C3 dans les champs indexés.

**Important :** l'ordre présumé de largeur n'est pas un résultat mesuré. On ne peut pas affirmer que Q2 est plus précise, ou Q3 meilleure, sans tests contrôlés.

## 6. Exécuter les contrôles locaux

Aucune installation de bibliothèque tierce n'est nécessaire : **Python 3.11+** suffit.

```bash
python -m lab3 list
python -m lab3 validate
python -m lab3 export-queries --out queries
python -m lab3 audit --csv data/journal_recherches.csv
python -m unittest discover -s tests -v
```

`validate` vérifie les groupes, les parenthèses et les champs de recherche **localement**. Il ne teste **pas** l'exécution de la syntaxe sur les sites propriétaires. `audit` refuse des nombres empiriques pour une exécution marquée `NON_EXECUTEE` ; pour une exécution `EXECUTEE`, il exige la date, les champs, les filtres et le nombre de résultats, et vérifie la cohérence de la Precision@N si elle est renseignée.

Les tests sont également lancés par GitHub Actions sur Python 3.11 et 3.12.

## 7. Tests de pertinence — protocole de terrain

Sur Scopus ou Web of Science, procéder sur les requêtes dans l'ordre Q1, Q2, Q3 :

1. Copier exactement l'équation du fichier correspondant.
2. Confirmer les champs, la langue, la période de publication et les autres filtres.
3. Exécuter la requête et noter **date/heure + nombre de résultats**, sans modification a posteriori.
4. Conserver, si autorisé, l'historique de recherche et un export bibliographique.
5. Examiner les **10 premiers résultats réels**, avec leurs titres/DOI dans `grille_pertinence_vide.csv` ; documenter aussi les cas incertains.
6. Calculer **Précision@10 = (nombre pertinent) / 10 × 100**, en précisant que cet échantillon ordonné n'est pas représentatif de tous les résultats.
7. Documenter les variantes testées et justifier le compromis couverture/précision.

Le scénario **450 articles**, cité dans l'énoncé Android, est illustratif ; aucun nombre empirique n'a été ajouté au journal.

## 8. Adaptations techniques des bases

- **Scopus :** enveloppe `TITLE-ABS-KEY(...)` pour titre/résumé/mots-clés.
- **Web of Science :** enveloppe `TS=(...)`, qui inclut également Keywords Plus selon la collection.
- **IEEE Xplore :** utiliser les opérateurs et la recherche avancée/Command Search ; noter exactement le champ sélectionné et tester la syntaxe dans l'interface.
- **ACM DL :** utiliser l'interface Advanced Search et ses filtres ; conserver la chaîne acceptée et les réglages appliqués.

Les modèles génériques fournis pour IEEE/ACM ne sont **pas** présentés comme des syntaxes officiellement exécutées. Voir `docs/adaptations_bases.md`.

## 9. Tableau Excel, résultats et preuves

`results/Tableau_Suivi_LAB3.xlsx` comprend : **Sommaire**, **Concepts**, **Requetes**, **Journal**, **Grille_10**, **Simulation**, **Conformite**. Les cellules réservées aux observations réelles restent vides. La simulation est sur une feuille distincte, identifiée explicitement comme fictive.

- Ne pas transformer 450 (simulation Android) en résultat Scopus réel.
- Ne pas utiliser des captures d'écran fabriquées.
- Renseigner les paramètres exacts de la plateforme ; ils déterminent la reproductibilité.

## 10. Limites et méthode scientifique

Les acronymes `FL`, `DLT`, `DP`, `AI` sont ambigus hors contexte ; certaines variantes lexicales produisent du bruit. `collaborative learning` peut désigner l'enseignement. Les jokers et les guillemets ne sont pas portables tels quels entre toutes les interfaces. La comparaison Q1/Q2/Q3 est donc un protocole expérimental, non une conclusion préétablie.

Pour la littérature systématique, PRISMA-S recommande de communiquer les requêtes **exactement exécutées**, les dates, les limites et les sources. Voir `docs/sources_officielles.md`.

## 11. Limite de responsabilité des données

Ce dépôt prouve la **préparation technique** d'une recherche reproductible, et non une exécution autonome des bases bibliographiques commerciales. Avant une soumission qui demande des résultats réels, compléter le journal et joindre les preuves d'exécution.

**Rapport complet :** `docs/rapport_lab3.md`.  **Checklist :** `docs/matrice_conformite.md`.  **Comment remplir le journal :** `docs/protocole_experimentation.md`.
