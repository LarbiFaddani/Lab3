# Export PRISMA 2020 — méthode utilisée et reproduction officielle

## Diagrammes présents dans ce dépôt

Les images SVG et PNG du répertoire `results/diagrams` ont été générées localement. Le script `python -m src.cli render` produit un diagramme reproductible reprenant les principales cases PRISMA 2020 et les effectifs du jeu d'exemple.

**Il ne faut pas prétendre que ces fichiers proviennent d'un clic sur « Download » de l'interface officielle** : cette action sur le site n'a pas été effectuée.

## Si l'évaluateur impose un export direct depuis le site officiel

1. Ouvrir https://www.prisma-statement.org/prisma-2020-flow-diagram.
2. Utiliser le diagramme d'une nouvelle revue provenant de bases de données / registres.
3. Reporter les valeurs : identifiés 1 000 ; doublons 220 ; screening 780 ; exclus 550 ; rapports recherchés 230 ; non récupérés 10 ; rapports évalués 220 ; exclus avec motifs 160 ; études/rapports inclus 60, en rappelant l'hypothèse 1 rapport = 1 étude.
4. Télécharger le fichier dans le format proposé par l'outil et l'ajouter à `results/diagrams`.
5. Ne pas saisir les valeurs provisoires de la SLR comme si elles étaient définitives.

Les modèles de diagrammes de PRISMA 2020 sont publiés sous licence **CC BY 4.0** : https://www.prisma-statement.org/prisma-2020-flow-diagram.
