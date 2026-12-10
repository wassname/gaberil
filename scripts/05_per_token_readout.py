"""Read every token of the source prompt plus the Gaberil sentence through each lens, and write one table row per token.

The prompt is Anthropic's text only (no glossary, no explanation). Writes <out>/run.md: the prompt, then a table with
the top tokens of each lens at every token position.

  uv run python scripts/05_per_token_readout.py --model Qwen/Qwen3.6-27B --why "..."
  uv run python scripts/05_per_token_readout.py --smoke
"""

import time
from dataclasses import dataclass
from pathlib import Path

import torch
import tyro
from tabulate import tabulate
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import LENS_FILES, load_maps, read_forward
from gaberil.prompts import SAMPLE

SMOKE_MODEL = "wassname/qwen3.5-8lyr-tiny-random"
CHUNK = 128


@dataclass
class Config:
    model: str = "Qwen/Qwen3.6-27B"
    why: str = ""
    smoke: bool = False
    depth: tuple[float, float] = (0.61, 0.9)  # blocks with lo <= (block + 1) / n_blocks < hi; blocks 39 to 56 of 64
    top_k: int = 6
    out: str = "outputs"


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    model_name = SMOKE_MODEL if cfg.smoke else cfg.model
    device = "cpu" if cfg.smoke else "cuda"
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_05_per_token_readout_{model_name.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.float32 if cfg.smoke else torch.bfloat16, use_kernels=False).to(device).eval()
    head = model.get_output_embeddings()
    n_layers, d_model = model.config.num_hidden_layers, model.config.hidden_size
    lens_names = ["J"] if cfg.smoke else [name for name in LENS_FILES[model_name] if name != "S"]
    blocks = [b for b in range(n_layers - 1) if cfg.depth[0] <= (b + 1) / n_layers < cfg.depth[1]]

    context = (SAMPLE["prompt_shown"] + SAMPLE["reasoning_before_switch"]).replace("[...] ", "")  # the figure's own elisions
    prompt = context + SAMPLE["gaberil"]
    enc = tok(prompt, add_special_tokens=False, return_offsets_mapping=True)
    ids = enc["input_ids"]
    n_context = sum(b <= len(context) for _, b in enc["offset_mapping"])
    with torch.no_grad():
        o = model(input_ids=torch.tensor([ids], device=device), output_hidden_states=True)
    # Qwen3.5 in transformers: hidden_states[l + 1] is block l's output for l < n_layers - 1; the last entry is after the final norm.
    assert torch.equal(head(o.hidden_states[-1]), o.logits), "hidden_states[-1] is not the final norm's output"
    H = torch.stack(o.hidden_states[1:-1])[:, 0].float()  # [block, pos, d]

    strings = [s.strip() for s in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    kept = [i for i, s in enumerate(strings) if s and "\ufffd" not in s and (s.isalpha() or s.isdigit())]
    kept_ids, kept_str = torch.tensor(kept, device=device), [strings[i] for i in kept]

    tops = {}
    for lens in lens_names:
        maps = load_maps(model_name, lens, d_model, n_layers, cfg.smoke)
        z_sum = 0
        with torch.no_grad():
            for b in blocks:
                J = maps[b].to(device)
                s = torch.cat([read_forward(model, H[b, i:i + CHUNK], J)[:, kept_ids] for i in range(0, len(ids), CHUNK)])
                z_sum = z_sum + (s - s.mean(0)) / s.std(0).clamp_min(1e-6)
        tops[lens] = [", ".join(kept_str[j] for j in row) for row in z_sum.topk(cfg.top_k).indices.tolist()]
        del maps

    rows = [{"#": t, "token": "`" + tok.decode([i]).replace("\n", "\\n").replace("|", "\\|") + "`", **{f"{lens} lens": tops[lens][t] for lens in lens_names}}
            for t, i in enumerate(ids)]
    lines = [f"# Per-token lens readout: {model_name}\n", f"why: {cfg.why}\n",
             f"- prompt: the source prompt and reasoning from Anthropic's figure, then its Gaberil sentence; {len(ids)} tokens, raw text, no chat template. "
             "Nothing else is given to the model.",
             f"- lenses {lens_names}; blocks {blocks[0]} to {blocks[-1]} of {n_layers} (pooled)",
             "- a read is the top tokens by z-score: each token's lens score minus its mean over the positions of this prompt, divided by its spread, "
             "summed over the blocks. Only tokens that are whole letters or digits are shown.",
             "- a read at a token mixes what the model made of that token and what it expects next.\n",
             "## The prompt\n", "\n".join("> " + line for line in prompt.split("\n")),
             f"\n## The Gaberil sentence, token by token (tokens {n_context} to {len(ids) - 1})\n",
             tabulate(rows[n_context:], headers="keys", tablefmt="pipe"),
             f"\n## The English before it (tokens 0 to {n_context - 1})\n",
             tabulate(rows[:n_context], headers="keys", tablefmt="pipe"),
             f"\nrun.md: {(out / 'run.md').resolve()}\ntotal {time.perf_counter() - t0:.0f}s"]
    (out / "run.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
