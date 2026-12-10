# Résultats d'exécution locale

## Tests et contrôles

La commande `python -m unittest discover -s tests -v` a été exécutée sur la copie locale du dépôt : **10 tests réussis**.

Les commandes `python -m src.cli validate --input data/example/lab7_1000.json --complete` et `python -m src.cli validate --input data/example/defi_850.json --complete` donnent chacune 4 contrôles arithmétiques `OK`.

`python -m src.cli audit-real` recalcule : 14 311 identifiés, 7 041 notices dans le registre maître, 1 672 candidats provisoires, 301 rapports analysés, 1 371 sans PDF dans le lot, 16 exclusions proposées (E4=4, E5=4, E6=8) et 285 inclusions.

`python -m src.cli validate --input data/real/slr_provisoire.json` produit `OK` pour la déduplication et `NON_VERIFIABLE` pour les étapes non finalisées. Ce statut est délibéré et évite une fausse affirmation de PRISMA final.

Les deux diagrammes pédagogiques ont été régénérés localement en **SVG et PNG**.

**Important :** ce contrôle local ne prouve pas que GitHub Actions a déjà exécuté le workflow sur ton dépôt. La confirmation distante apparaîtra après ton `git push`, dans l'onglet `Actions`.
