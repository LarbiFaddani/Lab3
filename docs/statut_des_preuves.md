# Statut exact des preuves et des chiffres

| Élément | Nature | Statut dans le dépôt | Interprétation |
|---|---|---|---|
| Q0 | Requête fournie par l'étudiant | CONSERVÉE | Proposition initiale, pas un historique Scopus |
| Q1, Q2, Q3 | Nouvelles équations | PRODUITES | Conception théorique, tests sur base à réaliser |
| QS | Analyse de sensibilité | PRODUITE | Ne fournit aucun rappel mesuré sans résultats |
| `450 résultats` Android | Énoncé du LAB 3 | **SIMULATION** | Nombre fictif de l'exercice ; pas un chiffre Scopus |
| `7/10 = 70 %` | Illustration ajoutée | **SIMULATION** | Exemple de calcul ; pas de screening effectué |
| Journal CSV : Q0 (5 bases) | Exécutions réelles du 22–24/11/2026 | EXECUTEE | Nombres affichés repris de Lab4 ; requêtes reconstruites ; filtres non harmonisés ; voir `recherches_reellement_executees_lab4.md` |
| Journal CSV : Q1–Q3, QS | Modèle | NON_EXECUTEE | Toutes les colonnes de résultats réels sont vides |
| Grille de pertinence | Modèle | À RENSEIGNER | Aucun titre réel fabriqué |
| Captures/exports | Preuves d'exécution | À FOURNIR | Le dossier ne contient aucun faux export |
| 19 tests unitaires | Contrôle logiciel local | EXÉCUTABLES | Vérifient logique et données, pas la recherche bibliographique en ligne |

**Attention :** un score élevé aux tests Python ne démontre pas la qualité ou l'exhaustivité d'une SLR. Il mesure seulement la cohérence des outils locaux.

**Concernant la SLR doctorale :** les nombres d'exécution de **Q0** proviennent du journal Lab4 et sont repris ici avec leurs limites. Ils ne doivent pas être attribués à Q1, Q2, Q3 ou QS, qui n'ont pas été exécutées.