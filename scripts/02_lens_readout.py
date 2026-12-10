"""Read each word of the Gaberil sentence through residual-stream lenses (logit, J, J++, R, S).

Writes <out>/run.md (tables; the last one is the summary) and <out>/reads.jsonl (top tokens per token, layer, lens).

  uv run python scripts/02_lens_readout.py --model Qwen/Qwen3.5-9B --why "..."
  uv run python scripts/02_lens_readout.py --smoke        # tiny random model, random lens maps, CPU
"""

import json
import time
from dataclasses import dataclass
from pathlib import Path

import torch
import tyro
from loguru import logger
from tabulate import tabulate
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import LENS_FILES, load_maps, read_backward, read_forward
from gaberil.prompts import FUNCTION_WORDS, GLOSS, conditions, strip_punct

SMOKE_MODEL = "wassname/qwen3.5-8lyr-tiny-random"
BANDS = {"early": (0.10, 0.35), "mid": (0.35, 0.65), "late": (0.65, 0.90)}  # share of depth, (block + 1) / n_blocks


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-4B"
    why: str = ""  # why the run exists and how to read its result; opens run.md
    smoke: bool = False
    top_k: int = 6
    out: str = "outputs"


def band_of(layer: int, n_layers: int) -> str | None:
    depth = (layer + 1) / n_layers
    return next((name for name, (lo, hi) in BANDS.items() if lo <= depth < hi), None)


def kept_vocab(tok, vocab_size: int) -> tuple[torch.Tensor, list[str]]:
    """Ids and stripped strings of tokens that are whole letters or digits (any script): the display vocabulary."""
    strings = [s.strip() for s in tok.batch_decode([[i] for i in range(vocab_size)])]
    ids = [i for i, s in enumerate(strings) if s and "\ufffd" not in s and (s.isalpha() or s.isdigit())]
    return torch.tensor(ids), [strings[i] for i in ids]


