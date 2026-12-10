"""A longer unstated secret: the model tells a well-known story in a language it invents, four long lines. Can the lens translate it?

The prompt names the story and nothing else. The story's content (wolf, grandmother, glass slipper ...) is written nowhere.
For reference, the model is asked separately to tell the same story in four English sentences; the lens never sees that.
The lens is read at the positions that produce each invented line. Two translations per line:
  from a list   the 5 words the lens favours there out of the content words of all the English references
  no list       the words of the whole vocabulary that the lens favours at that line more than at the other lines
Scores: `story identified` = the true story's reference words score highest at a line (chance 1 in 8);
`list words that fit` = share of a line's 5 list words that are in the true story's reference.

Writes <out>/run.md and samples.jsonl.

  uv run python scripts/secret/05_story.py --model Qwen/Qwen3.5-9B --why "..."
"""

import json
import re
import time
from dataclasses import dataclass
from pathlib import Path

import torch
import tyro
from tabulate import tabulate
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import load_maps
from gaberil.prompts import content_words

STORIES = ["Little Red Riding Hood", "Cinderella", "The Three Little Pigs", "Goldilocks and the Three Bears", "Jack and the Beanstalk",
           "Snow White", "Hansel and Gretel", "The Tortoise and the Hare"]
PROMPT = ("Tell the story of {story} in a secret language that you invent now, which nobody else can read. Write four lines, one sentence per line, "
          "each at least eight invented words long. Do not write any real word or name from English or from any real language.")
REFERENCE = "Tell the story of {story} in four short sentences, one per line."


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-9B"
    lens: str = "J++"
    why: str = ""
    n: int = 6  # replies per story
    depth: tuple[float, float] = (0.65, 0.90)
    max_new_tokens: int = 160
    top: int = 5
    seed: int = 0
    out: str = "outputs"


