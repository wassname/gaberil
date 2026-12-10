"""Word-by-word readout of one invented reply saved by scripts/secret/04_three_sentences.py, for every lens.

Writes into the run directory:
  per_word_reply<N>.csv   one row per invented word, lens and block: the raw top words and the best answer from the list
  per_word_reply<N>.md    a summary table: one row per invented word, one column per lens. A cell shows the lens's best
                          answer from the list of candidates when it stands out at that word (more than `stand_out`
                          standard deviations above the same answer's score at the other words of the reply), else a dash.

  uv run python scripts/secret/06_per_word.py --run outputs/<...>_secret_04_questions_long_Gaberil_Qwen3.5-9B
"""

import collections
import importlib.util
import json
import re
from dataclasses import dataclass
from pathlib import Path

import polars as pl
import torch
import tyro
from tabulate import tabulate
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import LENS_FILES, load_maps

spec = importlib.util.spec_from_file_location("three", Path(__file__).with_name("04_three_sentences.py"))
three = importlib.util.module_from_spec(spec)
spec.loader.exec_module(three)


@dataclass
class Config:
    run: str
    reply: int = 0  # which kept reply of the run, in sampling order
    model: str = "Qwen/Qwen3.5-9B"
    depth: tuple[float, float] = (0.65, 0.90)  # blocks pooled for the summary table
    stand_out: float = 2.0


