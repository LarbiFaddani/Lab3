"""Génération locale des diagrammes PRISMA 2020 pédagogiques (SVG et PNG).

Reproduction structurée, pas un export de l'interface officielle PRISMA.
"""
from __future__ import annotations
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from .core import assert_valid

NAVY = "#15253C"
PALE = "#EDF3F7"
TEAL = "#16736A"
MUTED = "#516479"


def draw_flow(data: dict, target_prefix: str | Path) -> tuple[Path, Path]:
    assert_valid(data, require_complete=True)
    prefix = Path(target_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(11.1, 13.1), dpi=160)
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    def rect(x, y, w, h, title, value, *, accent=False, small=False):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.013",
                             facecolor="#E7F3F0" if accent else PALE, edgecolor=TEAL if accent else "#9BAABA", linewidth=1.5)
        ax.add_patch(box)
        cx = x + w/2
        if small:
            from textwrap import wrap
            title = "\n".join(wrap(title, width=27, break_long_words=False))
        ax.text(cx, y + h*.71, title, ha="center", va="center", fontsize=9.0 if small else 12.5,
                fontweight="bold", color=NAVY, linespacing=1.1)
        ax.text(cx, y + h*.31, value, ha="center", va="center", fontsize=12 if small else 16.0,
                fontweight="bold", color=TEAL if accent else NAVY)

    def arr(a, b, *, right=False):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=13, linewidth=1.25,
                                    color=MUTED, connectionstyle="arc3,rad=0.0"))

    ax.text(0.5, 0.967, "LAB 7 — PRISMA 2020", fontsize=23, fontweight="bold", ha="center", color=NAVY)
    ax.text(0.5, 0.935, data["label"], fontsize=11.3, ha="center", color=MUTED)
    ax.text(0.10, 0.901, "FLUX DE SÉLECTION", fontsize=10, fontweight="bold", color=TEAL)
    ax.text(0.735, 0.901, "SORTIES", fontsize=10, fontweight="bold", color=TEAL)

    x0, w0, h0 = .105, .52, .094
    x1, w1 = .715, .246
    centers = [.838, .698, .558, .418, .278, .138]
    ys = [c-h0/2 for c in centers]
    main = [
        ("Records identified", data["identified"]),
        ("Records screened", data["records_screened"]),
        ("Reports sought for retrieval", data["reports_sought"]),
        ("Reports assessed for eligibility", data["reports_assessed"]),
        ("Reports of included studies", data["reports_included"]),
        ("Studies included in review", data["studies_included"]),
    ]
    for idx, (label, value) in enumerate(main):
        text = f"n = {value:,}".replace(",", " ") if value is not None else "n = à déterminer"
        rect(x0, ys[idx], w0, h0, label, text, accent=idx>=4)
        if idx:
            arr((x0+w0/2, ys[idx-1]-.010), (x0+w0/2, ys[idx]+h0+.010))

    side = [
        ("Records removed before screening", data["duplicates_removed"] + data["other_removed_before_screening"]),
        ("Records excluded", data["records_excluded"]),
        ("Reports not retrieved", data["reports_not_retrieved"]),
        ("Reports excluded, with reasons", data["reports_excluded"]),
    ]
    for idx, (label, value) in enumerate(side):
        rect(x1, ys[idx]+.007, w1, h0-.014, label, f"n = {value:,}".replace(",", " "), small=True)
        arr((x0+w0+.011, centers[idx]), (x1-.012, centers[idx]), right=True)

    # A diagram with multiple reports may describe fewer distinct studies.
    if data["other_removed_before_screening"]:
        ax.text(x1+w1/2, ys[0]-.014,
                f"Doublons : {data['duplicates_removed']}  |  Autres : {data['other_removed_before_screening']}",
                fontsize=8.4, ha="center", va="top", color=MUTED)
    note = data.get("study_count_note", "")
    if note:
        note = note[:205] + ("…" if len(note)>205 else "")
        from textwrap import wrap
        lines = wrap(note, 135)
        ax.text(.5, .035, "\n".join(lines), fontsize=8.5, ha="center", color=MUTED)
    ax.text(.5, .013, "Diagramme généré localement selon la structure PRISMA 2020 — non exporté depuis l'outil officiel",
            fontsize=8.0, ha="center", color=MUTED)

    svg_path = prefix.with_suffix(".svg")
    png_path = prefix.with_suffix(".png")
    fig.savefig(svg_path, bbox_inches="tight", facecolor="white")
    fig.savefig(png_path, bbox_inches="tight", dpi=180, facecolor="white")
    plt.close(fig)
    return svg_path, png_path
