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
# family -> repo that carries its tokenizer (ungated mirrors where the original is gated)
TOKENIZERS = {
    "Claude 2 (old, published)": "Xenova/claude-tokenizer",
    "GPT-4 cl100k": "Xenova/gpt-4",
    "GPT-4o o200k": "Xenova/gpt-4o",
    "gpt-oss": "openai/gpt-oss-20b",
    "Qwen3.5 / 3.6": "Qwen/Qwen3.5-9B",
    "Qwen3": "Qwen/Qwen3-8B",
    "Qwen2.5": "Qwen/Qwen2.5-7B-Instruct",
    "OLMo 3": "allenai/Olmo-3-7B-Instruct",
    "DeepSeek V3": "deepseek-ai/DeepSeek-V3",
    "DeepSeek V4": "deepseek-ai/DeepSeek-V4-Flash",
    "GLM-4": "zai-org/glm-4-9b-chat-hf",
    "GLM-4.5": "zai-org/GLM-4.5",
    "GLM-5": "zai-org/GLM-5",
    "Kimi K2": "moonshotai/Kimi-K2-Instruct",
    "Gemma 3 (= Gemini 2.0)": "google/gemma-3-4b-it",
    "Gemma 4": "google/gemma-4-31b-it",
    "Llama 3": "unsloth/Llama-3.3-70B-Instruct",
    "Mistral Nemo (Tekken)": "unsloth/Mistral-Nemo-Instruct-2407",
    "Phi-4": "microsoft/Phi-4-mini-instruct",
    "GPT-2": "gpt2",
    "Pythia": "EleutherAI/pythia-160m",
    "SmolLM2": "HuggingFaceTB/SmolLM2-135M-Instruct",
}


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
for family, name in TOKENIZERS.items():
    tok = AutoTokenizer.from_pretrained(name)
    enc = tok(text, add_special_tokens=False, return_offsets_mapping=True)
    pieces = [text[a:b] for a, b in enc["offset_mapping"]]
    assert "".join(pieces).replace(" ", "") == text.replace(" ", ""), name
    b = boundaries(pieces)
    rows.append({"family": family, "tokenizer": name, "vocab": len(tok), "n_tokens": len(pieces), "recall": len(b & ref) / len(ref),
                 "precision": len(b & ref) / len(b), "exact": "yes" if b == ref else "", "split": "|".join(pieces)})
    print(f"{family}: {len(pieces)} tokens", flush=True)
rows.sort(key=lambda r: -(r["recall"] + r["precision"]))
print(f"\npasted split: {len(ref_pieces)} tokens\n{SAMPLE['token_split_pasted_by_wassname']}\n")
print(tabulate([{k: v for k, v in r.items() if k != "split"} for r in rows], headers="keys", tablefmt="pipe", floatfmt=".0%"))
print()
for r in rows:
    print(f"{r['family']}\n  {r['split']}")
