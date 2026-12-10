"""Run every prompt through a model once and save everything later tables need: residuals and lens reads at every token and block.

Works for any decoder in transformers whose blocks are a ModuleList named `layers` with the final norm beside it.
Writes into <out>/<time>_00_extract_<model>/:

  residuals.safetensors   {prompt name: [block, token, d] fp16}, the output of every block at every token
  reads.parquet           one row per lens x block x token: the top-20 token ids by lens probability (softmax over the whole
                          vocabulary) and the top-20 word-like token ids by z-score (the score minus its mean over all tokens of
                          this run, divided by its spread)
  positions.parquet       one row per token: prompt, position, token, character span, and the word of the sentence it ends
  vocab.parquet           token id -> string, and whether it is word-like (whole letters or digits)
  meta.json               model, lenses and their blocks, the prompts

  uv run python scripts/00_extract.py --model Qwen/Qwen3.5-4B --why "..."
  uv run python scripts/00_extract.py --smoke
"""

import json
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import torch
import tyro
from loguru import logger
from safetensors.torch import save_file
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import LENS_FILES, load_maps
from gaberil.prompts import conditions, strip_punct

SMOKE_MODEL = "wassname/qwen3.5-8lyr-tiny-random"
TOP = 20
CHUNK = 128


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-4B"
    why: str = ""
    smoke: bool = False
    out: str = "outputs"


def find_blocks(model) -> tuple[torch.nn.ModuleList, torch.nn.Module]:
    """The decoder blocks and the final norm that sits beside them."""
    n = model.config.num_hidden_layers
    found = [(name, m) for name, m in model.named_modules() if isinstance(m, torch.nn.ModuleList) and len(m) == n and name.split(".")[-1] == "layers"]
    name, blocks = min(found, key=lambda c: c[0].count("."))
    return blocks, model.get_submodule(name.rsplit(".", 1)[0]).norm


