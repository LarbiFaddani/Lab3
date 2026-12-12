# Protocole de test expérimental (à exécuter)

## Préparation

1. Définir les paramètres communs : période, type de document, langues et date limite de recherche.
2. Ouvrir la plateforme (Scopus puis, si accès, WoS, IEEE et ACM).
3. Vérifier la syntaxe des champs depuis `docs/adaptations_bases.md`.
4. Copier l'équation exacte du dossier `queries/` et conserver la version **effectivement exécutée** si une correction a été nécessaire.

## Une exécution documentée

- **Exemple de nom d'identifiant :** `BF-SCO-Q1`.
- **Statut :** basculer `NON_EXECUTEE` vers `EXECUTEE` seulement après l'exécution réelle.
- **Date et heure ISO :** format `2026-12-10T15:30:00+01:00` ou autre zone réellement observée.
- **Champs :** `TITLE-ABS-KEY`, `TS`, etc.
- **Filtres :** décrire tous les filtres, même `aucun filtre`.
- **Nombre de résultats :** recopier l'effectif affiché par la plateforme.
- **Contrôle :** comparer Q1, Q2, Q3 sur des champs et paramètres identiques.
- **Export :** fichier CSV/RIS/BibTeX enregistré si la plateforme et sa licence l'autorisent.

Ne pas inventer une date, un résultat, un export, ni une capture. Ne pas confondre nombre de résultats d'une requête avec nombre d'études incluses dans la SLR.

## Pertinence des 10 premiers résultats

Dans `data/grille_pertinence_vide.csv`, renseigner, pour chaque notice réellement rencontrée :

- le rang affiché,
- titre et DOI/URL,
- décision (`PERTINENT`, `NON_PERTINENT`, `INCERTAIN`),
- motif (ex. pas de FL, pas de DLT, revue secondaire, hors objectif),
- évaluateur et date.

Un cas `INCERTAIN` nécessite un approfondissement, pas une inclusion automatique. `precision@10` ne doit être calculée que si les dix décisions sont explicites. Un échantillon classé par pertinence de la plateforme peut être biaisé ; documenter l'ordre de classement et, si possible, un échantillon indépendant.

## Comment remplir le journal CSV

Avant exécution, le statut est `NON_EXECUTEE` et les cellules numériques restent vides. Après exécution, modifier le statut, inscrire la date, la configuration et les métriques. Exemple **didactique, à ne pas copier comme donnée réelle** : si 10 résultats examinés comprennent 7 pertinents, saisir `n_evalues=10`, `n_pertinents=7`, `precision_at_n=70` (échelle 0–100). Exécuter :

```bash
python -m lab3 audit --csv data/journal_recherches.csv
```

## Exemple d'évaluation des modifications

- Q1 identifie-t-elle des articles de référence absents de Q2 ?
- Q3 perd-elle des travaux pertinents utilisant une variante lexicalisée de FL ?
- QS, avec deux concepts, retrouve-t-elle des études pertinentes absentes de Q1 ?
- L'exclusion d'`AI` ou de `collaborative learning` améliore-t-elle la précision sans dommage important à la couverture ?

Conclure seulement après analyse des données réelles et justifier la stratégie retenue dans le rapport.
