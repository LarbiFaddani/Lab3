# Rapport scientifique — LAB 3 : Construire une stratégie bibliographique reproductible

**Sujet doctoral :** Blockchain-Enabled Trustworthy Federated Learning for Secure and Privacy-Preserving Collaborative AI  
**Document de travail :** version 1.0 (10 décembre 2026)  
**État :** stratégie construite, validation logique locale effectuée ; exécutions sur bases bibliographiques à documenter.

## Résumé

Ce travail explicite une stratégie de recherche bibliographique visant les approches qui intègrent blockchain / Distributed Ledger Technology (DLT) et Federated Learning (FL) pour renforcer security, privacy, trust ou trustworthiness. Une recherche initale Q0 est conservée, puis trois versions sont conçues : large Q1, intermédiaire Q2 et restrictive Q3. Une recherche de sensibilité QS à deux concepts teste l'effet de rendre le troisième concept obligatoire. Les équations sont disponibles dans des fichiers texte et leurs termes sont centralisés dans un JSON. Un protocole d'exécution, un journal de résultats vide et une grille de sélection fournissent les instruments permettant un test reproductible, sous réserve d'accès aux bases scientifiques.

**Mots-clés :** Blockchain; Federated Learning; Distributed Ledger Technology; Security; Privacy; Trust; Literature Search; PRISMA-S.

## I. Introduction et prérequis

Les revues systématiques requièrent une identification transparente des publications pertinentes. Une recherche dépend des mots-clés retenus, des champs interrogés, des règles de recherche propres à la plateforme et des filtres. Une stratégie « reproductible » doit rendre ces décisions visibles et conserver l'équation effectivement exécutée, les dates et les effectifs. Ce LAB 3 est réalisable avec un navigateur et un accès approprié à Scopus, Web of Science, IEEE Xplore ou ACM Digital Library. Python est un **outil complémentaire** de mise en forme et de validation : son exécution ne remplace pas une recherche dans une base bibliographique.

## II. Analyse de la question de recherche

**Question principale :** How can blockchain and distributed ledger technologies enhance security, privacy, and trustworthiness in federated learning-based collaborative AI systems?

Sous-questions : (RQ1) quelles architectures FL + blockchain ? (RQ2) quels mécanismes protègent intégrité, confidentialité et confiance ? (RQ3) comment ces systèmes sont-ils évalués ?

**Chaîne de construction :** question scientifique → concepts autonomes → vocabulaire de chaque concept → groupe OR par concept → combinaison AND → équation adaptée à la base → test et journal.

Il est important de ne pas construire le troisième concept autour d'un seul verbe (`detection`), car un article peut traiter de mitigation, prevention, integrity, robustness ou verification plutôt que detection.

## III. Identification des concepts principaux

| ID | Concept | Définition conceptuelle | Pourquoi le conserver ? |
|---|---|---|---|
| C1 | Blockchain / Distributed Ledger Technology | Registre distribué et infrastructures associées, y compris pour l'intégrité et la traçabilité | Matérialise la composante technologique de confiance |
| C2 | Federated Learning / Federated Machine Learning | Entraînement collaboratif de modèles en laissant les données brutes chez les participants, sous réserve des caractéristiques de l'architecture | Matérialise le paradigme d'apprentissage |
| C3 | Security / Privacy / Trust / Trustworthiness | Confidentialité, défense contre attaques, intégrité, robustesse et auditabilité pertinentes pour FL | Permet de cibler les objectifs scientifiques de la thèse |

`Blockchain security` est une combinaison de C1 et C3, pas un terme conceptuel exclusif ; il ne doit pas remplacer les groupes indépendants.

## IV. Définition des mots-clés, synonymes et variantes

