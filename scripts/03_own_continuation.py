"""Let the reader model write its own "Gaberil" continuation of the source reasoning, and read its state as it writes.

The prompt is the source text up to "Otherwise, I'll use Gaberil from here." The model samples a few continuations (raw
text). For each generated token the script prints two reads: `before` = late layers of the position that produced the
token (what the model was about to say), and `at` = middle layers of the token itself (what the model made of it).
Writes <out>/run.md.

  uv run python scripts/03_own_continuation.py --model Qwen/Qwen3.5-4B --lens J++ --why "..."
"""

import time
from dataclasses import dataclass
from pathlib import Path

import torch
import tyro
from tabulate import tabulate
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import load_maps, read_forward
from gaberil.prompts import SAMPLE

BEFORE_BAND, AT_BAND = (0.65, 0.90), (0.35, 0.65)  # share of depth; where the glossary control of script 02 reads best
CHUNK = 128


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-4B"
    lens: str = "J++"
    why: str = ""
    n_samples: int = 5
    prefill_words: int = 12  # words of the source Gaberil sentence given before the model continues (0: none; 12: up to "soca:")
    max_new_tokens: int = 40
    temperature: float = 1.0
    seed: int = 0
    top_k: int = 5
    out: str = "outputs"


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_03_own_continuation_{cfg.model.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16).to("cuda").eval()
    n_layers, d_model = model.config.num_hidden_layers, model.config.hidden_size
    maps = load_maps(cfg.model, cfg.lens, d_model, n_layers)
    gaberil = SAMPLE["gaberil"].split(" ")
    prefill, rest = " ".join(gaberil[:cfg.prefill_words]), " ".join(gaberil[cfg.prefill_words:])
    prompt = (SAMPLE["prompt_shown"] + SAMPLE["reasoning_before_switch"]).replace("[...] ", "") + prefill
    prompt_ids = tok(prompt, add_special_tokens=False, return_tensors="pt").input_ids.to("cuda")
    n_prompt = prompt_ids.shape[1]

    # 1. Continuations: the source's own Gaberil sentence (forced), one greedy, and samples.
    torch.manual_seed(cfg.seed)
    texts = {"source sentence (forced)": tok((" " if prefill else "") + rest, add_special_tokens=False, return_tensors="pt").input_ids.to("cuda")}
    with torch.no_grad():
        gen = lambda **kw: model.generate(prompt_ids, max_new_tokens=cfg.max_new_tokens, pad_token_id=tok.eos_token_id, **kw)[:, n_prompt:]  # noqa: E731
        texts["greedy"] = gen(do_sample=False)
        for i in range(cfg.n_samples):
            texts[f"sample {i}"] = gen(do_sample=True, temperature=cfg.temperature, top_p=1.0, top_k=0)

    # 2. Residuals at the last prompt token and every continuation token.
    kept = [(i, s.strip()) for i, s in enumerate(tok.batch_decode([[i] for i in range(model.get_output_embeddings().weight.shape[0])]))]
    kept = [(i, s) for i, s in kept if s and "\ufffd" not in s and (s.isalpha() or s.isdigit())]
    kept_ids, kept_str = torch.tensor([i for i, _ in kept], device="cuda"), [s for _, s in kept]
    H, spans = [], {}
    with torch.no_grad():
        for name, cont in texts.items():
            o = model(input_ids=torch.cat([prompt_ids, cont], 1), output_hidden_states=True)
            resid = torch.stack(o.hidden_states[1:-1])[:, 0, n_prompt - 1:].float()  # [block, 1 + len(cont), d]
            spans[name] = (sum(h.shape[1] for h in H), cont[0].tolist())
            H.append(resid)
        o = model(input_ids=prompt_ids, output_hidden_states=True)  # the English prompt: reference population for the z-scores
        H.append(torch.stack(o.hidden_states[1:-1])[:, 0].float())
    H = torch.cat(H, 1)

    def band_tops(band: tuple[float, float]) -> torch.Tensor:
        layers = [layer for layer in range(n_layers - 1) if band[0] <= (layer + 1) / n_layers < band[1]]
        z_sum = 0
        with torch.no_grad():
            for layer in layers:
                J = maps[layer].to("cuda")
                s = torch.cat([read_forward(model, H[layer, i:i + CHUNK], J)[:, kept_ids] for i in range(0, H.shape[1], CHUNK)])
                z_sum = z_sum + (s - s.mean(0)) / s.std(0).clamp_min(1e-6)
        return z_sum.topk(cfg.top_k).indices.cpu()

    before, at = band_tops(BEFORE_BAND), band_tops(AT_BAND)
    words = lambda idx: ", ".join(kept_str[j] for j in idx.tolist())  # noqa: E731

    # 3. Report.
    lines = [f"# The reader writes its own continuation: {cfg.model}, {cfg.lens} lens\n", f"why: {cfg.why}\n",
             f"- prompt: the source text up to its switch to Gaberil, then the first {cfg.prefill_words} words of the source's Gaberil sentence "
             f"({n_prompt} tokens, raw text). It ends:\n",
             "> " + prompt[-260:].strip().replace("\n\n", "\n>\n> "),
             f"\n- `before` = blocks at {BEFORE_BAND} of depth, at the position that produced the token; `at` = blocks at {AT_BAND} of depth, "
             "at the token. Top tokens by z-score over all positions of this run (prompt and continuations).\n",
             "## Continuations\n"]
    lines += [f"- {name}: `{tok.decode(ids).replace(chr(10), ' / ')}`" for name, (_, ids) in spans.items()]
    for name, (start, ids) in spans.items():
        lines.append(f"\n## {name}\n")
        lines.append(tabulate([{"token": repr(tok.decode([t])), "before (late)": words(before[start + k]), "at (mid)": words(at[start + k + 1])}
                               for k, t in enumerate(ids)], headers="keys", tablefmt="pipe"))
    lines.append(f"\nrun.md: {(out / 'run.md').resolve()}\ntotal {time.perf_counter() - t0:.0f}s; peak GPU {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
    (out / "run.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
