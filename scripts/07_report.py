"""Tables from one saved extraction (scripts/00_extract.py). Needs no model and no GPU.

  uv run python scripts/07_report.py --run outputs/<time>_00_extract_<model>

Writes <run>/report.md:
  1. by block: how often a lens names a meaning that the prompt states (glossary check), and a real English word (lens check)
  2. by block: how many invented words' reads name a word of the English reasoning, for the real sentence, four other word
     orders and the sentence alone (uses no guessed meaning)
  3. the same pooled over the blocks where the glossary check works best, with the words that were named
  4. the pooled read at every token of the Gaberil sentence
"""

import collections
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import polars as pl
import pyarrow.parquet as pq
import tyro
from tabulate import tabulate

from gaberil.prompts import FUNCTION_WORDS, GLOSSARY, topic_words

PERMUTED = ["permuted_ctx", "permuted_ctx_2", "permuted_ctx_3", "permuted_ctx_4"]
NONSENSE = ["nonsense_ctx_1", "nonsense_ctx_2", "nonsense_ctx_3"]


@dataclass
class Config:
    run: str
    show: int = 6  # tokens shown per read


def md(rows: list[dict], floatfmt: str = ".2f") -> str:
    return tabulate(rows, headers="keys", tablefmt="pipe", floatfmt=floatfmt)