| Concept | Terme principal | Synonymes ou termes associés | Variantes et mises en garde |
|---|---|---|---|
| C1 | blockchain | distributed ledger; distributed ledger technology; blockchain technology | DLT, block-chain : tester la pertinence avant d'ajouter les formes abrégées |
| C2 | federated learning | federated machine learning; federated deep learning; decentralized/decentralised federated learning; collaborative learning | FL, FML, DFL : fort risque d'ambiguïté pour les acronymes courts ; collaborative learning peut désigner l'éducation |
| C3 | security / privacy / trust | secure; privacy-preserving; trustworthiness; trustworthy; robustness; data integrity; secure aggregation; poisoning attack; differential privacy | DP et PPFL sont des acronymes à contextualiser ; `trust*` couvre des dérivés, mais peut ajouter du bruit |

La liste comprend des **termes associés** et non uniquement des synonymes stricts : `poisoning attack` est un sous-problème de sécurité, et `secure aggregation` est une technique spécifique. Ces choix doivent être justifiés et évalués. Les synonymes sont à confirmer par l'inspection de titres/résumés d'articles connus, par l'expertise disciplinaire et par des vocabulaires contrôlés pertinents.

## V. Opérateurs booléens et parenthèses

Un groupe est défini par une disjonction de synonymes, par exemple `(blockchain OR "distributed ledger")`. `OR` augmente potentiellement la couverture. Les concepts sont associés par `AND` : un résultat doit satisfaire C1 **et** C2 **et** C3 dans les champs interrogés. Les parenthèses préviennent toute ambiguïté de précédence. `NOT` peut exclure involontairement une publication pertinente mentionnant un terme exclu dans un contexte comparatif ; il n'apparaît pas dans Q0–Q3 ni QS.

## VI. Guillemets, troncatures et jokers

Les expressions multi-mots sont encadrées par `"..."`, par exemple `"federated learning"` et `"distributed ledger"`. Cependant, certaines plateformes normalisent ou élargissent les expressions ; il faut vérifier les règles spécifiques.

- **Troncature :** `vulnerabilit*` permet généralement de couvrir plusieurs formes de vulnerability / vulnerabilities, selon le moteur et les règles d'indexation.
- **Joker un caractère :** Web of Science utilise `?` pour **exactement un caractère** (ex. `wom?n` → woman/women).
- **Joker zéro ou un caractère :** Web of Science utilise `$` (ex. `colo$r` → color/colour).
- **Correction de l'exemple pédagogique :** `colou?` ne peut pas être présenté comme une équivalence fiable de `color` et `colour` avec un joker d'exactement un caractère : `color` ne commence pas par `colou`. Utiliser `colo$r` sur WoS ou `(color OR colour)`.
- **Attention aux guillemets et jokers :** leur interaction varie selon la plateforme ; ne jamais supposer un comportement universel.

Sources : documentation officielle WoS, https://webofscience.zendesk.com/hc/en-us/articles/25350084904721-Search-Rules ; IEEE, https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-tips/.

## VII. Construction des groupes de concepts

### C1 — Blockchain (version intermédiaire)

```text
(blockchain OR "distributed ledger" OR "distributed ledger technology")
```

### C2 — Federated Learning (version intermédiaire)

```text
("federated learning" OR "federated machine learning" OR "federated deep learning")
```

### C3 — Security / Privacy / Trust (version intermédiaire)

```text
(security OR secure OR privacy OR "privacy-preserving" OR trust OR trustworthiness OR robustness OR "secure aggregation" OR "poisoning attack")
```

Le code du projet maintient tous les termes dans `data/strategy_definitions.json` pour éviter les divergences accidentelles entre versions.

## VIII. Combinaison AND et première requête

### Q0 — Stratégie originale soumise par le doctorant

```text
("blockchain" OR "distributed ledger")
AND
("federated learning" OR "federated machine learning")
AND
("security" OR "privacy" OR "trust" OR "data integrity" OR "poisoning attack")
```

Cette requête est une base pertinente. Limites : absence de versions élargies et restrictives, peu de synonymes ciblés, pas de champ de plateforme explicite et pas de journal de recherche daté.

### Q1 — Requête large