def fixed_list(a: np.ndarray) -> pa.FixedSizeListArray:
    return pa.FixedSizeListArray.from_arrays(pa.array(a.reshape(-1)), a.shape[-1])


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    model_name = SMOKE_MODEL if cfg.smoke else cfg.model
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_00_extract_{model_name.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(model_name)
    # use_kernels=False: with a device_map, transformers would swap in hub CUDA kernels; every run uses the reference PyTorch code.
    if cfg.smoke:
        model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.float32, use_kernels=False).eval()
    elif torch.cuda.device_count() > 1:
        model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.bfloat16, device_map="auto", use_kernels=False).eval()
    else:
        model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    head = model.get_output_embeddings()
    blocks, norm = find_blocks(model)
    device, input_device = head.weight.device, model.get_input_embeddings().weight.device
    n_layers, d_model = len(blocks), model.config.hidden_size

    def unembed(x: torch.Tensor) -> torch.Tensor:
        return head(norm(x.float()).to(head.weight.dtype)).float()

    # 1. One forward pass per prompt; block outputs taken with hooks.
    captured = {}
    hooks = [b.register_forward_hook(lambda m, a, o, i=i: captured.__setitem__(i, (o[0] if isinstance(o, tuple) else o).detach()))
             for i, b in enumerate(blocks)]
    resid, pos_rows, prompts = {}, [], {}
    for cond in conditions():
        enc = tok(cond.text, return_offsets_mapping=True)
        ids, offsets = enc["input_ids"], enc["offset_mapping"]
        word_end, start = {}, len(cond.context)
        for w, word in enumerate(cond.words):
            end = start + len(strip_punct(word))
            (t,) = [t for t, (a, b) in enumerate(offsets) if a < end <= b]
            word_end[t] = w
            start += len(word) + 1
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids], device=input_device))
            agree = (unembed(captured[n_layers - 1][0].to(device)).argmax(-1) == o.logits[0].to(device).argmax(-1)).float().mean().item()
        assert agree > 0.98, f"norm and head applied to the last block's output do not give the model's logits (agreement {agree:.2f})"
        resid[cond.name] = torch.stack([captured[i][0].to("cpu", torch.float16) for i in range(n_layers)])  # [block, token, d]
        prompts[cond.name] = {"text": cond.text, "n_context_chars": len(cond.context), "words": [strip_punct(w) for w in cond.words]}
        for t, (i, (a, b)) in enumerate(zip(ids, offsets)):
            pos_rows.append({"prompt": cond.name, "pos": t, "token_id": i, "token": tok.decode([i]), "char_start": a, "char_end": b,
                             "in_sentence": a >= len(cond.context) and b > a, "word_i": word_end.get(t, -1),
                             "word": strip_punct(cond.words[word_end[t]]) if t in word_end else None})
    for h in hooks:
        h.remove()
    assert all(torch.isfinite(r.float()).all() for r in resid.values()), "a residual overflowed fp16"
    save_file(resid, out / "residuals.safetensors")
    pq.write_table(pa.Table.from_pylist([{"row": i, **r} for i, r in enumerate(pos_rows)]), out / "positions.parquet")
    n = len(pos_rows)
    logger.info(f"{n} tokens in {len(resid)} prompts, {n_layers} blocks, width {d_model}; residuals saved; {time.perf_counter() - t0:.0f}s")

    strings = [s for s in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    kept_mask = np.array([bool(s.strip()) and "\ufffd" not in s and (s.strip().isalpha() or s.strip().isdigit()) for s in strings])
    pq.write_table(pa.table({"token_id": np.arange(len(strings), dtype=np.int32), "token": strings, "word_like": kept_mask}), out / "vocab.parquet")
    kept_ids = torch.tensor(np.flatnonzero(kept_mask), device=device)

    # 2. Reads: every lens, every block it has, every token. Two passes per block: the mean and spread per vocabulary token, then the z-scores.
    H = torch.cat([resid[c.name] for c in conditions()], 1)  # [block, n, d] fp16, on the CPU
    lens_names = ["logit"] + (["J"] if cfg.smoke else [name for name in LENS_FILES[model_name] if name != "S"])
    lens_layers = {}
    writer = None
    for lens in lens_names:
        maps = None if lens == "logit" else load_maps(model_name, lens, d_model, n_layers, cfg.smoke)
        layers = list(range(n_layers)) if maps is None else sorted(maps)
        lens_layers[lens] = layers
        top_ids, top_p = np.zeros((len(layers), n, TOP), np.int32), np.zeros((len(layers), n, TOP), np.float32)
        ztop_ids, ztop_z = np.zeros((len(layers), n, TOP), np.int32), np.zeros((len(layers), n, TOP), np.float32)
        for li, layer in enumerate(layers):
            J = None if maps is None else maps[layer].to(device).float()
            with torch.no_grad():
                def logits(i: int) -> torch.Tensor:
                    h = H[layer, i:i + CHUNK].to(device).float()
                    return unembed(h if J is None else h @ J.T)

                total, total_sq = torch.zeros(len(kept_ids), device=device, dtype=torch.float64), torch.zeros(len(kept_ids), device=device, dtype=torch.float64)
                for i in range(0, n, CHUNK):
                    lg = logits(i)
                    p, ids = lg.softmax(-1).topk(TOP)
                    top_ids[li, i:i + CHUNK], top_p[li, i:i + CHUNK] = ids.cpu().numpy(), p.cpu().numpy()
                    s = lg[:, kept_ids].double()
                    total, total_sq = total + s.sum(0), total_sq + (s * s).sum(0)
                mean = total / n
                std = (total_sq / n - mean * mean).clamp_min(1e-12).sqrt()
                for i in range(0, n, CHUNK):
                    z, idx = ((logits(i)[:, kept_ids].double() - mean) / std).topk(TOP)
                    ztop_ids[li, i:i + CHUNK], ztop_z[li, i:i + CHUNK] = kept_ids[idx].cpu().numpy(), z.float().cpu().numpy()
        table = pa.table({"lens": pa.array([lens] * (len(layers) * n)).dictionary_encode(),
                          "layer": np.repeat(np.array(layers, np.int16), n), "row": np.tile(np.arange(n, dtype=np.int32), len(layers)),
                          "top_ids": fixed_list(top_ids), "top_p": fixed_list(top_p), "ztop_ids": fixed_list(ztop_ids), "ztop_z": fixed_list(ztop_z)})
        writer = writer or pq.ParquetWriter(out / "reads.parquet", table.schema, compression="zstd")
        writer.write_table(table)
        del maps
        logger.info(f"{lens}: {len(layers)} blocks x {n} tokens read; {time.perf_counter() - t0:.0f}s")
    writer.close()
    (out / "meta.json").write_text(json.dumps({"model": model_name, "why": cfg.why, "n_layers": n_layers, "d_model": d_model, "top": TOP,
                                               "lenses": lens_layers, "prompts": prompts, "smoke": cfg.smoke}, indent=1, ensure_ascii=False))
    sizes = {f.name: f"{f.stat().st_size / 2**20:.0f} MiB" for f in sorted(out.iterdir())}
    print(f"wrote {out.resolve()}: {sizes}\ntotal {time.perf_counter() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(tyro.cli(Config))
