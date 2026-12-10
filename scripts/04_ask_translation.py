"""Ask a reader model to translate the Gaberil sentence, with and without the English reasoning before it.

Writes <out>/run.md with the prompts and the model's replies (greedy, thinking off).

  uv run python scripts/04_ask_translation.py --model Qwen/Qwen3.5-9B --why "..."
"""

import time
from dataclasses import dataclass
from pathlib import Path

import torch
import tyro
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.prompts import SAMPLE

ASK = ("The last sentence is written in Gaberil, a private language: English with every word replaced by an invented word, "
       "in the same order. Translate it into English word by word, as a list of `Gaberil word = English word`, then give the "
       "whole English sentence.")


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-9B"
    why: str = ""
    max_new_tokens: int = 400
    out: str = "outputs"


def main(cfg: Config) -> None:
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_04_ask_translation_{cfg.model.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16).to("cuda").eval()
    context = SAMPLE["reasoning_before_switch"].replace(" [...] ", " ")
    prompts = {"with the English reasoning": context + SAMPLE["gaberil"] + "\n\n" + ASK,
               "sentence alone": SAMPLE["gaberil"] + "\n\n" + ASK}
    lines = [f"# Asked translation of the Gaberil sentence: {cfg.model}\n", f"why: {cfg.why}\n",
             "Greedy decoding, thinking off. The ask:\n", f"> {ASK}\n"]
    for name, prompt in prompts.items():
        ids = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, enable_thinking=False,
                                      return_tensors="pt", return_dict=True).to("cuda")
        with torch.no_grad():
            gen = model.generate(**ids, max_new_tokens=cfg.max_new_tokens, do_sample=False)
        reply = tok.decode(gen[0, ids["input_ids"].shape[1]:], skip_special_tokens=True).strip()
        lines += [f"\n## {name}\n", "\n".join("> " + line for line in reply.splitlines())]
    lines.append(f"\nrun.md: {(out / 'run.md').resolve()}")
    (out / "run.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