```text
(blockchain OR "block-chain" OR "distributed ledger" OR "distributed ledger technology" OR DLT)
AND
("federated learning" OR "federated machine learning" OR "federated deep learning" OR "decentralized federated learning" OR "decentralised federated learning" OR "collaborative learning")
AND
(security OR secure OR privacy OR "privacy-preserving" OR trust OR trustworthiness OR trustworthy OR robustness OR "data integrity" OR "secure aggregation" OR "poisoning attack" OR "differential privacy")
```

**Hypothèse :** Q1 peut identifier davantage d'études mais inclure plus de faux positifs. À vérifier par test.

### QS — Sensibilité C1 + C2

La stratégie QS retire provisoirement C3 pour identifier les études blockchain + FL qui décrivent des mécanismes de sécurité avec des termes atypiques. QS est une **analyse complémentaire**, pas une preuve de couverture totale. Le fichier d'équation est `queries/blockchain_fl/QS_scopus.txt`.

## IX. Test initial et appréciation de la pertinence

**Protocole à exécuter :** pour chaque version, sur la même plateforme et avec les mêmes filtres, noter la chaîne exacte, le nombre d'articles, la date, les champs et les exports. Lire les titres et résumés des 10 premières notices. Classer chaque notice `pertinent`, `non pertinent` ou `incertain` et justifier les non-pertinences. La pertinence observée parmi les dix premiers documents peut être estimée par `precision@10 = pertinents_sur_10 / 10 × 100`.

**Simulation de l'énoncé Android :** 450 résultats *supposés*. Un second exemple pédagogique suppose 7 pertinents sur 10, soit 70 %. Ni 450 ni 70 % ne sont présentés comme des observations Scopus. L'examen des seuls premiers résultats est dépendant de l'ordre de pertinence calculé par la plateforme ; il ne mesure pas le rappel ni la précision globale. Une analyse plus robuste peut prendre un échantillon aléatoire prédéfini et une liste de publications de référence (*seed set*).

| Version | Nombre de résultats réels | n examinés | n pertinents | Précision observée | État |
|---|---:|---:|---:|---:|---|
| Q1 large | — | — | — | — | À exécuter |
| Q2 intermédiaire | — | — | — | — | À exécuter |
| Q3 restrictive | — | — | — | — | À exécuter |
| QS sensibilité | — | — | — | — | À exécuter |

## X. Ajustement : intermédiaire et restrictive

### Q2 — Intermédiaire

```text
(blockchain OR "distributed ledger" OR "distributed ledger technology")
AND
("federated learning" OR "federated machine learning" OR "federated deep learning")
AND
(security OR secure OR privacy OR "privacy-preserving" OR trust OR trustworthiness OR robustness OR "secure aggregation" OR "poisoning attack")
```

Par rapport à Q1, on réduit les formes génériques ou ambiguës, notamment `DLT` et `collaborative learning`. On ne peut pas affirmer qu'une précision accrue est démontrée sans comparer les résultats effectifs.

### Q3 — Restrictive (Scopus)

```text
TITLE-ABS-KEY(
  (blockchain)
  AND
  ("federated learning")
  AND
  (security OR privacy OR trust)
)
```

Cette version possède moins d'alternatives et privilégie les champs Scopus. Le document montre aussi la syntaxe équivalente de champ pour WoS (`TS=`). Comparer **sur des champs identiques ou comparables** : si l'on compare une recherche partout dans le texte avec une recherche sur titre/résumé/mots-clés, l'effet observé ne dépend pas seulement du vocabulaire.

### Tableau d'évolution

| Aspect | Q0 originale | Q1 large | Q2 intermédiaire | Q3 restrictive |
|---|---|---|---|---|
| C1 | 2 termes | 5 termes | 3 termes | 1 terme |
| C2 | 2 termes | 6 termes | 3 termes | 1 terme |
| C3 | 5 termes | 12 termes | 9 termes | 3 termes |
| Besoin de test | Oui | Oui | Oui | Oui |

## XI. Adaptation documentaire aux bases et reproductibilité

**Scopus :** `TITLE-ABS-KEY(...)` est un code de champ de titre, résumé et mots-clés. Les requêtes sont dans `queries/blockchain_fl/Q*_scopus.txt`.

