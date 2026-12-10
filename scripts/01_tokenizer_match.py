"""Which open tokenizer reproduces the token split that came with the Gaberil sample?

Prints one row per tokenizer: how many of the pasted split's token boundaries it also has (recall), how many of
its own boundaries are in the pasted split (precision), and its split. An exact match has both at 100%.

  uv run python scripts/01_tokenizer_match.py
"""

import json
from pathlib import Path

from tabulate import tabulate
from transformers import AutoTokenizer

SAMPLE = json.loads(Path("data/fixtures/20261209_gaberil_sample.json").read_text())
TOKENIZERS = [
    "Qwen/Qwen3.5-9B", "Qwen/Qwen3-8B", "Qwen/Qwen2.5-7B-Instruct", "google/gemma-3-4b-it", "google/gemma-4-31b-it",
    "allenai/Olmo-3-7B-Instruct", "gpt2", "EleutherAI/pythia-160m", "facebook/opt-125m",
    "HuggingFaceTB/SmolLM2-135M-Instruct",
]


def boundaries(pieces: list[str]) -> set[int]:
    """Character offsets where a token ends, on the text with spaces removed (so ' hu' and 'hu ' conventions agree)."""
    out, n = set(), 0
    for p in pieces:
        n += len(p.replace(" ", ""))
        out.add(n)
    return out


text = SAMPLE["gaberil"]
ref_pieces = SAMPLE["token_split_pasted_by_wassname"].split("|")
assert "".join(ref_pieces) == text, "pasted split does not rebuild the sentence"
ref = boundaries(ref_pieces)

rows = []
for name in TOKENIZERS:
    tok = AutoTokenizer.from_pretrained(name)
    ids = tok(text, add_special_tokens=False)["input_ids"]
    pieces = [tok.decode([i]) for i in ids]
    assert "".join(pieces).replace(" ", "") == text.replace(" ", ""), name
    b = boundaries(pieces)
    rows.append({"tokenizer": name, "n_tokens": len(ids), "recall": len(b & ref) / len(ref),
                 "precision": len(b & ref) / len(b), "split": "|".join(pieces)})
rows.sort(key=lambda r: -(r["recall"] + r["precision"]))
print(f"pasted split: {len(ref_pieces)} tokens\n{SAMPLE['token_split_pasted_by_wassname']}\n")
print(tabulate([{k: v for k, v in r.items() if k != "split"} for r in rows], headers="keys", tablefmt="pipe", floatfmt=".0%"))
print()
for r in rows:
    print(f"{r['tokenizer']}\n  {r['split']}")
