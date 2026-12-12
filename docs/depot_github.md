# Publier le projet LAB 3 sur GitHub

## Méthode graphique (simple)

1. Décompresser le ZIP.
2. Créer un dépôt vide GitHub nommé `Lab3` (ou `Lab3-Correction`).
3. Copier **le contenu du dossier extrait**, pas le ZIP lui-même, dans le dépôt.
4. Vérifier que `README.md` est à la racine et que `.github/workflows/tests.yml` existe.
5. Lancer GitHub Actions et consulter le résultat des tests.
6. Soumettre l'URL du dépôt à l'évaluation.

## En ligne de commande (Windows PowerShell)

```powershell
git init
git add .
git commit -m "LAB3: recherche bibliographique reproductible et tests"
git branch -M main
git remote add origin https://github.com/USERNAME/Lab3.git
git push -u origin main
```

**Si le dépôt Lab3 existe déjà, ne pas créer une nouvelle branche sans vérifier l'historique :**

```powershell
git status
git remote -v
```

Dans un clone du dépôt existant, remplacer ou compléter les fichiers nécessaires, puis :

```powershell
git add .
git commit -m "Refonte LAB3: protocole, requêtes, suivi et tests"
git push origin main
```

Ne jamais écraser un travail déjà publié sans le conserver. Les preuves empiriques ne doivent pas être inventées pour remplir un dossier GitHub.
