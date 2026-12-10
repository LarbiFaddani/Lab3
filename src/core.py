"""Calculs de flux PRISMA 2020 et contrôles des unités records/reports/studies.

Pas de conversion implicite de « reports included » en « studies included ».
Les données partielles sont représentées par None et jamais forcées à zéro.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

FLOW_KEYS = (
    "identified", "duplicates_removed", "other_removed_before_screening",
    "records_screened", "records_excluded", "reports_sought",
    "reports_not_retrieved", "reports_assessed", "reports_excluded",
    "reports_included", "studies_included",
)


def load_flow(path: str | Path) -> dict[str, Any]:
    with Path(path).open(encoding="utf-8") as fh:
        data = json.load(fh)
    for key in FLOW_KEYS:
        value = data.get(key)
        if value is not None and (isinstance(value, bool) or not isinstance(value, int) or value < 0):
            raise ValueError(f"{key} doit être entier positif/nul ou null, reçu: {value!r}")
    return data


def check_flow(data: dict[str, Any]) -> list[dict[str, str]]:
    """Compare des deux côtés de chaque identité seulement si les nombres existent.

    Règle PRISMA: 1 Study peut avoir plusieurs Reports. On ne force pas leur égalité.
    """
    rules = [
        ("identification", ["identified"], ["duplicates_removed", "other_removed_before_screening", "records_screened"]),
        ("screening", ["records_screened"], ["records_excluded", "reports_sought"]),
        ("recuperation", ["reports_sought"], ["reports_not_retrieved", "reports_assessed"]),
        ("eligibilite", ["reports_assessed"], ["reports_excluded", "reports_included"]),
    ]
    result = []
    for name, lhs_keys, rhs_keys in rules:
        keys = lhs_keys + rhs_keys
        if any(data.get(key) is None for key in keys):
            result.append({"controle": name, "statut": "NON_VERIFIABLE", "detail": "Effectif(s) manquant(s)"})
            continue
        lhs = sum(data[key] for key in lhs_keys)
        rhs = sum(data[key] for key in rhs_keys)
        result.append({"controle": name, "statut": "OK" if lhs == rhs else "ERREUR", "detail": f"{lhs} = {rhs}"})
    if data.get("reports_included") is not None and data.get("studies_included") is not None:
        n_reports, n_studies = data["reports_included"], data["studies_included"]
        status = "OK" if n_studies <= n_reports else "ERREUR"
        result.append({"controle": "unites", "statut": status, "detail": f"{n_studies} studies pour {n_reports} reports"})
    return result


def assert_valid(data: dict[str, Any], *, require_complete: bool = False) -> list[dict[str, str]]:
    results = check_flow(data)
    bad = [row for row in results if row["statut"] == "ERREUR"]
    if require_complete:
        bad += [row for row in results if row["statut"] == "NON_VERIFIABLE"]
    if bad:
        raise ValueError("PRISMA incohérent/incomplet : " + "; ".join(f"{row['controle']} ({row['detail']})" for row in bad))
    return results


def csv_rows(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def source_total(path: str | Path) -> int:
    return sum(int(row["Records"]) for row in csv_rows(path))