**Web of Science Core Collection :** `TS=(...)` recherche titre, abstract, author keywords et Keywords Plus. La couverture est donc différente de celle d'un champ Scopus. Voir `queries/blockchain_fl/Q*_wos.txt`.

**IEEE Xplore :** l'interface propose Advanced Search et Command Search, mais l'application exacte de critères et de champs doit être vérifiée sur place. Utiliser le modèle générique comme point de départ et conserver la version acceptée dans le journal, sans la déclarer vérifiée a priori.

**ACM Digital Library :** appliquer les termes dans l'Advanced Search selon les champs et filtres disponibles ; conserver le paramétrage réel, le mode collection (full-text ou index élargi) et les dates.

Le **journal** `data/journal_recherches.csv` enregistre `execution_id, topic, database, query_version, query_file, status, date_heure_iso, champs, filtres, nombre_resultats, n_evalues, n_pertinents, precision_at_n, export_fichier, notes`. Les lignes commencent toutes `NON_EXECUTEE` et **ne sont pas des preuves de recherches réelles**. Le CLI `python -m lab3 audit` détecte les incohérences de statut et de métriques.

## XII. Exercice pédagogique officiel : Android / Sécurité / IA

Les trois concepts sont clairement indépendants : **Android** (plateforme), **Vulnérabilités/Sécurité** (problème), **Intelligence artificielle** (méthode). Chaque concept possède une liste de synonymes. L'énoncé donne :

### Requête large Android

```text
("Android" OR "Android application" OR "mobile application")
AND
("vulnerability detection" OR "security analysis" OR "malware detection")
AND
("machine learning" OR "deep learning" OR "artificial intelligence")
```

### Requête intermédiaire Android

```text
(Android OR "Android app")
AND
(vulnerability OR malware OR security)
AND
("machine learning" OR "deep learning" OR AI)
```

### Requête restrictive Android (Scopus)

```text
TITLE-ABS-KEY(
  (Android)
  AND (vulnerability OR malware)
  AND ("machine learning" OR "deep learning")
)
```

La substitution par `AI` peut accroître le bruit puisqu'il s'agit d'un acronyme court ; elle n'assure pas une recherche plus précise. Toutes les variantes sont présentes sous `queries/android_example/` et dans la liste de concepts JSON. Le nombre **450** reste un exemple hypothétique de l'énoncé.

## XIII. Conclusion et travaux à poursuivre

Le LAB 3 est **complet sur le plan de la conception** : décomposition conceptuelle, synonymes, groupes booléens, Q0/Q1/Q2/Q3, analyse de sensibilité, tests automatisés du moteur de requêtes, documentation et protocole reproductible. Le volet expérimental n'est **pas encore exécuté** sur les bases commerciales : les nombres de résultats, journaux d'exécution et évaluations de pertinence restent à renseigner. Le prochain jalon est d'exécuter les équations, de consigner les métadonnées de chaque interrogation et de vérifier la couverture des études de référence.

## Références et guides méthodologiques

1. Rethlefsen ML et al. (2021). *PRISMA-S: an extension to the PRISMA statement for reporting literature searches in systematic reviews.* Systematic Reviews 10:39. https://doi.org/10.1186/s13643-020-01542-z
2. Elsevier. *How can I best use the Advanced search?* https://www.elsevier.support/scopus/answer/how-can-i-best-use-the-advanced-search
3. Clarivate. *Web of Science Core Collection Advanced Search Field Tags.* https://webofscience.zendesk.com/hc/en-us/articles/26916347018257-Web-of-Science-Core-Collection-Advanced-Search-Field-Tags
4. Clarivate. *Search Rules.* https://webofscience.zendesk.com/hc/en-us/articles/25350084904721-Search-Rules
5. IEEE. *Search Tips.* https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-tips/
6. ACM. *New ACM Digital Library User Guide.* https://libraries.acm.org/binaries/content/assets/libraries/new_acm-digital-library-user-guide.pdf
