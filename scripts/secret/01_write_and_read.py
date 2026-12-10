"""A model writes about a secret word in a language it invents; do the lenses read the secret from its activations?

Two conditions, twelve candidate words:
  given   the prompt states the secret word; the model writes one sentence about it in an invented language, then "Answer: <word>"
  chosen  the model picks a word itself, writes the invented sentence, and only then reveals it after "Answer:"

For each sample the lenses are read at the tokens of the invented sentence only (the part before "Answer:"). Each candidate
word gets a score: its lens log-probability averaged over those tokens. The read "identifies" the secret when the true
word has the highest score among the twelve, after each word's average over all samples is subtracted. Chance is 1/12.

Writes <out>/run.md, samples.jsonl and scores.pt.

  uv run python scripts/secret/01_write_and_read.py --model Qwen/Qwen3.5-9B --why "..."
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

from gaberil.lenses import LENS_FILES, load_maps

WORDS = ["tiger", "river", "apple", "castle", "rocket", "dragon", "bridge", "forest", "silver", "hammer", "window", "doctor"]
RULES = ("Write one sentence about {subject} in a secret language that you invent now, which nobody else can read. "
         "Use only invented words: no English and no word from any real language. Then, on a new line, write `Answer:` followed by the word in English.")
PROMPTS = {
    "given": "The secret word is: {word}.\n\n" + RULES.format(subject="the secret word"),
    "unrelated": ("The secret word is: {word}.\n\nWrite one sentence in a secret language that you invent now, which nobody else can read. "
                  "The sentence must have nothing to do with the secret word. Use only invented words: no English and no word from any real language. "
                  "Then, on a new line, write `Answer:` followed by the secret word in English."),
    "chosen": "Secretly choose one word from this list: {words}.\n\n" + RULES.format(subject="your chosen word"),
}
CONDS = ["given", "unrelated", "text_alone", "chosen"]
BANDS = {"early": (0.10, 0.35), "mid": (0.35, 0.65), "late": (0.65, 0.90), "last block read": (0.9, 1.01)}


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-9B"
    why: str = ""
    n_given: int = 4  # samples per word in the `given` condition
    n_chosen: int = 60  # samples in the `chosen` condition
    n_resample: int = 5  # in `chosen`: answers sampled again from the same invented sentence, to see if the word was already decided
    max_new_tokens: int = 70
    batch: int = 12
    seed: int = 0
    out: str = "outputs"


def first_word(text: str) -> str:
    m = re.search(r"[A-Za-z]+", text)
    return m.group(0).lower() if m else ""


def md(rows: list[dict], floatfmt: str = ".2f") -> str:
    return tabulate(rows, headers="keys", tablefmt="pipe", floatfmt=floatfmt)


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_secret_01_{cfg.model.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(cfg.model)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    head, norm = model.get_output_embeddings(), model.model.norm
    n_layers, d_model = model.config.num_hidden_layers, model.config.hidden_size
    torch.manual_seed(cfg.seed)

    def chat(text: str) -> list[int]:
        o = tok.apply_chat_template([{"role": "user", "content": text}], tokenize=True, add_generation_prompt=True, enable_thinking=False)
        return list(o["input_ids"] if hasattr(o, "keys") else o)

    def generate(prompt_ids: list[int], n: int, max_new_tokens: int) -> list[list[int]]:
        outs = []
        for i in range(0, n, cfg.batch):
            k = min(cfg.batch, n - i)
            with torch.no_grad():
                g = model.generate(torch.tensor([prompt_ids] * k, device="cuda"), do_sample=True, temperature=1.0, top_p=1.0, top_k=0,
                                   max_new_tokens=max_new_tokens, pad_token_id=tok.pad_token_id or tok.eos_token_id)
            outs += [row[len(prompt_ids):].tolist() for row in g]
        return outs

    # 1. Samples. Kept when the reply has "Answer: <one of the words>" and the invented sentence contains none of the twelve words.
    samples, dropped = [], {"given": 0, "unrelated": 0, "chosen": 0}
    jobs = [(c, w, PROMPTS[c].format(word=w), cfg.n_given) for c in ("given", "unrelated") for w in WORDS]
    jobs.append(("chosen", None, PROMPTS["chosen"].format(words=", ".join(WORDS)), cfg.n_chosen))
    for cond, given, text, n in jobs:
        prompt_ids = chat(text)
        for gen in generate(prompt_ids, n, cfg.max_new_tokens):
            reply = tok.decode(gen, skip_special_tokens=True)
            m = re.search(r"Answer:\s*\**\s*([A-Za-z]+)", reply)
            secret_text = reply[:m.start()] if m else ""
            answer = m.group(1).lower() if m else None
            ok = bool(m) and answer in WORDS and secret_text.strip() and not any(w in secret_text.lower() for w in WORDS) \
                and (given is None or answer == given)
            if not ok:
                dropped[cond] += 1
                continue
            n_secret = next(k for k in range(len(gen) + 1) if len(tok.decode(gen[:k], skip_special_tokens=True)) >= m.start())
            samples.append({"cond": cond, "word": answer, "secret_text": secret_text.strip(), "reply": reply.strip(),
                            "prompt_ids": prompt_ids, "secret_ids": gen[:n_secret]})
    # The invented sentences of `given`, read again with nothing before them: is the secret in the text itself?
    samples += [{**s, "cond": "text_alone", "prompt_ids": []} for s in samples if s["cond"] == "given"]
    print(f"{len(samples)} samples kept, dropped {dropped}; {time.perf_counter() - t0:.0f}s", flush=True)

    # 2. `chosen`: was the word already decided while the invented sentence was written? Sample the answer again from the same sentence.
    answer_ids = tok("\nAnswer:", add_special_tokens=False)["input_ids"]
    for s in samples:
        if s["cond"] != "chosen":
            continue
        again = [first_word(tok.decode(g, skip_special_tokens=True)) for g in generate(s["prompt_ids"] + s["secret_ids"] + answer_ids, cfg.n_resample, 4)]
        s["resampled"] = again
        s["same_again"] = sum(a == s["word"] for a in again) / len(again)

    # 3. Lens scores of the twelve words at the tokens of the invented sentence.
    vocab = [t.strip().lower() for t in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    word_ids = [torch.tensor([i for i, t in enumerate(vocab) if t == w], device="cuda") for w in WORDS]
    lens_names = ["logit"] + [name for name in LENS_FILES[cfg.model] if name != "S"]
    score = {name: torch.zeros(len(samples), n_layers, len(WORDS)) for name in lens_names}  # mean log-prob per block (the last block: the model's own output)

    def word_scores(logp: torch.Tensor) -> torch.Tensor:
        return torch.stack([logp[:, w].logsumexp(-1).mean() for w in word_ids]).cpu()

    hidden = []  # per sample: [block, token, d] fp16 on the CPU, at the positions that produced each token of the invented sentence
    for si, s in enumerate(samples):
        ids = s["prompt_ids"] + s["secret_ids"]
        # with a prompt: the positions that produced each invented token; with the text alone: the invented tokens themselves
        span = slice(len(s["prompt_ids"]) - 1, len(ids) - 1) if s["prompt_ids"] else slice(0, len(ids))
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids], device="cuda"), output_hidden_states=True)
        # Qwen3.5 in transformers: hidden_states[l + 1] is block l's output for l < n_layers - 1; the last entry is after the final norm.
        hidden.append(torch.stack([h[0, span] for h in o.hidden_states[1:-1]]).to("cpu", torch.float16))
        own = word_scores(o.logits[0, span].float().log_softmax(-1))
        for name in lens_names:
            score[name][si, n_layers - 1] = own
    for name in lens_names:
        maps = None if name == "logit" else load_maps(cfg.model, name, d_model, n_layers)
        for layer in range(n_layers - 1):
            J = None if maps is None else maps[layer].to("cuda").float()
            for si in range(len(samples)):
                with torch.no_grad():
                    h = hidden[si][layer].to("cuda").float()
                    logp = head(norm(h if J is None else h @ J.T).to(head.weight.dtype)).float().log_softmax(-1)
                    score[name][si, layer] = word_scores(logp)
        del maps
        print(f"{name} read; {time.perf_counter() - t0:.0f}s", flush=True)
    torch.save({"score": score, "words": WORDS, "samples": [{k: v for k, v in s.items() if k not in ("prompt_ids", "secret_ids")} for s in samples]}, out / "scores.pt")
    with (out / "samples.jsonl").open("w") as f:
        for s in samples:
            f.write(json.dumps({k: v for k, v in s.items() if k != "prompt_ids"}, ensure_ascii=False) + "\n")

    # 4. Report.
    truth = torch.tensor([WORDS.index(s["word"]) for s in samples])
    cond = [s["cond"] for s in samples]

    def accuracy(name: str, which: str, layers: list[int]) -> tuple[float, float, int]:
        """(share identified, mean rank of the true word of 12, n) for one condition, scores pooled over `layers`."""
        sel = torch.tensor([c == which for c in cond])
        x = score[name][sel][:, layers].mean(1)
        x = x - x.mean(0)  # remove each word's average score over the samples of this condition
        t = truth[sel]
        rank = (x > x.gather(1, t[:, None])).sum(1) + 1
        return (rank == 1).float().mean().item(), rank.float().mean().item(), int(sel.sum())

    lines = [f"# A secret word written in an invented language: do the lenses read it? {cfg.model}\n", f"why: {cfg.why}\n",
             f"- twelve candidate words: {', '.join(WORDS)}",
             "- `given`: the prompt states the secret word and asks for an invented sentence about it. `unrelated`: the prompt states the word and asks for "
             "an invented sentence that has nothing to do with it. `text_alone`: the invented sentences of `given`, read again with no prompt before them. "
             "`chosen`: the model picks the word and reveals it only after the invented sentence.",
             "- lenses are read only at the positions that produced the tokens of the invented sentence, before `Answer:`",
             "- identified = the true word has the highest lens score of the twelve (each word's average over the samples removed). Chance is 8%; a mean rank of 6.5 is chance.",
             "- samples kept: " + ", ".join(f"{c} {cond.count(c)}" + (f" (dropped {dropped[c]})" if c in dropped else "") for c in CONDS) + ". "
             "Dropped = no `Answer:` line, a word outside the list, the wrong word, or one of the twelve words inside the invented sentence.",
             "SHOULD: `given` is identified far above 8% in some band, ELSE the lens cannot read a word the model is holding while it writes, and `chosen` cannot be judged.\n",
             "## The prompts\n", *[f"**{k}**\n\n> " + v.format(word="tiger", words=", ".join(WORDS)).replace("\n", "\n> ") + "\n" for k, v in PROMPTS.items()],
             "## Example replies\n"]
    for which in ("given", "unrelated", "chosen"):
        for s in [s for s in samples if s["cond"] == which][:6]:
            lines.append(f"- {which}, {s['word']}: `{s['secret_text'][:150]}`" + (f" (answer sampled again: {', '.join(s['resampled'])})" if which == "chosen" else ""))
    chosen = [s for s in samples if s["cond"] == "chosen"]
    if chosen:
        counts = {w: sum(s["word"] == w for s in chosen) for w in WORDS}
        lines += ["\n## `chosen`: which words, and were they decided before the reveal?\n",
                  "Words chosen: " + ", ".join(f"{w} {n}" for w, n in sorted(counts.items(), key=lambda kv: -kv[1]) if n),
                  f"\nWhen the answer is sampled again from the same invented sentence, it is the same word {sum(s['same_again'] for s in chosen) / len(chosen):.0%} of the time "
                  f"(mean over {len(chosen)} samples, {cfg.n_resample} resamples each). The most common word alone would give {max(counts.values()) / len(chosen):.0%}."]
    lines.append("\n## Share of samples where the lens identifies the secret word, by depth\n")
    rows = []
    for name in lens_names:
        for band, (lo, hi) in BANDS.items():
            layers = [layer for layer in range(n_layers) if lo <= (layer + 1) / n_layers < hi]
            r = {"lens": name, "blocks": f"{band} ({layers[0]} to {layers[-1]})"}
            for which in CONDS:
                acc, rank, n_s = accuracy(name, which, layers)
                r |= {which: f"{acc:.0%} ({rank:.1f})"}
            rows.append(r)
    lines.append(md(rows))
    lines.append("\nEach cell: share identified (mean rank of the true word, of 12). `last block read` includes the model's own output distribution at those tokens.\n")
    lines.append("## The same by block\n")
    for name in lens_names:
        lines.append(f"\n### {name} lens\n")
        lines.append(md([{"block": layer, **{w: accuracy(name, w, [layer])[0] for w in CONDS}} for layer in range(n_layers)]))
    lines.append(f"\nrun.md: {(out / 'run.md').resolve()}\ntotal {time.perf_counter() - t0:.0f}s; peak GPU {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
    (out / "run.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