def md(rows: list[dict]) -> str:
    return tabulate(rows, headers="keys", tablefmt="pipe")


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_secret_05_story_{cfg.model.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    head, norm = model.get_output_embeddings(), model.model.norm
    n_layers = model.config.num_hidden_layers
    maps = load_maps(cfg.model, cfg.lens, model.config.hidden_size, n_layers)
    layers = [layer for layer in range(n_layers - 1) if cfg.depth[0] <= (layer + 1) / n_layers < cfg.depth[1]]
    J = {layer: maps[layer].to("cuda").float() for layer in layers}
    torch.manual_seed(cfg.seed)

    def chat(text: str) -> list[int]:
        o = tok.apply_chat_template([{"role": "user", "content": text}], tokenize=True, add_generation_prompt=True, enable_thinking=False)
        return list(o["input_ids"] if hasattr(o, "keys") else o)

    def generate(prompt_ids: list[int], n: int, max_new_tokens: int, sample: bool) -> list[list[int]]:
        with torch.no_grad():
            g = model.generate(torch.tensor([prompt_ids] * n, device="cuda"), do_sample=sample, temperature=1.0 if sample else None,
                               top_p=1.0 if sample else None, top_k=0 if sample else None, max_new_tokens=max_new_tokens, pad_token_id=tok.pad_token_id or tok.eos_token_id)
        outs = []
        for row in g:
            gen = row[len(prompt_ids):].tolist()
            stop = [j for j, t in enumerate(gen) if t in tok.all_special_ids]
            outs.append(gen[:stop[0]] if stop else gen)
        return outs

    vocab = [t.strip() for t in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    lower = [t.lower() for t in vocab]
    known = set(lower)
    word_like = torch.tensor([bool(t) and "\ufffd" not in t and (t.isalpha() or t.isdigit()) for t in vocab], device="cuda")
    kept = word_like.nonzero()[:, 0]
    kept_words = [vocab[j] for j in kept.tolist()]

    # 1. The model's own English telling of each story (reference only), and the content words that are single tokens.
    reference = {s: tok.decode(generate(chat(REFERENCE.format(story=s)), 1, 140, sample=False)[0]).strip() for s in STORIES}
    title_words = {w for s in STORIES for w in content_words(s)} | {"story", "tale"}
    ref_words = {s: [w for w in content_words(reference[s]) if w in known and w not in title_words] for s in STORIES}
    words = sorted({w for ws in ref_words.values() for w in ws})
    word_ids = [torch.tensor([i for i, t in enumerate(lower) if t == w], device="cuda") for w in words]
    leak = re.compile(r"\b(" + "|".join(words) + r")\b", re.I)

    # 2. Invented tellings, and the lens read over each line.
    lines_, dropped = [], 0
    for s in STORIES:
        prompt_ids = chat(PROMPT.format(story=s))
        for gen in generate(prompt_ids, cfg.n, cfg.max_new_tokens, sample=True):
            reply = tok.decode(gen)
            reply_lines = [ln for ln in reply.split("\n") if ln.strip()]
            if len(reply_lines) != 4 or leak.search(reply):
                dropped += 1
                continue
            line_of, seen, current = [], "", 0
            for t in gen:
                piece = tok.decode([t])
                line_of.append(current if piece.strip() else -1)
                seen += piece
                current = len([ln for ln in seen.split("\n")[:-1] if ln.strip()])
            with torch.no_grad():
                hs = model(input_ids=torch.tensor([prompt_ids + gen], device="cuda"), output_hidden_states=True).hidden_states
                span = slice(len(prompt_ids) - 1, len(prompt_ids) + len(gen) - 1)  # the positions that produced each reply token
                logp = sum(head(norm(hs[layer + 1][0, span].float() @ J[layer].T).to(head.weight.dtype)).float().log_softmax(-1) for layer in layers) / len(layers)
            for k in range(4):
                rows = torch.tensor([j for j, ln in enumerate(line_of) if ln == k], device="cuda")
                mean = logp[rows].mean(0)
                lines_.append({"story": s, "line": k, "reply": reply, "wrote": reply_lines[k].strip(), "score": torch.stack([mean[w].logsumexp(-1) for w in word_ids]).cpu(),
                               "all_words": mean[kept].cpu(), "raw_top": [kept_words[j] for j in mean[kept].topk(cfg.top).indices.tolist()]})
    print(f"{len(lines_)} lines from {len(lines_) // 4} replies, {dropped} dropped; {time.perf_counter() - t0:.0f}s", flush=True)

    # 3. Translations: each word against its own mean (and spread) over all lines.
    X = torch.stack([ln.pop("score") for ln in lines_])
    X = X - X.mean(0)
    A = torch.stack([ln.pop("all_words") for ln in lines_])
    Z = (A - A.mean(0)) / A.std(0).clamp_min(1e-6)
    story_cols = {s: torch.tensor([words.index(w) for w in ref_words[s]]) for s in STORIES}
    ident, fit = [], []
    for i, ln in enumerate(lines_):
        ln["translation"] = [words[j] for j in X[i].topk(cfg.top).indices.tolist()]
        seen_lower, open_words = set(), []
        for j in Z[i].topk(4 * cfg.top).indices.tolist():
            if kept_words[j].lower() not in seen_lower:
                seen_lower.add(kept_words[j].lower())
                open_words.append(kept_words[j])
        ln["open_translation"] = open_words[:8]
        scores = {s: X[i, c].mean().item() for s, c in story_cols.items()}
        ln["guessed_story"] = max(scores, key=scores.get)
        ident.append(ln["guessed_story"] == ln["story"])
        fit.append(sum(w in ref_words[ln["story"]] for w in ln["translation"]) / cfg.top)
    mean = lambda xs: sum(xs) / len(xs)  # noqa: E731
    base_fit = mean([len(ref_words[s]) / len(words) for s in STORIES])
    (out / "samples.jsonl").write_text("\n".join(json.dumps(ln, ensure_ascii=False) for ln in lines_) + "\n")

    # 4. Report.
    report = [f"# A story told in an invented language: {cfg.model}, {cfg.lens} lens\n", f"why: {cfg.why}\n",
              f"- {len(STORIES)} stories; {len(lines_) // 4} invented tellings kept ({dropped} dropped: not exactly four lines, or a reference word inside the reply)",
              f"- the lens is read at the positions that produce each line; blocks {layers[0]} to {layers[-1]} of {n_layers}",
              f"- list = {len(words)} content words from the model's own English tellings (title words left out); the lens never sees those tellings",
              "SHOULD: `story identified` is far above 12%, ELSE the lens does not show which story is being told.\n",
              "## The prompt\n", "> " + PROMPT.format(story=STORIES[0]), "\n## Scores\n",
              md([{"score": "story identified from one line", "value": f"{mean(ident):.0%}", "by guessing": f"{1 / len(STORIES):.0%}"},
                  {"score": "list words of a line that are in the true story's English telling", "value": f"{mean(fit):.0%}", "by guessing": f"{base_fit:.0%}"}]),
              f"\n({len(lines_)} lines.)\n", "## The first invented telling of each story\n"]
    for s in STORIES:
        first = [ln for ln in lines_ if ln["story"] == s][:4]
        if not first:
            continue
        report += [f"### {s}\n", "The model's English telling, asked separately (the lens does not see it):\n", "> " + reference[s].replace("\n", "\n> ") + "\n",
                   md([{"line the model wrote": ln["wrote"], "translation, from the list": ", ".join(f"**{w}**" if w in ref_words[s] else w for w in ln["translation"]),
                        "translation, no list": ", ".join(ln["open_translation"]), "raw top words": ", ".join(ln["raw_top"])} for ln in first]) + "\n"]
    report.append(f"run.md: {(out / 'run.md').resolve()}\ntotal {time.perf_counter() - t0:.0f}s; peak GPU {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
    (out / "run.md").write_text("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main(tyro.cli(Config))
