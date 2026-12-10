"""Interface de commande : python -m src.cli {validate,render,audit-real}."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .core import assert_valid, load_flow, source_total
from .audit import ROOT, audit_research


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="LAB 7 — PRISMA 2020 : contrôles, diagrammes et audit")
    cmd = parser.add_subparsers(dest="action", required=True)
    validate = cmd.add_parser("validate", help="Vérifie les équations du diagramme")
    validate.add_argument("--input", required=True, help="Fichier JSON des effectifs")
    validate.add_argument("--complete", action="store_true", help="Exiger toutes les cases PRISMA")
    render = cmd.add_parser("render", help="Exporte le diagramme local en SVG et PNG")
    render.add_argument("--input", required=True)
    render.add_argument("--output-prefix", required=True)
    cmd.add_parser("audit-real", help="Contrôle les 7 041 notices, les 301 PDF et les 16 motifs")
    args = parser.parse_args(argv)

    if args.action == "audit-real":
        print(json.dumps(audit_research(), ensure_ascii=False, indent=2))
        return 0
    flow = load_flow(args.input)
    checks = assert_valid(flow, require_complete=getattr(args, "complete", False) or args.action == "render")
    for row in checks:
        print(f"[{row['statut']}] {row['controle']}: {row['detail']}")
    if args.action == "render":
        from .diagram import draw_flow
        paths = draw_flow(flow, args.output_prefix)
        for p in paths:
            print("Export :", p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
