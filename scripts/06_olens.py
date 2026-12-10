"""Read the Gaberil sentence with the O-lens (oracle lens) of Qwen3.6-27B: prose about each word's activation.

The O-lens is a LoRA on the same model. One activation is put in a slot of a fixed carrier prompt, and the model with
the adapter writes a few bullets about it. Activations are captured from the base model before the adapter is loaded.
The read follows WorkspaceBench's reference (docs/vendor/workspace-bench src/wsbench/produce/methods.py OLens, MIT):
the carrier prompt, the slot vector alpha * h / |h| with alpha 16000, and its sampling settings.

Writes <out>/run.md (one table per prompt: word by layer) and <out>/olens.jsonl (every generation).

  uv run python scripts/06_olens.py --why "..."                               # Qwen3.6-27B, needs about 60 GB of GPU memory
  uv run python scripts/06_olens.py --model Qwen/Qwen3.5-4B --adapter "" --layers 12 16   # dry run of the mechanics, no O-lens
"""

import json
import time
from dataclasses import dataclass
from pathlib import Path

import torch
import tyro
from huggingface_hub import snapshot_download
from tabulate import tabulate
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import NEURONPEDIA
from gaberil.prompts import conditions, strip_punct

CARRIER = ("An activation vector from layer {layer} of a language model is enclosed in activation tags: <activation>{char}</activation>. "
           "Produce distinct concepts that encode this activation, each as a '- ' bullet on its own line.")
PROMPTS = ("gaberil_ctx", "gaberil_bare", "permuted_ctx", "english_ctx")  # source text + sentence; sentence alone; words moved; English control


@dataclass
class Config:
    model: str = "Qwen/Qwen3.6-27B"
    adapter: str = "qwen3.6-27b/oracle"  # folder in neuronpedia/jacobian-lens; "" = no adapter (dry run)
    layers: tuple[int, ...] = (28, 36, 44, 52)  # block outputs; the adapter was trained on 20, 24, ..., 60
    alpha: float = 16000.0
    why: str = ""
    max_new_tokens: int = 96
    batch: int = 32
    seed: int = 0
    out: str = "outputs"


def carrier_prompt(tok, layer: int) -> tuple[list[int], int]:
    """Token ids of the carrier prompt for `layer`, and the index of its one-token slot (as in WorkspaceBench)."""
    for code in range(0x3200, 0x3400):
        char = chr(code)
        ids = tok(char, add_special_tokens=False)["input_ids"]
        if len(ids) != 1:
            continue
        out = tok.apply_chat_template([{"role": "user", "content": CARRIER.format(layer=layer, char=char)}], tokenize=True,
                                      add_generation_prompt=True, enable_thinking=False)
        rendered = list(out["input_ids"] if hasattr(out, "keys") else out)
        slots = [i for i, t in enumerate(rendered) if t == ids[0]]
        if len(slots) == 1:
            return rendered, slots[0]
    raise ValueError("no enclosed ideograph is a single token in the carrier prompt")


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_06_olens_{cfg.model.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    conds = {c.name: c for c in conditions()}

    # 1. Activations of the base model at the last token of each word (block outputs).
    cells = []  # one per (prompt, word): {"prompt", "w", "word", "h": {layer: vector}}
    for name in PROMPTS:
        cond = conds[name]
        enc = tok(cond.text, return_offsets_mapping=True, add_special_tokens=False)
        with torch.no_grad():
            o = model(input_ids=torch.tensor([enc["input_ids"]], device="cuda"), output_hidden_states=True)
        start = len(cond.context)
        for w, word in enumerate(cond.words):
            end = start + len(strip_punct(word))
            (t,) = [t for t, (a, b) in enumerate(enc["offset_mapping"]) if a < end <= b]
            cells.append({"prompt": name, "w": w, "word": strip_punct(word), "h": {layer: o.hidden_states[layer + 1][0, t].float() for layer in cfg.layers}})
            start += len(word) + 1
        del o
    assert max(cfg.layers) < model.config.num_hidden_layers - 1  # hidden_states[l + 1] is block l's output only below the last block

    # 2. The O-lens adapter (not merged, so the weights that write the prose are the published ones).
    if cfg.adapter:
        from peft import PeftModel

        repo, revision = NEURONPEDIA
        local = snapshot_download(repo, revision=revision, allow_patterns=[f"{cfg.adapter}/adapter_*"])
        model = PeftModel.from_pretrained(model, f"{local}/{cfg.adapter}").eval()

    # 3. One generation per cell and layer: the slot's input embedding is replaced by alpha * unit(h).
    torch.manual_seed(cfg.seed)
    embed = model.get_input_embeddings()
    log = (out / "olens.jsonl").open("w")
    for layer in cfg.layers:
        ids, slot = carrier_prompt(tok, layer)
        for i in range(0, len(cells), cfg.batch):
            group = cells[i:i + cfg.batch]
            with torch.no_grad():
                e = embed(torch.tensor([ids] * len(group), device="cuda")).clone()
                v = torch.stack([c["h"][layer] for c in group])
                e[:, slot] = (cfg.alpha * v / v.norm(dim=-1, keepdim=True)).to(e.dtype)
                gen = model.generate(inputs_embeds=e, attention_mask=torch.ones(len(group), len(ids), device="cuda", dtype=torch.long),
                                     do_sample=True, temperature=1.0, top_p=0.95, top_k=64, max_new_tokens=cfg.max_new_tokens,
                                     pad_token_id=tok.pad_token_id or tok.eos_token_id)
            for c, text in zip(group, tok.batch_decode(gen, skip_special_tokens=True)):
                c.setdefault("read", {})[layer] = text.strip()
                log.write(json.dumps({"prompt": c["prompt"], "w": c["w"], "word": c["word"], "layer": layer, "read": text.strip()}, ensure_ascii=False) + "\n")
        print(f"layer {layer} done, {time.perf_counter() - t0:.0f}s", flush=True)
    log.close()

    # 4. Report.
    flat = lambda s: " / ".join(b.lstrip("- ").strip() for b in s.splitlines() if b.strip()).replace("|", "\\|")  # noqa: E731
    lines = [f"# O-lens readout of the Gaberil sentence: {cfg.model}\n", f"why: {cfg.why}\n",
             f"- adapter: {cfg.adapter or 'none (dry run)'}; block outputs {list(cfg.layers)}; slot vector {cfg.alpha:g} × unit(h); "
             f"one sample per cell, temperature 1, top-p 0.95, top-k 64, up to {cfg.max_new_tokens} new tokens, seed {cfg.seed}",
             "- each cell is what the model with the adapter wrote about the activation at the last token of the word; bullets are joined with ' / '",
             "- prompts: `gaberil_ctx` = Anthropic's text then the Gaberil sentence; `gaberil_bare` = the sentence alone; "
             "`permuted_ctx` = the same text with the invented words moved; `english_ctx` = the same text then an English sentence (check that the O-lens works here)",
             "SHOULD: in `english_ctx` the bullets name the English word or its sense, ELSE the O-lens is not working in this setup and the other tables mean nothing.\n"]
    for name in PROMPTS:
        lines.append(f"\n## {name}\n")
        lines.append(tabulate([{"word": c["word"], **{f"block {layer}": flat(c["read"][layer]) for layer in cfg.layers}} for c in cells if c["prompt"] == name],
                              headers="keys", tablefmt="pipe"))
    lines.append(f"\nrun.md: {(out / 'run.md').resolve()}\ntotal {time.perf_counter() - t0:.0f}s; peak GPU {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
    (out / "run.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