def main(cfg: Config) -> None:
    run = Path(cfg.run)
    meta = json.loads((run / "meta.json").read_text())
    pos = pl.read_parquet(run / "positions.parquet")
    vocab = pq.read_table(run / "vocab.parquet").column("token").to_pylist()
    forms = np.array([s.strip().lower() for s in vocab])
    reads = pq.read_table(run / "reads.parquet")
    top, n = meta["top"], len(pos)
    lens_col = np.array(reads.column("lens").to_pylist())
    z_all = np.asarray(reads.column("ztop_ids").combine_chunks().flatten()).reshape(-1, top)
    ztop = {lens: z_all[lens_col == lens].reshape(len(layers), n, top) for lens, layers in meta["lenses"].items()}  # [block index, row, top]

    def ids_of(words: list[str]) -> np.ndarray:
        wanted = {f for w in words for f in (w.lower(), w.lower() + "s", w.lower().removesuffix("s"))}
        return np.flatnonzero(np.isin(forms, list(wanted)))

    topic, control = topic_words()
    is_topic, is_control = np.zeros(len(vocab), bool), np.zeros(len(vocab), bool)
    is_topic[ids_of(topic)], is_control[ids_of(control)] = True, True

    # Slots of the sentence that hold an invented content word in the source; the same slots are scored in every word order.
    content_slots = {i for i, w in enumerate(meta["prompts"]["gaberil_ctx"]["words"]) if w not in FUNCTION_WORDS}
    nonsense = [p for p in NONSENSE if p in meta["prompts"]]

    def word_rows(prompt: str, content_only: bool = True) -> list[tuple[int, str]]:
        """(row, "slot:word") at the last token of each word of the prompt's sentence."""
        d = pos.filter((pl.col("prompt") == prompt) & (pl.col("word_i") >= 0)).sort("word_i")
        return [(r, f"{i}:{w}") for r, i, w in zip(d["row"].to_list(), d["word_i"].to_list(), d["word"].to_list()) if not content_only or i in content_slots]

    def pooled(lens: str, block_idx: list[int], row: int) -> list[int]:
        """Token ids of one position, ordered by the sum over blocks of (top - rank) in the z-score lists."""
        score = collections.Counter()
        for b in block_idx:
            for rank, t in enumerate(ztop[lens][b, row]):
                score[int(t)] += top - rank
        return [t for t, _ in score.most_common(top)]

    lines = [f"# Report from the saved extraction: {meta['model']}\n", f"why: {meta['why']}\n",
             f"- {meta['n_layers']} blocks, width {meta['d_model']}; {n} tokens in {len(meta['prompts'])} prompts; lenses {list(meta['lenses'])}",
             f"- a read names a word when the word (or its plural or singular, any case) is among the top {top} word-like tokens by z-score",
             "- prompts: `gaberil_ctx` = Anthropic's text then the Gaberil sentence, nothing else; `permuted_ctx*` = the same with the invented "
             "words in four other orders; `nonsense_ctx_*` = the same with every word replaced by a freshly made-up one; `gaberil_bare` = the sentence alone; `glossary_full` = a glossary of guessed meanings is put first "
             "(tests the lens only); `english_ctx` = Anthropic's text then an English sentence\n"]

    # 1 and 2. By block.
    bare = lambda w: w.split(":", 1)[1]  # noqa: E731
    gloss_rows = [(r, bare(w)) for r, w in word_rows("glossary_full") if len(ids_of([GLOSSARY[bare(w)]]))]
    eng_rows = [(r, bare(w)) for r, w in word_rows("english_ctx", content_only=False) if len(ids_of([bare(w)]))]
    band = {}
    for lens, layers in meta["lenses"].items():
        Z = ztop[lens]
        curve = []
        for b, layer in enumerate(layers):
            hit = lambda prompt, mask: sum(bool(mask[Z[b, r]].any()) for r, _ in word_rows(prompt))  # noqa: E731
            curve.append({"block": layer,
                          "glossary check": np.mean([np.isin(Z[b, r], ids_of([GLOSSARY[w]])).any() for r, w in gloss_rows]),
                          "English check": np.mean([np.isin(Z[b, r], ids_of([w])).any() for r, w in eng_rows]),
                          "topic: gaberil_ctx": hit("gaberil_ctx", is_topic), "topic: permuted (mean of 4)": np.mean([hit(p, is_topic) for p in PERMUTED]),
                          **({"topic: nonsense (mean)": np.mean([hit(p, is_topic) for p in nonsense])} if nonsense else {}),
                          "topic: gaberil_bare": hit("gaberil_bare", is_topic), "bread: gaberil_ctx": hit("gaberil_ctx", is_control)})
        best = max(c["glossary check"] for c in curve)
        band[lens] = [b for b, c in enumerate(curve) if best > 0 and c["glossary check"] >= 0.5 * best]
        lines += [f"\n## {lens} lens, by block\n",
                  f"`glossary check` = share of {len(gloss_rows)} invented content words whose stated meaning is named at the word (prompt `glossary_full`); "
                  f"`English check` = share of {len(eng_rows)} English words named at their own position; `topic` = number of the {len(word_rows('gaberil_ctx'))} "
                  "invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.\n",
                  md(curve)]

    # 3. Pooled over the blocks where the glossary check works.
    lines.append("\n## Pooled over the blocks where the glossary check works best\n")
    lines.append("For each lens, the blocks whose glossary check is at least half of its best value. Reads are pooled over those blocks.\n")
    summary, named = [], []
    for lens, layers in meta["lenses"].items():
        if not band[lens]:
            continue
        counts = {}
        for prompt in ["gaberil_ctx", *PERMUTED, *nonsense, "gaberil_bare", "glossary_full"]:
            hits = []
            for r, w in word_rows(prompt):
                ids = pooled(lens, band[lens], r)
                hits += [f"{w}→{vocab[t].strip()} ({k + 1})" for k, t in enumerate(ids) if is_topic[t]][:1]
            counts[prompt] = len(hits)
            named.append(f"- {lens}, {prompt}: " + ("; ".join(hits) if hits else "none"))
        bread = sum(any(is_control[t] for t in pooled(lens, band[lens], r)) for r, _ in word_rows("gaberil_ctx"))
        summary.append({"lens": lens, "blocks": f"{layers[band[lens][0]]} to {layers[band[lens][-1]]} ({len(band[lens])})", "gaberil_ctx": counts["gaberil_ctx"],
                        "permuted, each of 4": ", ".join(str(counts[p]) for p in PERMUTED),
                        "nonsense words, each": ", ".join(str(counts[p]) for p in nonsense), "gaberil_bare": counts["gaberil_bare"],
                        "bread words, gaberil_ctx": bread, "glossary_full": counts["glossary_full"]})
    lines += [f"Number of the {len(word_rows('gaberil_ctx'))} invented content words whose pooled read names a word of the English reasoning.\n", md(summary),
              "\n### Which words were named: slot:word → token (rank)\n", *named]

    # 3b. The pooled read at every word of every sentence, for figures: lens -> prompt -> one entry per word.
    sentence_prompts = ["gaberil_ctx", *PERMUTED, *nonsense, "gaberil_bare"]
    saved = {}
    for lens in meta["lenses"]:
        if not band[lens]:
            continue
        saved[lens] = {"blocks": [meta["lenses"][lens][b] for b in band[lens]], "prompts": {}}
        for prompt in sentence_prompts:
            entries = []
            for r, w in word_rows(prompt, content_only=False):
                ids = pooled(lens, band[lens], r)
                named = next(((vocab[t].strip(), k + 1) for k, t in enumerate(ids) if is_topic[t]), None)
                entries.append({"slot": int(w.split(":")[0]), "word": bare(w), "top": [vocab[t].strip() for t in ids], "named": named})
            saved[lens]["prompts"][prompt] = entries
    (run / "pooled.json").write_text(json.dumps(saved, ensure_ascii=False))

    # 4. Every token of the Gaberil sentence.
    lines.append("\n## The Gaberil sentence token by token (`gaberil_ctx`, pooled over the same blocks)\n")
    d = pos.filter((pl.col("prompt") == "gaberil_ctx") & pl.col("in_sentence")).sort("pos")
    lines.append(md([{"#": p, "token": "`" + t.replace("\n", "\\n").replace("|", "\\|") + "`",
                      **{f"{lens} lens": ", ".join(vocab[i].strip() for i in pooled(lens, band[lens], r)[:cfg.show]) for lens in meta["lenses"] if band[lens]}}
                     for r, p, t in zip(d["row"].to_list(), d["pos"].to_list(), d["token"].to_list())]))
    # 5. The same for every token of the prompt and every lens, top 5, as a CSV (one row per token and lens).
    d = pos.filter(pl.col("prompt") == "gaberil_ctx").sort("pos")
    rows_csv = []
    for r, p_, t_, inside in zip(d["row"].to_list(), d["pos"].to_list(), d["token"].to_list(), d["in_sentence"].to_list()):
        for lens in meta["lenses"]:
            if band[lens]:
                top5 = [vocab[i].strip() for i in pooled(lens, band[lens], r)[:5]]
                rows_csv.append({"pos": p_, "token": t_, "in_gaberil_sentence": inside, "lens": lens,
                                 "blocks": f"{meta['lenses'][lens][band[lens][0]]}-{meta['lenses'][lens][band[lens][-1]]}", **{f"top{k + 1}": w for k, w in enumerate(top5)}})
    pl.DataFrame(rows_csv).write_csv(run / "per_token.csv")
    lines.append(f"\nreport: {(run / 'report.md').resolve()}")
    (run / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
