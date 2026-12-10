# Provenance et fiabilité des données — LAB 7

## Fichiers d'origine et unités

| Entrée du dépôt | Origine | Statut |
|---|---|---|
| `data/real/identification_bases.csv` | Décomptes du LAB 5 (Scopus, WoS, IEEE, OpenAlex) | 14 311 notices identifiées |
| `data/real/tableau_maitre_prisma_7041.csv` | Registre consolidé LAB 6 | 7 041 notices uniques ; plusieurs décisions encore non validées |
| `data/real/selection_provisoire_1672.csv` | Lot de candidats de récupération LAB 6 | Sélection provisoire, pas sélection finale des records |
| `data/real/screening_texte_integral_301.csv` | Screening texte intégral LAB 6 | 301 rapports ; 285 inclusions confirmées ; 16 exclusions proposées |
| `data/real/exclusions_proposees_16.csv` | Liste documentée LAB 6 | E4=4, E5=4, E6=8, validation des exclusions en attente |
| `data/real/non_recuperes_provisoires_1371.csv` | Différence des identifiants `1672 - 301`, régénérable | PDF manquant du lot, pas toujours « définitivement introuvable » |

## Règles de contrôle

- Les sources CSV originales ne sont jamais écrasées par la commande d'audit.
- Un même `ID` de référence ne doit pas figurer deux fois dans un registre.
- Les 301 identifiants de screening intégral doivent appartenir aux 1 672 candidats.
- Les 16 exclusions doivent correspondre aux 16 références marquées `Exclure` dans le fichier de screening.
- Les effectifs et motifs doivent être recalculés depuis les données et non saisis comme résultats sans vérification.
- Si une donnée finale n'est pas connue, le champ JSON contient `null`, et le contrôle affiche `NON_VERIFIABLE`.

## Règles de lecture PRISMA 2020

La catégorie « Records screened » est un **compte de notices**, la catégorie « Reports assessed for eligibility » un **compte de rapports** et la catégorie « Studies included » un **compte d'études distinctes**. Ces unités ne sont pas interchangeables. Une même study peut donner plusieurs reports.

Les 1 371 PDF absents dans le lot provisoire ne doivent pas être classés par défaut en « paywall » ni comme exclusions après lecture intégrale. Les 3 550 références incertaines du pré-screening LAB 6 ne doivent pas être silencieusement exclues.

La méthodologie définitive doit être confirmée par le chercheur responsable ; les propositions assistées par IA doivent être reconnues comme telles.
