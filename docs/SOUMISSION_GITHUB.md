# Publication du LAB 7 sur GitHub

## 1. Contenu à envoyer

Téléverser **le contenu intérieur du dossier `Lab7_GitHub_PRISMA2020`** à la racine de votre dépôt `Lab7` : il faut que le README apparaisse directement en ouvrant la page GitHub. Vérifier que `.github/workflows/verification.yml` est également présent.

## 2. Depuis Windows PowerShell

```powershell
git init
git add .
git commit -m "LAB7: PRISMA 2020, diagrammes, controles et tests"
git branch -M main
git remote add origin https://github.com/LarbiFaddani/Lab7.git
git push -u origin main
```

Si le dépôt contient déjà un projet, réaliser une sauvegarde et reprendre proprement la branche existante, au lieu de forcer son écrasement. Utiliser `git remote -v` pour vérifier l'URL.

## 3. Vérifications après le push

1. Le README apparaît avec le tableau des 12 étapes.
2. Les images du diagramme se chargent dans le README.
3. Les feuilles Excel et fichiers sources sont disponibles sous `results/` et `data/`.
4. Dans l'onglet **Actions**, le workflow `Vérification LAB 7 — PRISMA 2020` a terminé ses tests avec succès.
5. La note de version ou description du dépôt précise **Python, Excel, PRISMA 2020, SVG/PNG**.

## 4. Texte court pour la plateforme de validation

« LAB 7 : workflow PRISMA 2020 intégralement démontré sur le jeu pédagogique (1 000 records → 60 inclus), classeur Excel à 15 feuilles, diagrammes SVG/PNG reproductibles, 10 tests Python, audit d'un corpus réel de 7 041 notices et 301 rapports, documentation des exclusions, registre des rapports sans PDF et limites scientifiques explicites. Voir README et docs/GRILLE_EVALUATION_IA.md. Technologie : Python + Excel conformément au LAB 7, pas SQL. »

## 5. Limite à ne pas masquer

Les diagrammes scientifiques réels ne sont pas définitifs ; une note excellente n'est pas garantie. Le projet évite de déclarer des décisions scientifiques que le chercheur n'a pas encore confirmées.
