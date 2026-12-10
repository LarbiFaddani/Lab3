# LAB 7 — Étape 12 : vérification, questions et défis

## 1. Vérification des calculs

Le contrôle consiste à vérifier chaque conservation du flux. La relation entre **reports** et **studies** n'est pas toujours une égalité, car une étude peut posséder plusieurs rapports.

## 2. Questions de compréhension

**Q1.** `1 200 − 300 = 900` références examinées après déduplication.

**Q2.** Si 250 textes sont **recherchés** et 20 sont **non récupérés**, `250 − 20 = 230` textes évalués. L'énoncé est ambigu lorsqu'il dit « 250 textes récupérés, dont 20 non récupérés » : si 250 sont effectivement récupérés, 250 textes peuvent être évalués.

**Q3.** Les effectifs doivent se réconcilier pour démontrer qu'aucune référence n'est perdue ou double-comptée sans explication, permettre l'audit et garantir la reproductibilité. On compare correctement les unités **records**, **reports** et **studies**.

## 3. Défi : correction d'un tableau incohérent

| Indicateur | Annoncé | Correction |
|---|---:|---:|
| Records identifiés | 950 | 950 |
| Doublons supprimés | 200 | 200 |
| Records examinés | 800 | **750** |

La relation attendue sans autre retrait est `950 − 200 = 750`. L'écart par rapport à 800 est de **50**.

## 4. Défi : reconstituer les neuf nombres (850, 150, 500, 120, 380, 15, 365, 130, 235)

| Étape | n | Provenance |
|---|---:|---|
| Records identifiés | 850 | Fourni |
| Doublons supprimés | 150 | Fourni |
| **Autres retraits avant screening** | **200** | **Déduit : 850 − 150 − 500** |
| Records examinés | 500 | Fourni |
| Records exclus au screening | 120 | Fourni |
| Reports recherchés | 380 | 500 − 120 |
| Reports non récupérés | 15 | Fourni |
| Reports évalués | 365 | 380 − 15 |
| Reports exclus après éligibilité | 130 | Fourni ; motifs non fournis |
| **Reports retenus** | **235** | **365 − 130** |
| **Studies incluses** | **Indéterminé** | Nombre distinct de `Study_ID` nécessaire |

Les quatre contrôles `850 = 150 + 200 + 500`, `500 = 120 + 380`, `380 = 15 + 365` et `365 = 130 + 235` sont satisfaits.

**Réserve méthodologique :** on ne peut pas prétendre que 200 records ont réellement été retirés « pour d'autres raisons » sans une justification traçable. Le diagramme fourni est donc **une simulation arithmétique cohérente**, et non un flux scientifique dont tous les événements sont vérifiés. PRISMA 2020 distingue les retraits avant screening, les reports inclus et les études distinctes.

## 5. Exports

- `LAB7_Etape12_PRISMA_Defi_850.svg` : diagramme vectoriel modifiable et imprimable.
- `LAB7_Etape12_PRISMA_Defi_850.png` : diagramme pour le rapport.
- `LAB7_Etape12_Verification_Questions_Defis.xlsx` : classeur cumulatif de LAB 7 avec deux nouvelles feuilles, réponses et calculs automatiques.

**Modèle méthodologique :** https://www.prisma-statement.org/prisma-2020-flow-diagram