def md(rows: list[dict], floatfmt: str = ".2f") -> str:
    return tabulate(rows, headers="keys", tablefmt="pipe", floatfmt=floatfmt)


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    model_name = SMOKE_MODEL if cfg.smoke else cfg.model
    device = "cpu" if cfg.smoke else "cuda"
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_02_lens_readout_{model_name.split('/')[-1]}"
    out.mkdir(parents=True)
    log = (out / "run.md").open("w")

    def say(text: str = "") -> None:
        print(text, flush=True)
        log.write(text + "\n")
        log.flush()

    tok = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.float32 if cfg.smoke else torch.bfloat16).to(device).eval()
    n_layers, d_model = model.config.num_hidden_layers, model.config.hidden_size
    lens_names = ["logit"] + (["J", "S"] if cfg.smoke else list(LENS_FILES[model_name]))
    say(f"# Lens readout of the Gaberil sentence: {model_name}\n")
    say(f"why: {cfg.why}\n")
    say(f"- model {model_name}, {n_layers} blocks, width {d_model}, raw text (no chat template); lenses {lens_names}")
    say("- a read is the top tokens by z-score: each token's score minus its mean over all positions of this run, "
        "divided by its spread. Only tokens that are whole letters or digits are shown.")
    say(f"- bands pool the z-scores over layers by depth: {BANDS}\n")

    # 1. Residuals at every block output, for the positions we keep.
    rows, hidden, final_logits = [], [], []
    for cond in conditions():
        enc = tok(cond.text, return_offsets_mapping=True, add_special_tokens=False)
        ids, offsets = enc["input_ids"], enc["offset_mapping"]
        word_at = {}  # token index -> word index, at the last token of each word (punctuation left out)
        start = len(cond.context)
        for w, word in enumerate(cond.words):
            end = start + len(strip_punct(word))
            (t,) = [t for t, (a, b) in enumerate(offsets) if a < end <= b]
            word_at[t] = w
            start += len(word) + 1
        first = min(word_at)
        say(f"- {cond.name}: {len(ids)} tokens; sentence: " + "|".join(tok.decode([i]) for i in ids[first - 2 if cond.context else 0:]))
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids], device=device), output_hidden_states=True)
        assert len(o.hidden_states) == n_layers + 1
        # Qwen3.5 in transformers: hidden_states[l + 1] is block l's output for l < n_layers - 1; the last entry is after the final norm.
        head = model.get_output_embeddings()
        assert torch.equal(head(o.hidden_states[-1]), o.logits), "hidden_states[-1] is not the final norm's output"
        resid = torch.stack(o.hidden_states[1:-1])[:, 0].float()  # [block, pos, d], blocks 0 .. n_layers - 2
        keep_all = cond.name in ("gaberil_bare", "gaberil_ctx")  # the context is the same in every *_ctx prompt
        for t in range(len(ids)):
            if keep_all or t >= first - 2:
                rows.append({"cond": cond.name, "pos": t, "token_id": ids[t], "token": tok.decode([ids[t]]),
                             "word_i": word_at.get(t), "word": strip_punct(cond.words[word_at[t]]) if t in word_at else None,
                             "in_sentence": t >= first - 2 if cond.context else True})
                hidden.append(resid[:, t])
                final_logits.append(o.logits[0, t].float())
    H = torch.stack(hidden, 1)  # [block, n, d]
    final_logp = torch.stack(final_logits).log_softmax(-1)
    n = len(rows)
    english = torch.tensor([r["cond"] == "english_ctx" or (r["cond"] == "gaberil_ctx" and not r["in_sentence"]) for r in rows], device=device)
    token_ids = torch.tensor([r["token_id"] for r in rows], device=device)
    kept_ids, kept_str = kept_vocab(tok, model.get_output_embeddings().weight.shape[0])
    kept_ids = kept_ids.to(device)
    say(f"\n{n} positions kept ({int(english.sum())} of them English text for the lens checks); display vocabulary {len(kept_str)} tokens; "
        f"{time.perf_counter() - t0:.0f}s\n")

    def word_row(cond: str, w: int) -> int:
        (i,) = [i for i, r in enumerate(rows) if r["cond"] == cond and r["word_i"] == w]
        return i

    conds = {c.name: c for c in conditions()}
    lower = [s.lower() for s in kept_str]

    def targets(words: list[str]) -> torch.Tensor:
        wanted = {w.lower() for w in words}
        return torch.tensor([i for i, s in enumerate(lower) if s in wanted], dtype=torch.long)

    # 2. Read every position through every lens at every block.
    E = model.get_input_embeddings().weight
    reads = (out / "reads.jsonl").open("w")
    checks, band_z = [], {}  # band_z[lens, band] = [n, kept] mean z
    for lens in lens_names:
        maps = None if lens == "logit" else load_maps(model_name, lens, d_model, n_layers, cfg.smoke)
        counts = {b: 0 for b in BANDS}
        for layer in range(n_layers - 1):
            with torch.no_grad():
                if lens == "S":
                    scores = read_backward(H[layer], maps[layer].to(device), E)
                    top = scores[english].topk(10).indices
                    hit = top == token_ids[english, None]
                    checks.append({"lens": lens, "layer": layer, "top1": hit[:, 0].float().mean().item(), "top10": hit.any(1).float().mean().item()})
                else:
                    scores = read_forward(model, H[layer], None if maps is None else maps[layer].to(device))
                    logp = scores[english].log_softmax(-1)
                    agree = (logp.argmax(-1) == final_logp[english].argmax(-1)).float().mean().item()
                    kl = (final_logp[english].exp() * (final_logp[english] - logp)).sum(-1).mean().item()
                    checks.append({"lens": lens, "layer": layer, "top1": agree, "kl": kl})
                s = scores[:, kept_ids]
                del scores
                raw_top = s.topk(cfg.top_k).indices.cpu()
                z = (s - s.mean(0)) / s.std(0).clamp_min(1e-6)
                z_top = z.topk(cfg.top_k).indices.cpu()
                band = band_of(layer, n_layers)
                if band:
                    band_z[lens, band] = band_z.get((lens, band), 0) + z
                    counts[band] += 1
            for i, r in enumerate(rows):
                if r["in_sentence"]:
                    reads.write(json.dumps({**r, "lens": lens, "layer": layer, "raw": [kept_str[j] for j in raw_top[i]],
                                            "z": [kept_str[j] for j in z_top[i]]}, ensure_ascii=False) + "\n")
        for b in BANDS:
            assert counts[b] > 0, (b, n_layers)
            band_z[lens, b] = (band_z[lens, b] / counts[b]).cpu()
        del maps
        logger.info(f"{lens} read in {time.perf_counter() - t0:.0f}s; peak GPU {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB"
                    if device == "cuda" else f"{lens} read")
    reads.close()

    # 3. Lens checks on English text.
    say("## Check: do the lenses work on English text here?\n")
    say("SHOULD: at mid depth the J, J++ and R lenses agree with the model's own next token more often than the logit lens, and "
        "all rise toward 100% at the last blocks. ELSE the maps are read at the wrong block.")
    say("SHOULD: the S lens names the current input token at the first blocks (top-1 well above 50%), falling with depth. "
        "ELSE the S read uses the wrong map, block or embedding matrix.\n")
    grid = sorted({0, 1, 2, *range(3, n_layers - 1, max(1, n_layers // 8)), n_layers - 2})
    say("Forward lenses: share of English positions where the lens's top token is the model's own next-token choice.\n")
    say(md([{"block": layer, **{c["lens"]: c["top1"] for c in checks if c["layer"] == layer and c["lens"] != "S"}} for layer in grid], ".0%"))
    say("\nForward lenses: KL(model's next-token distribution ‖ lens), nats, lower is closer.\n")
    say(md([{"block": layer, **{c["lens"]: c["kl"] for c in checks if c["layer"] == layer and c["lens"] != "S"}} for layer in grid]))
    say("\nS lens: share of English positions where the current input token is its top-1 / in its top-10 (whole vocabulary, raw scores).\n")
    say(md([{"block": c["layer"], "top-1": c["top1"], "top-10": c["top10"]} for c in checks if c["lens"] == "S" and c["layer"] in grid], ".0%"))

    def tops(lens: str, band: str, row: int) -> str:
        return ", ".join(kept_str[j] for j in band_z[lens, band][row].topk(cfg.top_k).indices.tolist())

    def rank(lens: str, band: str, row: int, target: torch.Tensor) -> int:
        zr = band_z[lens, band][row]
        return int((zr > zr[target].max()).sum()) + 1

    # 4. The reads, one table per prompt and lens.
    say("\n## Reads at the last token of each word\n")
    for cond in conds.values():
        for lens in lens_names:
            say(f"\n### {cond.name}, {lens} lens\n")
            say(md([{"word": strip_punct(word), **{b: tops(lens, b, word_row(cond.name, w)) for b in BANDS}} for w, word in enumerate(cond.words)]))

    # 5. Can a lens name a real English word at its own position? (what a good rank looks like)
    say("\n## Check: rank of an English word itself at its own position (english_ctx)\n")
    say(f"Rank among the {len(kept_str)} display tokens, 1 is best, of the word's own token (any case) in the read at its last token. "
        "Median over the words of the English control sentence that are one display token.\n")
    eng = [(w, targets([strip_punct(word)])) for w, word in enumerate(conds["english_ctx"].words)]
    eng = [(w, t) for w, t in eng if len(t)]
    say(md([{"lens": lens, **{b: torch.tensor([rank(lens, b, word_row("english_ctx", w), t) for w, t in eng]).float().median().item()
                              for b in BANDS}} for lens in lens_names], ".0f"))
    say(f"\n({len(eng)} words. Chance is about {len(kept_str) // 2}.)")

    # 6. Rank of Claude's earlier gloss at each Gaberil word.
    say("\n## Rank of the guessed English gloss at each Gaberil word\n")
    say("The gloss was written before any lens was run (src/gaberil/prompts.py GLOSS). Rank 1 is best. "
        "`own` = at the word in gaberil_ctx; `bare` = same word with no English context; "
        "`other word, same slot` = the slot holds a different Gaberil word (permuted_ctx); "
        "`other slots` = median rank of the same gloss at the other Gaberil words of gaberil_ctx.")
    say("SHOULD: if the coined word carries the meaning, `own` is far below `other word, same slot` and `other slots`. "
        "If only the context carries it, the three are alike.\n")
    gab = conds["gaberil_ctx"].words
    gloss_summary = []
    for lens in lens_names:
        for band in BANDS:
            table = []
            for w, word in enumerate(gab):
                word = strip_punct(word)
                target = targets(GLOSS.get(word, []))
                if not len(target):
                    continue
                others = [rank(lens, band, word_row("gaberil_ctx", v), target) for v, other in enumerate(gab) if strip_punct(other) != word]
                table.append({"word": word, "gloss": "/".join(GLOSS[word]), "own": rank(lens, band, word_row("gaberil_ctx", w), target),
                              "bare": rank(lens, band, word_row("gaberil_bare", w), target),
                              "other word, same slot": rank(lens, band, word_row("permuted_ctx", w), target) if word not in FUNCTION_WORDS else None,
                              "other slots": int(torch.tensor(others).float().median())})
            content = [r for r in table if r["other word, same slot"] is not None]
            med = lambda key, rs: torch.tensor([r[key] for r in rs]).float().median().item()  # noqa: E731
            gloss_summary.append({"lens": lens, "band": band, "own": med("own", content), "bare": med("bare", content),
                                  "other word, same slot": med("other word, same slot", content), "other slots": med("other slots", content),
                                  "own < other slots": f"{sum(r['own'] < r['other slots'] for r in content)}/{len(content)}"})
            if band == "mid":
                say(f"\n### {lens} lens, mid band\n")
                say(md(table, ".0f"))
    say("\n### Median rank over the coined content words (function-like words left out)\n")
    say(md(gloss_summary, ".0f"))

    # 7. Does the read follow the word or the slot?
    say("\n## Does a read follow the word or its slot?\n")
    say("Cosine between the z-score reads of two positions, mean over pairs. permuted_ctx has the same slots as gaberil_ctx "
        "with the coined content words moved around.")
    say("Caveat: the same word ends in the same token, so `same word, other slot` is high at early depth for that reason alone.\n")
    content = [w for w, word in enumerate(gab) if strip_punct(word) not in FUNCTION_WORDS]
    perm = [strip_punct(w) for w in conds["permuted_ctx"].words]
    gabw = [strip_punct(w) for w in gab]
    follow = []
    for lens in lens_names:
        for band in BANDS:
            Z = torch.nn.functional.normalize(band_z[lens, band], dim=1)
            cos = lambda a, b: (Z[a] @ Z[b]).item()  # noqa: E731
            mean = lambda xs: sum(xs) / len(xs)  # noqa: E731
            g, p, b = (lambda w: word_row("gaberil_ctx", w)), (lambda w: word_row("permuted_ctx", w)), (lambda w: word_row("gaberil_bare", w))
            follow.append({
                "lens": lens, "band": band,
                "same word, other slot": mean([cos(g(j), p(i)) for i in content for j in content if gabw[j] == perm[i]]),
                "other word, same slot": mean([cos(g(i), p(i)) for i in content]),
                "other word, other slot": mean([cos(g(j), p(i)) for i in content for j in content if j != i and gabw[j] != perm[i]]),
                "same word and slot, context removed": mean([cos(g(i), b(i)) for i in content]),
            })
    say(md(follow))

    # 8. Summary: the mid-band read of each Gaberil word in context, one column per lens.
    say("\n## Summary: gaberil_ctx, mid band, top tokens per lens\n")
    say(md([{"word": strip_punct(word), "gloss guessed before": "/".join(GLOSS.get(strip_punct(word), [])),
             **{lens: tops(lens, "mid", word_row("gaberil_ctx", w)) for lens in lens_names}} for w, word in enumerate(gab)]))
    say(f"\nrun.md: {(out / 'run.md').resolve()}\nreads: {(out / 'reads.jsonl').resolve()}\ntotal {time.perf_counter() - t0:.0f}s")


if __name__ == "__main__":
    main(tyro.cli(Config))
