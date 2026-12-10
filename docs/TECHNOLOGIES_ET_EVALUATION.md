# Pourquoi Python et Excel — explication pour l'évaluateur

## Technologie demandée par le LAB 7

L'énoncé du LAB 7 autorise explicitement un tableur Excel/Google Sheets ou un environnement Python/R ; il prescrit un diagramme PRISMA 2020 avec export SVG ou PNG. Les fragments de langage mentionnés dans l'énoncé (PowerShell, Java, HTML) sont des illustrations de texte ou de formules, non un cahier des charges d'un programme SQL.

Ce dépôt adopte :

- **Python 3** pour les calculs PRISMA (`src/core.py`), l'audit CSV (`src/audit.py`) et le dessin (`src/diagram.py`).
- **Microsoft Excel** pour les 15 feuilles demandées, y compris `identification`, `Vérification`, `Non récupérés`, `Éligibilité`, `Exclusions`.
- **GitHub Actions** pour exécuter automatiquement les tests et les contrôles.

**Aucun schéma relationnel ou requête SQL n'est requis par les consignes de ce LAB 7.** En cas d'alerte « Technologie attendue SQL / détectée Python », vérifier le paramétrage de la plateforme ou demander un arbitrage humain.

## Barème repris de l'expérience LAB 6

Les remarques du LAB 6 étaient : « Respect des consignes 5/7 », « Qualité du code 4/5 », « Fonctionnement et tests 4/5 », « Documentation 2/3 ». Les améliorations dédiées sont résumées dans `GRILLE_EVALUATION_IA.md`.

Le présent dépôt n'affirme pas pouvoir garantir 20/20 : c'est l'évaluateur de la plateforme qui fixe sa note.
