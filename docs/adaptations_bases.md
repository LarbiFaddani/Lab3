# Adaptation des requêtes aux bases scientifiques

Les fichiers `queries/blockchain_fl/Q*_generic.txt` sont des modèles booléens. La syntaxe réelle peut varier selon l'interface et la version de la plateforme.

| Base | Exemple de champ | Particularité | État |
|---|---|---|---|
| Scopus | `TITLE-ABS-KEY(...)` | Interroge titre/résumé/mots-clés | Syntaxe du code documentée ; Q0 exécutée le 22/11/2026 (Lab4) ; Q1–Q3 non exécutées |
| Web of Science Core Collection | `TS=(...)` | Inclut aussi `Keywords Plus` | Syntaxe du code documentée ; Q0 exécutée le 22/11/2026 (Lab4) ; Q1–Q3 non exécutées |
| IEEE Xplore | Recherche avancée / Command Search | Moteur et champ sélectionné à préciser | Q0 exécutée (IEEE 22/11, ACM 24/11/2026, Lab4) ; syntaxe exacte à reporter depuis l'historique |
| ACM Digital Library | Advanced Search | Collection recherchée et filtres à conserver | Q0 exécutée (IEEE 22/11, ACM 24/11/2026, Lab4) ; syntaxe exacte à reporter depuis l'historique |

## Scopus

Source : https://www.elsevier.support/scopus/answer/how-can-i-best-use-the-advanced-search

Reprendre la requête `Q2_scopus.txt` dans l'Advanced Search. Le champ `TITLE-ABS-KEY` permet de préciser le périmètre. Les opérateurs booléens sont valides en contexte avancé. Ne pas présumer que les variantes d'expressions sont équivalentes sans inspection des résultats.

## Web of Science

Source : https://webofscience.zendesk.com/hc/en-us/articles/26916347018257-Web-of-Science-Core-Collection-Advanced-Search-Field-Tags

Le code `TS` interroge : titre, résumé, author keywords et Keywords Plus. Pour les jokers, voir https://webofscience.zendesk.com/hc/en-us/articles/25350084904721-Search-Rules — `?` signifie un caractère, `$` zéro ou un caractère et `*` zéro ou plusieurs caractères. `colo$r` couvre color/colour dans WoS ; l'exemple `colou?` de l'énoncé ne les couvre pas tous les deux.

## IEEE Xplore

Sources : https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-tips/ et https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-engine

Choisir Advanced Search / Command Search, conserver la manière dont chaque champ a été réglé. La recherche de documents dans full text + metadata peut être différente de la seule recherche de métadonnées. Le fichier générique sert de **gabarit**, pas de preuve d'une requête IEEE acceptée.

## ACM Digital Library

Source : https://libraries.acm.org/binaries/content/assets/libraries/new_acm-digital-library-user-guide.pdf

La recherche avancée prend en charge les opérateurs booléens et des filtres. Documenter si l'interrogation porte sur la collection ACM Full-Text ou sur la bibliographie élargie, ainsi que les filtres et l'équation acceptée. Ne pas transférer littéralement les codes `TITLE-ABS-KEY` ou `TS` à ACM.

## Règle de comparaison scientifique

Ne pas comparer aveuglément les effectifs de bases différentes : leur couverture, leur mise à jour, leurs champs et leurs paramètres de recherche sont différents. Pour comparer Q1/Q2/Q3, contrôler **au sein d'une même base** la date, les champs et les filtres ; pour l'analyse interbases, commenter ces différences.
