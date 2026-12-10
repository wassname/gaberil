"""Read each word of the Gaberil sentence through residual-stream lenses (logit, J, J++, R, S), under a ladder of contexts.

Two sites per word: `at` = the word's last token (the model has read the word), `before` = the token before the word
(the model is about to write it). Writes <out>/run.md (tables; the last one is the summary) and <out>/reads.jsonl.

  uv run python scripts/02_lens_readout.py --model Qwen/Qwen3.5-4B --why "..."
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

from gaberil.lenses import LENS_FILES, footprint_map, load_maps, read_backward, read_forward
from gaberil.prompts import FUNCTION_WORDS, conditions, strip_punct, topic_words

SMOKE_MODEL = "wassname/qwen3.5-8lyr-tiny-random"
BANDS = {"early": (0.10, 0.35), "mid": (0.35, 0.65), "late": (0.65, 0.90)}  # share of depth, (block + 1) / n_blocks
SITES = ("at", "before")
READ_TABLES = ("gaberil_ctx", "glossary_full", "english_ctx")  # prompts whose reads are printed word by word
CHUNK = 128  # positions scored on the GPU at once
HIT = 20  # a read "names" a listed word when the word is in its top HIT tokens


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


def median(xs: list[int]) -> float:
    return torch.tensor(xs).float().median().item()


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
    # use_kernels=False: with a device_map, transformers would swap in hub CUDA kernels; every run uses the reference PyTorch code.
    if torch.cuda.device_count() > 1:  # a model too large for one GPU: spread it; residuals and reads stay on the LM head's GPU
        model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.bfloat16, device_map="auto", use_kernels=False).eval()
    else:
        model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.float32 if cfg.smoke else torch.bfloat16, use_kernels=False).to(device).eval()
    head = model.get_output_embeddings()
    device, input_device = head.weight.device, model.get_input_embeddings().weight.device
    n_layers, d_model = model.config.num_hidden_layers, model.config.hidden_size
    lens_names = ["logit"] + (["J", "S"] if cfg.smoke else list(LENS_FILES[model_name]))
    conds = {c.name: c for c in conditions()}
    say(f"# Lens readout of the Gaberil sentence: {model_name}\n")
    say(f"why: {cfg.why}\n")
    say(f"- model {model_name}, {n_layers} blocks, width {d_model}, raw text (no chat template); lenses {lens_names}")
    say("- a read is the top tokens by z-score: each token's score minus its mean over all positions of this run, "
        "divided by its spread. Only tokens that are whole letters or digits are shown.")
    say(f"- bands pool the z-scores over layers by depth: {BANDS}")
    say("- sites: `at` = the last token of a word; `before` = the token before the word's first token\n")

    # 1. Residuals at every block output, for the positions we keep.
    rows, hidden, final_logits = [], [], []
    for cond in conds.values():
        enc = tok(cond.text, return_offsets_mapping=True, add_special_tokens=False)
        ids, offsets = enc["input_ids"], enc["offset_mapping"]
        at, before = {}, {}  # token index -> word index
        start = len(cond.context)
        for w, word in enumerate(cond.words):
            end = start + len(strip_punct(word))
            (last,) = [t for t, (a, b) in enumerate(offsets) if a < end <= b]
            (first,) = [t for t, (a, b) in enumerate(offsets) if a <= start < b]
            at[last] = w
            if first > 0:
                before[first - 1] = w
            start += len(word) + 1
        lo = min([*at, *before])
        say(f"- {cond.name}: {len(ids)} tokens; sentence: " + "|".join(tok.decode([i]) for i in ids[lo:]).replace("\n", "\\n"))
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids], device=input_device), output_hidden_states=True)
        # Qwen3.5 in transformers: hidden_states[l + 1] is block l's output for l < n_layers - 1; the last entry is after the final norm.
        assert len(o.hidden_states) == n_layers + 1
        assert torch.equal(head(o.hidden_states[-1]).to(o.logits.device), o.logits), "hidden_states[-1] is not the final norm's output"
        resid = torch.stack([h[0].to(device) for h in o.hidden_states[1:-1]]).float()  # [block, pos, d], blocks 0 .. n_layers - 2
        for t in range(len(ids)):
            english = cond.name == "english_ctx" or (cond.name == "gaberil_ctx" and t < lo)  # English text, for the lens checks
            if t >= lo or english:
                rows.append({"cond": cond.name, "pos": t, "token_id": ids[t], "token": tok.decode([ids[t]]), "at": at.get(t),
                             "before": before.get(t), "english": english})
                hidden.append(resid[:, t])
                final_logits.append(o.logits[0, t].float().cpu())
        del o, resid
    H = torch.stack(hidden, 1)  # [block, n, d]
    n = len(rows)
    english = torch.tensor([r["english"] for r in rows])
    final_logp = torch.stack(final_logits)[english].log_softmax(-1)  # stays on CPU; moved to the GPU a chunk at a time
    token_ids = torch.tensor([r["token_id"] for r in rows], device=device)
    kept_ids, kept_str = kept_vocab(tok, head.weight.shape[0])
    kept_ids = kept_ids.to(device)
    lower = [s.lower() for s in kept_str]
    say(f"\n{n} positions kept ({int(english.sum())} of them English text for the lens checks); display vocabulary {len(kept_str)} tokens; "
        f"{time.perf_counter() - t0:.0f}s\n")
    row_of = {(r["cond"], site, r[site]): i for i, r in enumerate(rows) for site in SITES if r[site] is not None}

    def targets(words: list[str]) -> torch.Tensor:
        wanted = {w.lower() for w in words}
        return torch.tensor([i for i, s in enumerate(lower) if s in wanted], dtype=torch.long)

    def scored_words(cond, site: str) -> list[tuple[int, str, torch.Tensor, int]]:
        """(word index, word, display-token ids of its meaning, row) for each word of `cond` that is scored at `site`."""
        out_words = []
        for w, word in enumerate(cond.words):
            word = strip_punct(word)
            target = targets(cond.gloss.get(word, []))
            row = row_of.get((cond.name, site, w))
            if len(target) and row is not None and (cond.held_out is None or word in cond.held_out):
                out_words.append((w, word, target, row))
        return out_words

    own_sites = {(name, site): [(word, target, row) for _, word, target, row in scored_words(cond, site)
                                if word not in FUNCTION_WORDS or name == "english_ctx"] for name, cond in conds.items() for site in SITES}
    layer_rank = {}  # [lens, layer, cond name, site] -> ranks of each scored word's meaning at its own site

    # 2. Read every position through every lens at every block.
    E = model.get_input_embeddings().weight
    reads = (out / "reads.jsonl").open("w")
    checks, band_z = [], {}  # band_z[lens, band] = [n, kept] mean z, on CPU
    eng_idx = english.nonzero()[:, 0].to(device)
    for lens in lens_names:
        maps = None if lens == "logit" else load_maps(model_name, lens, d_model, n_layers, cfg.smoke)
        counts = {b: 0 for b in BANDS}
        for layer in range(n_layers - 1):
            with torch.no_grad():
                M = None if maps is None else maps[layer].to(device)
                if lens == "S":
                    M = footprint_map(M)
                read = (lambda h: read_backward(h, M, E)) if lens == "S" else (lambda h: read_forward(model, h, M))
                s = torch.cat([read(H[layer, i:i + CHUNK])[:, kept_ids].cpu() for i in range(0, n, CHUNK)])
                a = b = 0.0  # lens checks on the English positions, summed over chunks
                for i in range(0, len(eng_idx), CHUNK):
                    idx = eng_idx[i:i + CHUNK]
                    full = read(H[layer, idx])
                    if lens == "S":
                        hit = full.topk(10).indices == token_ids[idx, None]
                        a, b = a + hit[:, 0].sum().item(), b + hit.any(1).sum().item()
                    else:
                        logp, ref = full.log_softmax(-1), final_logp[i:i + CHUNK].to(device)
                        a, b = a + (logp.argmax(-1) == ref.argmax(-1)).sum().item(), b + (ref.exp() * (ref - logp)).sum().item()
                    del full
                checks.append({"lens": lens, "layer": layer, "top1": a / len(eng_idx), "top10" if lens == "S" else "kl": b / len(eng_idx)})
                z = (s - s.mean(0)) / s.std(0).clamp_min(1e-6)
                for key, words in own_sites.items():
                    layer_rank[lens, layer, *key] = [int((z[row] > z[row, target].max()).sum()) + 1 for _, target, row in words]
                raw_top, z_top = s.topk(cfg.top_k).indices, z.topk(cfg.top_k).indices
                band = band_of(layer, n_layers)
                if band:
                    band_z[lens, band] = band_z.get((lens, band), 0) + z
                    counts[band] += 1
            for i, r in enumerate(rows):
                if r["at"] is not None or r["before"] is not None:
                    reads.write(json.dumps({**r, "lens": lens, "layer": layer, "raw": [kept_str[j] for j in raw_top[i]],
                                            "z": [kept_str[j] for j in z_top[i]]}, ensure_ascii=False) + "\n")
        for b in BANDS:
            assert counts[b] > 0, (b, n_layers)
            band_z[lens, b] = band_z[lens, b] / counts[b]
        del maps
        logger.info(f"{lens} read in {time.perf_counter() - t0:.0f}s" +
                    (f"; peak GPU {torch.cuda.max_memory_allocated(device) / 2**30:.1f} GiB on {device}" if device.type == "cuda" else ""))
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

    def tops(lens: str, band: str, row: int | None) -> str:
        return "" if row is None else ", ".join(kept_str[j] for j in band_z[lens, band][row].topk(cfg.top_k).indices.tolist())

    def rank(lens: str, band: str, row: int, target: torch.Tensor) -> int:
        zr = band_z[lens, band][row]
        return int((zr > zr[target].max()).sum()) + 1

    def scored(cond, lens: str, band: str, site: str) -> list[dict]:
        """Per scored word occurrence: rank of its gloss at its own site, and the median rank of that gloss at the other words' sites."""
        out_rows = []
        for w, word, target, row in scored_words(cond, site):
            others = [rank(lens, band, row_of[cond.name, site, v], target) for v, other in enumerate(cond.words)
                      if strip_punct(other) != word and (cond.name, site, v) in row_of]
            out_rows.append({"w": w, "word": word, "gloss": "/".join(cond.gloss[word]), "own": rank(lens, band, row, target),
                             "others": int(median(others)), "content": word not in FUNCTION_WORDS})
        return out_rows

    # 4. The reads, word by word.
    say("\n## Reads at each word\n")
    for name in READ_TABLES:
        cond = conds[name]
        for lens in lens_names:
            say(f"\n### {name}, {lens} lens\n")
            say(md([{"word": strip_punct(word), "meaning": "/".join(cond.gloss.get(strip_punct(word), [])),
                     **{f"at, {b}": tops(lens, b, row_of.get((name, "at", w))) for b in BANDS},
                     "before, mid": tops(lens, "mid", row_of.get((name, "before", w))),
                     "before, late": tops(lens, "late", row_of.get((name, "before", w)))} for w, word in enumerate(cond.words)]))

    # 5. Rank of the meaning at each word, per prompt.
    say("\n## Rank of each word's meaning in the read at that word\n")
    say(f"Rank among the {len(kept_str)} display tokens, 1 is best, chance about {len(kept_str) // 2}. `own` = at the word's own site; "
        "`others` = median rank of the same meaning at the other words' sites in the same prompt.")
    say("Prompts, from most help to least: `glossary_full` gives every word's meaning before the text (positive control); "
        "`glossary_shuffled` gives each coined content word another word's meaning (the read should follow the glossary, not the spelling); "
        "`glossary_half` gives half the coined content words and scores the other half; `gaberil_told` says only that Gaberil is "
        "English with every word replaced; `gaberil_ctx` is the source text alone; `gaberil_bare` is the sentence alone; "
        "`permuted_ctx` moves the coined content words to other slots; `english_ctx` is an English sentence scored on its own words (lens check).")
    say("For `gaberil_*` and `permuted_ctx` the meaning is Claude's guess from before any run; for `glossary_*` it is what the prompt states.")
    say("SHOULD: `glossary_full` has `own` far below `others` at site `at`, ELSE these lenses cannot show a coined word's meaning "
        "even when the model has it, and the other rows say nothing.\n")
    groups = {"glossary_full": ["glossary_full"], "glossary_shuffled": ["glossary_shuffled"], "glossary_half (held-out words)": ["glossary_half_a", "glossary_half_b"],
              "gaberil_told": ["gaberil_told"], "gaberil_ctx": ["gaberil_ctx"], "gaberil_bare": ["gaberil_bare"],
              "permuted_ctx": ["permuted_ctx"], "english_ctx": ["english_ctx"]}
    summary = []
    for lens in lens_names:
        for band in BANDS:
            for group, names in groups.items():
                entry = {"lens": lens, "band": band, "prompt": group}
                for site in SITES:
                    rs = [r for name in names for r in scored(conds[name], lens, band, site) if r["content"] or group == "english_ctx"]
                    entry |= {f"{site}: own": median([r["own"] for r in rs]), f"{site}: others": median([r["others"] for r in rs]),
                              f"{site}: own<others": f"{sum(r['own'] < r['others'] for r in rs)}/{len(rs)}"}
                summary.append(entry)
    for lens in lens_names:
        say(f"\n### {lens} lens, mid band, each word of the sentence\n")
        per_word = {group: {(r["w"], site): r for name in names for site in SITES for r in scored(conds[name], lens, "mid", site)}
                    for group, names in groups.items() if group.startswith(("glossary", "gaberil_ctx", "gaberil_told"))}
        gab = conds["gaberil_ctx"].words
        say(md([{"word": strip_punct(word), **{f"{g.split(' ')[0]} {site}": f"{d[w, site]['own']} ({d[w, site]['gloss']})" if (w, site) in d else ""
                                               for g, d in per_word.items() for site in SITES}} for w, word in enumerate(gab)]))
    say("\n### Median over the coined content words, every band\n")
    say(md(summary, ".0f"))

    # 5b. The same rank, layer by layer.
    say("\n## Rank of each word's meaning, by layer\n")
    say("Median over the coined content words of the rank of the word's meaning in the read at its own site, one block at a time "
        "(z-scores of that block alone). Use `glossary_full` to see where a known meaning is readable; "
        "`english_ctx` is the same for real English words.\n")
    curve_groups = {k: v for k, v in groups.items() if k not in ("glossary_shuffled", "gaberil_bare", "permuted_ctx")}
    for lens in lens_names:
        say(f"\n### {lens} lens\n")
        say(md([{"block": layer, **{f"{g.split(' ')[0]} {site}": median([r for name in names for r in layer_rank[lens, layer, name, site]])
                                    for g, names in curve_groups.items() for site in SITES}} for layer in range(n_layers - 1)], ".0f"))

    # 5c. A score that uses no guessed meaning: does a read name a word of the English reasoning?
    say("\n## Reads that name a word of the English reasoning (no guessed meanings)\n")
    topic, control = topic_words()
    say(f"`topic` = the {len(topic)} content words of the source prompt and reasoning; `control` = {len(control)} content words of an unrelated "
        "passage about bread. A word matches a display token that is the word, its plural or its singular, in any case. For each coined "
        f"content word (site `at`) we take the best-ranked listed word in its read. A hit is a best rank of {HIT} or better.")
    say("SHOULD: if the reader takes the sentence as a statement about the reasoning, `gaberil_ctx` has more topic hits than `permuted_ctx` "
        "(same context, the words moved) and than `gaberil_bare` (no context), and more topic hits than control hits. "
        "ELSE topic words are just primed everywhere after the reasoning.\n")

    def word_ids(words: list[str]) -> tuple[torch.Tensor, list[str]]:
        forms = {f: w for w in words for f in (w, w + "s", w.removesuffix("s"))}
        ids = [i for i, s in enumerate(lower) if s in forms]
        return torch.tensor(ids), [kept_str[i] for i in ids]

    def best(lens: str, band: str, row: int, ids: torch.Tensor, names: list[str]) -> tuple[int, str]:
        zr = band_z[lens, band][row]
        value, j = zr[ids].max(0)
        return int((zr > value).sum()) + 1, names[j]

    lists = {"topic": word_ids(topic), "control": word_ids(control)}
    topic_prompts = ["gaberil_ctx", "gaberil_told", "gaberil_bare", "permuted_ctx", "glossary_full"]
    topic_rows, hits = [], {}
    for lens in lens_names:
        for band in ("mid", "late"):
            for name in topic_prompts:
                sites = [(w, strip_punct(word), row_of[name, "at", w]) for w, word in enumerate(conds[name].words) if strip_punct(word) not in FUNCTION_WORDS]
                scores = {k: [best(lens, band, row, *v) for _, _, row in sites] for k, v in lists.items()}
                hits[lens, band, name] = [f"{word}→{tok_str} ({r})" for (_, word, _), (r, tok_str) in zip(sites, scores["topic"]) if r <= HIT]
                topic_rows.append({"lens": lens, "band": band, "prompt": name, "words": len(sites),
                                   "topic: hits": sum(r <= HIT for r, _ in scores["topic"]), "control: hits": sum(r <= HIT for r, _ in scores["control"]),
                                   "topic: median best rank": median([r for r, _ in scores["topic"]]),
                                   "control: median best rank": median([r for r, _ in scores["control"]])})
    say(md(topic_rows, ".0f"))
    say("\n### The topic hits: word → token read (rank)\n")
    for (lens, band, name), found in hits.items():
        if lens != "logit" and name != "glossary_full":
            say(f"- {lens}, {band}, {name}: " + ("; ".join(found) if found else "none"))

    # 6. Does the read follow the word or its slot?
    say("\n## Does a read follow the word or its slot?\n")
    say("Cosine between the z-score reads of two positions (site `at`), mean over pairs. permuted_ctx has the same slots as gaberil_ctx "
        "with the coined content words moved around.")
    say("Caveat: the same word ends in the same token, so `same word, other slot` is high at early depth for that reason alone.\n")
    gabw = [strip_punct(w) for w in conds["gaberil_ctx"].words]
    perm = [strip_punct(w) for w in conds["permuted_ctx"].words]
    content = [w for w, word in enumerate(gabw) if word not in FUNCTION_WORDS]
    follow = []
    for lens in lens_names:
        for band in BANDS:
            Z = torch.nn.functional.normalize(band_z[lens, band], dim=1)
            cos = lambda a, b: (Z[a] @ Z[b]).item()  # noqa: E731
            mean = lambda xs: sum(xs) / len(xs)  # noqa: E731
            g, p, b = (lambda w: row_of["gaberil_ctx", "at", w]), (lambda w: row_of["permuted_ctx", "at", w]), (lambda w: row_of["gaberil_bare", "at", w])
            follow.append({
                "lens": lens, "band": band,
                "same word, other slot": mean([cos(g(j), p(i)) for i in content for j in content if gabw[j] == perm[i]]),
                "other word, same slot": mean([cos(g(i), p(i)) for i in content]),
                "other word, other slot": mean([cos(g(j), p(i)) for i in content for j in content if j != i and gabw[j] != perm[i]]),
                "same word and slot, context removed": mean([cos(g(i), b(i)) for i in content]),
            })
    say(md(follow))

    # 7. Summary.
    say("\n## Summary: median rank of a coined content word's meaning, mid band\n")
    say(md([{k: v for k, v in r.items() if k != "band"} for r in summary if r["band"] == "mid"], ".0f"))
    say(f"\nrun.md: {(out / 'run.md').resolve()}\nreads: {(out / 'reads.jsonl').resolve()}\ntotal {time.perf_counter() - t0:.0f}s")


if __name__ == "__main__":
    main(tyro.cli(Config))
