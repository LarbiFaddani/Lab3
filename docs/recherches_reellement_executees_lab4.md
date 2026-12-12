# Recherches réellement exécutées (source : Lab4)

Ces cinq exécutions de **Q0** (requête initiale) ont été réalisées les **22 et 24 novembre 2026** et documentées dans le dépôt Lab4 (`docs/Lab4_journal_recherche_5_bases.csv`, `docs/REQUETES_ET_FILTRES.md`, captures dans `evidence/screenshots/`). Elles sont reprises dans `data/journal_recherches.csv` avec le statut `EXECUTEE`.

| Base | Date | Résultats affichés | Filtres observés | Export |
|---|---|---:|---|---|
| Scopus | 22/11/2026 | 3 751 | 2020–2027 ; article/review/conference ; English | CSV Zotero |
| Web of Science | 22/11/2026 | 2 416 | **2021–2027** ; English ; types à confirmer | RIS (3 lots) puis CSV Zotero |
| IEEE Xplore | 22/11/2026 | 3 574 | 2020–2026 ; Conferences et Journals | 6 CSV fusionnés, BibTeX converti |
| ACM DL | 24/11/2026 | 1 559 | jan. 2020 – nov. 2026 ; ACM Full-Text Collection | **Aucun** (accès Premium requis) |
| OpenAlex | 24/11/2026 | ≈ 4 570 | depuis 2020 ; article OR review OR conference-paper | CSV |

Total des notices **exportées** : 3 751 + 2 416 + 3 574 + 4 570 = **14 311** (ACM exclu).

## Limites à lire avant toute interprétation

1. **Requêtes reconstruites.** Lab4 précise que les chaînes sont des formulations de travail reconstruites, pas des copier-coller certifiés de chaque session. Seules les traces d'interface font foi.
2. **Filtres non harmonisés.** WoS a été filtré en 2021–2027, donc les publications WoS de **2020 ne sont pas couvertes**, contrairement à Scopus, IEEE et OpenAlex. Les volumes ne sont pas comparables entre bases.
3. **OpenAlex : requête simplifiée** (limite de cinq opérateurs booléens) : `("blockchain" OR "distributed ledger") AND "federated learning" AND ("security" OR "privacy" OR "trust")`. Ce n'est pas Q0 à l'identique.
4. **Heure non enregistrée** ; seule la date est connue.
5. **Aucune Precision@10 calculée** : `n_evalues`, `n_pertinents` et `precision_at_n` restent vides.
6. **Q1, Q2, Q3 et QS n'ont pas été exécutées** : leurs lignes restent `NON_EXECUTEE`.
7. Les années 2027 présentes dans les exports sont à traiter par la règle E1 (période de la revue), qui reste à fixer dans le protocole.
