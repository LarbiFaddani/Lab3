"""Audit des données réelles du LAB 6 reprises comme preuves du LAB 7."""
from __future__ import annotations

from collections import Counter
from pathlib import Path

from .core import csv_rows, load_flow, source_total

ROOT = Path(__file__).resolve().parents[1]
REAL = ROOT / "data" / "real"


def audit_research() -> dict[str, object]:
    current = load_flow(REAL / "slr_provisoire.json")
    screening = csv_rows(REAL / "screening_texte_integral_301.csv")
    selection = csv_rows(REAL / "selection_provisoire_1672.csv")
    exclusions = csv_rows(REAL / "exclusions_proposees_16.csv")
    master = csv_rows(REAL / "tableau_maitre_prisma_7041.csv")
    s_ids = [r["ID"] for r in screening]
    all_ids = [r["ID"] for r in selection]
    exclusions_ids = [r["ID"] for r in exclusions]
    result = {
        "identification": source_total(REAL / "identification_bases.csv"),
        "master_unique": len(master),
        "selection_provisional": len(selection),
        "screening_reports": len(screening),
        "not_retrieved_in_batch": len(set(all_ids) - set(s_ids)),
        "missing_doi_in_batch": sum(not r["DOI"].strip() for r in selection),
        "report_decisions": dict(Counter(r["Décision_humaine_Texte"].strip() for r in screening)),
        "report_exclusion_reasons": dict(Counter(r["Motif_final"].strip() for r in screening if r["Décision_humaine_Texte"].strip() == "Exclure")),
        "exclusions_documented": len(exclusions),
        "unique_ids": (len(set(all_ids)) == len(all_ids) and len(set(s_ids)) == len(s_ids)
                       and len({r["ID"] for r in master}) == len(master)),
        "exclusions_match": set(exclusions_ids) == {r["ID"] for r in screening if r["Décision_humaine_Texte"].strip() == "Exclure"},
        "all_screened_in_candidates": set(s_ids) <= set(all_ids),
    }
    assertions = {
        "identification": current["identified"],
        "master_unique": current["records_screened"],
        "selection_provisional": current["provisional_candidate_reports"],
        "screening_reports": current["provisional_pdfs_retrieved"],
        "not_retrieved_in_batch": current["provisional_missing_pdfs"],
        "exclusions_documented": current["provisional_report_exclusions"],
        "missing_doi_in_batch": 27,
    }
    for name, target in assertions.items():
        if result[name] != target:
            raise ValueError(f"Incohérence {name}: observé {result[name]}, attendu {target}")
    if not all(result[k] for k in ("unique_ids", "exclusions_match", "all_screened_in_candidates")):
        raise ValueError("Incohérence de correspondance des identifiants")
    if result["report_decisions"] != {"Inclure": 285, "Exclure": 16}:
        raise ValueError("Décisions de screening hors cible")
    if result["report_exclusion_reasons"] != {"E4": 4, "E5": 4, "E6": 8}:
        raise ValueError("Motifs d'exclusion incohérents")
    return result


def missing_report_rows() -> list[dict[str, str]]:
    selection = csv_rows(REAL / "selection_provisoire_1672.csv")
    screened_ids = {r["ID"] for r in csv_rows(REAL / "screening_texte_integral_301.csv")}
    return [r for r in selection if r["ID"] not in screened_ids]