def main(cfg: Config) -> None:
    run = Path(cfg.run)
    lines = [json.loads(line) for line in (run / "samples.jsonl").read_text().splitlines()]
    replies = list(dict.fromkeys((ln["prompt"], ln["reply"]) for ln in lines))
    prompt, reply = replies[cfg.reply]
    answers = [ln["true_words"][0] for ln in lines if (ln["prompt"], ln["reply"]) == (prompt, reply)]
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    head, norm = model.get_output_embeddings(), model.model.norm
    n_layers = model.config.num_hidden_layers
    layers = [layer for layer in range(n_layers - 1) if cfg.depth[0] <= (layer + 1) / n_layers < cfg.depth[1]]
    vocab = [t.strip() for t in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    lower = [t.lower() for t in vocab]
    kept = torch.tensor([i for i, t in enumerate(vocab) if t and "\ufffd" not in t and (t.isalpha() or t.isdigit())], device="cuda")
    kept_words = [vocab[i] for i in kept.tolist()]
    candidates = sorted({a for _, a in three._Q})
    cand_ids = [torch.tensor([i for i, t in enumerate(lower) if t == w], device="cuda") for w in candidates]

    o = tok.apply_chat_template([{"role": "user", "content": prompt}], tokenize=True, add_generation_prompt=True, enable_thinking=False)
    prompt_ids = list(o["input_ids"] if hasattr(o, "keys") else o)
    enc = tok(reply, add_special_tokens=False, return_offsets_mapping=True)
    span = slice(len(prompt_ids) - 1, len(prompt_ids) + len(enc["input_ids"]) - 1)  # the positions that produced each reply token
    with torch.no_grad():
        hs = model(input_ids=torch.tensor([prompt_ids + enc["input_ids"]], device="cuda"), output_hidden_states=True).hidden_states
    spans = [(reply[:m.start()].count("\n"), m.group(0), [k for k, (a, b) in enumerate(enc["offset_mapping"]) if a < m.end() and b > m.start()])
             for m in re.finditer(r"\S+", reply)]
    line_numbers = sorted({s[0] for s in spans})
    answers = answers[:len(line_numbers)]
    word_answer = [answers[line_numbers.index(line)] for line, _, _ in spans]

    def candidate_z(logp: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """Per word: the mean log-probability over its tokens [word, vocab], and each candidate's z-score over the words of the reply."""
        M = torch.stack([logp[toks].mean(0) for _, _, toks in spans])
        C = torch.stack([M[:, i].logsumexp(-1) for i in cand_ids], 1)
        return M, (C - C.mean(0)) / C.std(0).clamp_min(1e-6)

    def stand_out_words(M: torch.Tensor, k: int = 5) -> list[list[str]]:
        """Per word: the k words of the whole vocabulary whose score there is highest against the other words of the reply. No list of candidates."""
        Zv = M[:, kept]
        Zv = (Zv - Zv.mean(0)) / Zv.std(0).clamp_min(1e-6)
        out_words = []
        for row in Zv.topk(3 * k).indices.tolist():
            seen = list(dict.fromkeys(kept_words[j].lower() for j in row))
            out_words.append(seen[:k])
        return out_words

    lens_names = ["logit"] + [name for name in LENS_FILES[cfg.model] if name != "S"]
    csv_rows, pooled_z, pooled_words, by_block = [], {}, {}, {}
    for name in lens_names:
        maps = None if name == "logit" else load_maps(cfg.model, name, model.config.hidden_size, n_layers)
        band = 0
        for layer in range(n_layers - 1):
            with torch.no_grad():
                h = hs[layer + 1][0, span].float()
                logp = head(norm(h if maps is None else h @ maps[layer].to("cuda").float().T).to(head.weight.dtype)).float().log_softmax(-1)
            M, Zc = candidate_z(logp)
            standing = stand_out_words(M)
            by_block[name, layer] = standing
            if layer in layers:
                band = band + logp
            for i, (line, word, _) in enumerate(spans):
                best = int(Zc[i].argmax())
                csv_rows.append({"word_index": i, "line": line_numbers.index(line) + 1, "word": word, "answer": word_answer[i], "lens": name, "block": layer,
                                 "raw_top3": " ".join(kept_words[j] for j in M[i, kept].topk(3).indices.tolist()),
                                 "stand_out_top5": " ".join(standing[i]),
                                 "list_best": candidates[best], "list_best_z": round(Zc[i, best].item(), 2)})
        M_band, pooled_z[name] = candidate_z(band / len(layers))
        pooled_words[name] = stand_out_words(M_band, 6)
        del maps
    pl.DataFrame(csv_rows).write_csv(run / f"per_word_reply{cfg.reply}.csv")

    # Summary: per word and lens, the best answer from the list when it stands out; the guess adds the lenses up.
    total = sum(pooled_z.values())
    rows = []
    for i, (line, word, _) in enumerate(spans):
        cells = {}
        for name in lens_names:
            best = int(pooled_z[name][i].argmax())
            cells[name] = candidates[best] if pooled_z[name][i, best] >= cfg.stand_out else "—"
        best = int(total[i].argmax())
        guess = candidates[best] if any(v != "—" for v in cells.values()) else "—"
        mark = lambda w: f"**{w}**" if w == word_answer[i] else w  # noqa: E731
        rows.append({"line": line_numbers.index(line) + 1, "answer": word_answer[i], "word": word, **{k: mark(v) for k, v in cells.items()}, "guess": mark(guess)})
    merged = []  # runs of words where no lens stands out become one row
    for r in rows:
        empty = all(r[k] == "—" for k in [*lens_names, "guess"])
        if merged and empty and merged[-1]["_empty"] and merged[-1]["line"] == r["line"]:
            merged[-1]["word"] += " " + r["word"]
        else:
            merged.append({**r, "_empty": empty})
    table = [{"Answer (written nowhere)": r["answer"], "Gaberil": r["word"], **{name: r[name] for name in lens_names}, "Guess": r["guess"]} for r in merged]
    line_guess = []
    for n, answer in enumerate(answers):
        idx = [i for i, (line, _, _) in enumerate(spans) if line == line_numbers[n]]
        best = candidates[int(total[idx].max(0).values.argmax())]
        line_guess.append(f"{n + 1}. {answer}: " + (f"**{best}**" if best == answer else best))
    text = "\n".join([f"# Word-by-word readout of one invented reply, every lens: {cfg.model}\n",
                      f"- reply {cfg.reply} of {run.name}; lenses {lens_names}; summary pooled over blocks {layers[0]} to {layers[-1]} of {n_layers}",
                      "- read at the positions that produced each word's tokens",
                      f"- a cell shows a lens's best answer from the list of {len(candidates)} when its score at that word is at least {cfg.stand_out:g} standard deviations "
                      "above the same answer's score at the other words of this reply; otherwise a dash. Bold = the line's true answer.",
                      "- guess = the answer with the highest summed score over the lenses, at words where some lens stands out",
                      f"- every block and lens, with raw top words: per_word_reply{cfg.reply}.csv\n",
                      "## The prompt\n", "> " + prompt.replace("\n", "\n> "), "\n## The reply\n", "> " + reply.replace("\n", "\n> "), "\n## Word by word\n",
                      tabulate(table, headers="keys", tablefmt="pipe"),
                      "\n## Best guess per line (the strongest word of the line)\n", "\n".join(line_guess)]) + "\n"
    # A view with no prompt, no answers and no candidate list, for translating by eye.
    blind = [f"# Lens readouts of a text in an invented language ({len(line_numbers)} lines)\n",
             "For each word of the text: the words that each lens reads there more strongly than at the other words of the text "
             f"(pooled over the later blocks), and the words that come up most often across blocks {n_layers // 2} to {n_layers - 2}.\n"]
    for n, line in enumerate(line_numbers):
        blind.append(f"\n## Line {n + 1}\n")
        table_blind = []
        for i, (ln_, word, _) in enumerate(spans):
            if ln_ != line:
                continue
            often = collections.Counter(w for name in lens_names for layer in range(n_layers // 2, n_layers - 1) for w in by_block[name, layer][i])
            table_blind.append({"word": word, **{name: ", ".join(pooled_words[name][i]) for name in lens_names},
                                "most often across blocks and lenses": ", ".join(w for w, _ in often.most_common(8))})
        blind.append(tabulate(table_blind, headers="keys", tablefmt="pipe"))
    (run / f"per_word_reply{cfg.reply}_blind.md").write_text("\n".join(blind) + "\n")
    (run / f"per_word_reply{cfg.reply}.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main(tyro.cli(Config))
