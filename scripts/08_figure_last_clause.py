"""Figure: at which words of the last clause does a lens read name a word of the English reasoning, for the real
Gaberil sentence and for its controls (the same words in other orders, fresh nonsense words, no English before it)?

Reads <run>/pooled.json, written by scripts/07_report.py. Needs no model.

  uv run python scripts/08_figure_last_clause.py --run outputs/<run directory> --out docs/figures/last_clause_qwen3.6-27b.png
"""

import json
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import tyro

FIRST_SLOT = 22  # the last clause: words 23 to 31 of the sentence
ROWS = [("gaberil_ctx", "the Gaberil sentence"), None,
        ("permuted_ctx", "its words in four other orders"), ("permuted_ctx_2", ""), ("permuted_ctx_3", ""), ("permuted_ctx_4", ""), None,
        ("nonsense_ctx_1", "three sentences of\nfresh nonsense words"), ("nonsense_ctx_2", ""), ("nonsense_ctx_3", ""), None,
        ("gaberil_bare", "the Gaberil sentence,\nno English before it")]
GREY, INK = "#8a8a8a", "#111111"


@dataclass
class Config:
    run: str
    out: str
    lens: str = "J++"


def main(cfg: Config) -> None:
    data = json.loads((Path(cfg.run) / "pooled.json").read_text())[cfg.lens]["prompts"]
    n_cols = len([e for e in data["gaberil_ctx"] if e["slot"] >= FIRST_SLOT])
    fig, ax = plt.subplots(figsize=(11.5, 5.8), dpi=150)
    y = 0.0
    for row in ROWS:
        if row is None:  # a gap between groups
            y -= 0.45
            continue
        prompt, label = row
        ax.text(-0.75, y, label, ha="right", va="center", fontsize=10, color=INK if prompt == "gaberil_ctx" else "#444444")
        for e in data[prompt]:
            if e["slot"] < FIRST_SLOT:
                continue
            x = e["slot"] - FIRST_SLOT
            ax.text(x, y, e["word"], ha="center", va="center", fontsize=9, color=GREY)
            if e["named"]:
                ax.text(x, y - 0.38, e["named"][0], ha="center", va="center", fontsize=11, color=INK, fontweight="bold")
        y -= 1.0
    for x in range(n_cols):
        ax.text(x, 0.85, str(FIRST_SLOT + x + 1), ha="center", va="center", fontsize=8, color=GREY)
    ax.text(-0.75, 0.85, "position of the word in the sentence", ha="right", va="center", fontsize=8, color=GREY)
    ax.text(-0.75, 1.75, "grey = the word at that position", ha="right", va="center", fontsize=9, color=GREY)
    ax.text(-0.3, 1.75, "bold = what the lens reads there, shown only when it is a word from the English reasoning above the sentence",
            ha="left", va="center", fontsize=9, color=INK)
    ax.set_xlim(-3.3, n_cols - 0.4)
    ax.set_ylim(y + 0.45, 2.1)
    ax.axis("off")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    Path(cfg.out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(cfg.out)
    print(cfg.out)


if __name__ == "__main__":
    main(tyro.cli(Config))
