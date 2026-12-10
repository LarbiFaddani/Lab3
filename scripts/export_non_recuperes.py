"""Reconstruit le registre provisoire des textes sans PDF à partir des CSV sources.

Exécution : python -m scripts.export_non_recuperes
"""
from __future__ import annotations
import csv
from pathlib import Path
from src.audit import ROOT, missing_report_rows


def main() -> None:
    output = ROOT / "data" / "real" / "non_recuperes_provisoires_1371.csv"
    fields = ["ID", "DOI", "Source", "Titre", "Motif", "Tentative_1_date", "Tentative_1_resultat", "Tentative_2_date", "Tentative_2_resultat", "Statut"]
    rows = missing_report_rows()
    with output.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({
                "ID": row["ID"], "DOI": row["DOI"], "Source": row["Source"], "Titre": row["Titre"],
                "Motif": "PDF absent du corpus — cause individuelle non vérifiée",
                "Tentative_1_date": row["Tentative_1_date"],
                "Tentative_1_resultat": row["Tentative_1_resultat"],
                "Tentative_2_date": row["Tentative_2_date"],
                "Tentative_2_resultat": row["Tentative_2_resultat"],
                "Statut": "En attente de confirmation",
            })
    print(f"Registre écrit : {output.relative_to(ROOT)} ({len(rows)} lignes)")


if __name__ == "__main__":
    main()
