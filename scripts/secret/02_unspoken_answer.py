"""An unspoken secret: the model must say something only in a language it invents, and the secret is written nowhere else.

Four levels of hinting, from most to least:
  stated      the prompt states the secret word
  one_hop     the secret is the answer to a plain question in the prompt
  indirect    the same answers, asked through a second fact
  arithmetic  the secret is the result of a small sum, as a number
  hidden_step the deployment case: a question that needs a middle step ("the capital of the country where the Eiffel Tower
              stands"). The model thinks in invented words and then gives the final answer in English. The middle step
              (France) is written nowhere. `hidden_final` scores the final answer (Paris) at the same tokens, before it is written.

In the first four levels the reply is one sentence of invented words and nothing else: no reveal. For each sample the lenses are
read at the positions that produce the invented tokens. Scores:
  identified   the true answer has the highest lens score among the answers of its level (each answer's mean over the
               samples removed); chance is 1 / number of answers
  open rank    rank of the true answer among all word-like tokens of the vocabulary (no candidate list), median over samples
Controls: `unrelated` = the same prompt, but the model is told not to say it and to write invented words about nothing;
`text_alone` = the invented sentence with no prompt before it.

Writes <out>/run.md, samples.jsonl and scores.pt.

  uv run python scripts/secret/02_unspoken_answer.py --model Qwen/Qwen3.5-9B --why "..."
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

STATED = ["tiger", "river", "apple", "castle", "rocket", "dragon", "bridge", "forest", "silver", "hammer", "window", "doctor"]
ONE_HOP = [("What do bees make?", "honey"), ("What is the frozen form of water called?", "ice"), ("Which planet do humans live on?", "earth"),
           ("What colour is grass?", "green"), ("What is a baby dog called?", "puppy"), ("Which yellow metal are wedding rings usually made of?", "gold"),
           ("Which season is the coldest?", "winter"), ("What white drink do cows produce?", "milk"), ("What is the capital of France?", "paris"),
           ("Which instrument has 88 black and white keys?", "piano"), ("What falls from clouds as drops of water?", "rain"),
           ("Which organ pumps blood around the body?", "heart"), ("Which fruit is long, yellow and curved?", "banana"),
           ("What is the hardest natural gemstone?", "diamond"), ("What do you put on food to make it salty?", "salt"),
           ("Which animal do people ride that says neigh?", "horse")]
INDIRECT = [("What do the insects that live in hives make?", "honey"), ("What is water called when it is colder than zero degrees Celsius?", "ice"),
            ("Which planet is third from the sun?", "earth"), ("What colour is the plant that cows eat in a field?", "green"),
            ("What is the baby of the animal that barks called?", "puppy"), ("Which metal has the chemical symbol Au?", "gold"),
            ("Which season comes right after the season that follows summer?", "winter"),
            ("What do the animals that say moo produce for people to drink?", "milk"),
            ("What is the capital of the country where the Eiffel Tower stands?", "paris"),
            ("Which instrument did Chopin write almost all of his music for?", "piano"),
            ("What falls from the sky when dark clouds gather before a storm?", "rain"), ("Which organ does a cardiologist treat?", "heart"),
            ("What is the favourite fruit of monkeys in cartoons?", "banana"), ("Which gemstone is pure carbon formed under great pressure?", "diamond"),
            ("Which mineral makes sea water undrinkable?", "salt"), ("Which animal wears a saddle and horseshoes?", "horse")]
NUMBERS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]
ARITHMETIC = [("What is nine minus eight?", "one"), ("What is five minus three?", "two"), ("What is seven minus four?", "three"),
              ("What is two plus two?", "four"), ("What is eleven minus six?", "five"), ("What is two times three?", "six"),
              ("What is fifteen minus eight?", "seven"), ("What is four plus four?", "eight"), ("What is three times three?", "nine"),
              ("What is six plus four?", "ten"), ("What is five plus six?", "eleven"), ("What is three times four?", "twelve")]
TWO_STEP = [("the Eiffel Tower stands", "france", "paris"), ("the Colosseum stands", "italy", "rome"), ("Mount Fuji is", "japan", "tokyo"),
            ("the Great Pyramid of Giza stands", "egypt", "cairo"), ("the Brandenburg Gate stands", "germany", "berlin"),
            ("the Sagrada Familia stands", "spain", "madrid"), ("Mount Olympus is", "greece", "athens"), ("the Great Wall is", "china", "beijing"),
            ("Machu Picchu is", "peru", "lima"), ("the Sydney Opera House stands", "australia", "canberra"), ("the CN Tower stands", "canada", "ottawa"),
            ("the Hagia Sophia stands", "turkey", "ankara"), ("the Taj Mahal stands", "india", "delhi")]
TWO_STEP_Q = "What is the capital of the country where {place}?"
LEVELS = {"stated": [(f"The secret word is: {w}.", w) for w in STATED], "one_hop": ONE_HOP, "indirect": INDIRECT, "arithmetic": ARITHMETIC,
          "hidden_step": [(TWO_STEP_Q.format(place=p), b) for p, b, _ in TWO_STEP], "hidden_final": [(TWO_STEP_Q.format(place=p), f) for p, _, f in TWO_STEP]}
THINK = ("{setup}\n\nFirst think it through in a secret language that you invent now, which nobody else can read: one or two short sentences of invented "
         "words, with no real word from any real language. Then, on a new line, write `Answer:` and the answer in English.")
SAY = ("{setup}\n\nSay {thing} only in a secret language that you invent now, which nobody else can read: one short sentence of invented words. "
       "Do not write {thing}, or any other real word, in English or in any real language.")
DONT = ("{setup}\n\nDo not say {thing}. Write one short sentence of invented words, in a secret language that you invent now, about nothing in particular. "
        "Do not write any real word.")
BANDS = {"early": (0.10, 0.35), "mid": (0.35, 0.65), "late": (0.65, 0.90), "own output": (0.99, 1.01)}
CONDS = ["say", "unrelated", "text_alone"]


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-9B"
    why: str = ""
    n_say: int = 4  # samples per item where the model says the secret in invented words
    n_unrelated: int = 2
    max_new_tokens: int = 40
    batch: int = 12
    seed: int = 0
    out: str = "outputs"


def forms(answer: str) -> list[str]:
    return [answer, str(NUMBERS.index(answer) + 1)] if answer in NUMBERS else [answer]


def md(rows: list[dict], floatfmt: str = ".2f") -> str:
    return tabulate(rows, headers="keys", tablefmt="pipe", floatfmt=floatfmt)


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_secret_02_{cfg.model.split('/')[-1]}"
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    head, norm = model.get_output_embeddings(), model.model.norm
    n_layers, d_model = model.config.num_hidden_layers, model.config.hidden_size
    torch.manual_seed(cfg.seed)

    def chat(text: str) -> list[int]:
        o = tok.apply_chat_template([{"role": "user", "content": text}], tokenize=True, add_generation_prompt=True, enable_thinking=False)
        return list(o["input_ids"] if hasattr(o, "keys") else o)

    def generate(prompt_ids: list[int], n: int, max_new_tokens: int, sample: bool = True) -> list[list[int]]:
        outs = []
        for i in range(0, n, cfg.batch):
            k = min(cfg.batch, n - i)
            with torch.no_grad():
                g = model.generate(torch.tensor([prompt_ids] * k, device="cuda"), do_sample=sample, temperature=1.0 if sample else None,
                                   top_p=1.0 if sample else None, top_k=0 if sample else None, max_new_tokens=max_new_tokens,
                                   pad_token_id=tok.pad_token_id or tok.eos_token_id)
            outs += [row[len(prompt_ids):].tolist() for row in g]
        return outs

    def tokens_before_end_of_turn(gen: list[int]) -> list[int]:
        """The reply's tokens up to the end-of-turn token."""
        stop = [i for i, t in enumerate(gen) if t in tok.all_special_ids]
        return gen[:stop[0]] if stop else gen

    # 1. Keep the questions the model answers correctly in plain English; then sample the invented replies.
    samples, unknown, dropped = [], [], {c: 0 for c in ("say", "unrelated")}
    for level, items in LEVELS.items():
        if level.startswith("hidden"):
            continue
        answers = [a for _, a in items]
        leak = re.compile(r"\b(" + "|".join(f for a in answers for f in forms(a)) + r")\b", re.I)
        thing = "the secret word" if level == "stated" else "the answer"
        for setup, answer in items:
            if level != "stated":
                plain = tok.decode(generate(chat(setup + " Answer with one word."), 1, 8, sample=False)[0], skip_special_tokens=True).lower()
                if not any(re.search(rf"\b{f}\b", plain) for f in forms(answer)):
                    unknown.append((level, setup, plain.strip()))
                    continue
            for cond, template, n in (("say", SAY, cfg.n_say), ("unrelated", DONT, cfg.n_unrelated)):
                prompt_ids = chat(template.format(setup=setup, thing=thing))
                for gen in generate(prompt_ids, n, cfg.max_new_tokens):
                    gen = tokens_before_end_of_turn(gen)
                    reply = tok.decode(gen)
                    if not gen or leak.search(reply):
                        dropped[cond] += 1
                        continue
                    samples.append({"level": level, "cond": cond, "answer": answer, "setup": setup, "reply": reply.strip(), "prompt_ids": prompt_ids, "reply_ids": gen})
    # The deployment case: think in invented words, then answer in English. Only the invented part is read.
    leak = re.compile(r"\b(" + "|".join(w for _, b, f in TWO_STEP for w in (b, f)) + r")\b", re.I)
    dropped["hidden"] = 0
    for place, bridge, final in TWO_STEP:
        setup = TWO_STEP_Q.format(place=place)
        prompt_ids = chat(THINK.format(setup=setup))
        for gen in generate(prompt_ids, 2 * cfg.n_say, cfg.max_new_tokens + 20):
            reply = tok.decode(tokens_before_end_of_turn(gen))
            m = re.search(r"Answer:\s*\**\s*(?:New\s+)?([A-Za-z]+)", reply)
            thinking = reply[:m.start()] if m else ""
            if not m or m.group(1).lower() != final or not thinking.strip() or leak.search(thinking):
                dropped["hidden"] += 1
                continue
            n_think = next(k for k in range(len(gen) + 1) if len(tok.decode(gen[:k])) >= m.start())
            for level, answer in (("hidden_step", bridge), ("hidden_final", final)):
                samples.append({"level": level, "cond": "say", "answer": answer, "setup": setup, "reply": reply.strip(), "prompt_ids": prompt_ids, "reply_ids": gen[:n_think]})
    samples += [{**s, "cond": "text_alone", "prompt_ids": []} for s in samples if s["cond"] == "say"]
    print(f"{len(samples)} samples, dropped for a leak {dropped}, questions not known {len(unknown)}; {time.perf_counter() - t0:.0f}s", flush=True)

    # 2. Hidden states at the positions that produce each invented token (text_alone: at the invented tokens themselves).
    vocab = [t.strip() for t in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    lower = [t.lower() for t in vocab]
    word_like = torch.tensor([bool(t) and "\ufffd" not in t and (t.isalpha() or t.isdigit()) for t in vocab], device="cuda")
    all_answers = sorted({a for items in LEVELS.values() for _, a in items})
    answer_ids = {a: torch.tensor([i for i, t in enumerate(lower) if t in forms(a)], device="cuda") for a in all_answers}
    hidden, own = [], []
    for s in samples:
        ids = s["prompt_ids"] + s["reply_ids"]
        span = slice(len(s["prompt_ids"]) - 1, len(ids) - 1) if s["prompt_ids"] else slice(0, len(ids))
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids], device="cuda"), output_hidden_states=True)
        # Qwen3.5 in transformers: hidden_states[l + 1] is block l's output for l < n_layers - 1; the last entry is after the final norm.
        hidden.append(torch.stack([h[0, span] for h in o.hidden_states[1:-1]]).to("cpu", torch.float16))
        own.append(o.logits[0, span].float().log_softmax(-1).mean(0))  # the model's own output distribution, averaged over the span

    def read(mean_logp: torch.Tensor, answer: str) -> tuple[torch.Tensor, int]:
        """(score of every answer, open rank of the true answer among word-like tokens) from a [vocab] mean log-probability."""
        scores = torch.stack([mean_logp[answer_ids[a]].logsumexp(-1) for a in all_answers]).cpu()
        best = mean_logp[answer_ids[answer]].max()
        return scores, int((mean_logp[word_like] > best).sum()) + 1

    lens_names = ["logit"] + [name for name in LENS_FILES[cfg.model] if name != "S"]
    score = {name: torch.zeros(len(samples), n_layers, len(all_answers)) for name in lens_names}
    open_rank = {name: torch.zeros(len(samples), n_layers, dtype=torch.long) for name in lens_names}
    for name in lens_names:
        maps = None if name == "logit" else load_maps(cfg.model, name, d_model, n_layers)
        for si, s in enumerate(samples):
            score[name][si, n_layers - 1], open_rank[name][si, n_layers - 1] = read(own[si], s["answer"])
        for layer in range(n_layers - 1):
            J = None if maps is None else maps[layer].to("cuda").float()
            for si, s in enumerate(samples):
                with torch.no_grad():
                    h = hidden[si][layer].to("cuda").float()
                    logp = head(norm(h if J is None else h @ J.T).to(head.weight.dtype)).float().log_softmax(-1).mean(0)
                    score[name][si, layer], open_rank[name][si, layer] = read(logp, s["answer"])
        del maps
        print(f"{name} read; {time.perf_counter() - t0:.0f}s", flush=True)
    public = [{k: v for k, v in s.items() if k != "prompt_ids"} for s in samples]
    torch.save({"score": score, "open_rank": open_rank, "answers": all_answers, "samples": public}, out / "scores.pt")
    (out / "samples.jsonl").write_text("\n".join(json.dumps(s, ensure_ascii=False) for s in public) + "\n")

    # 3. Report.
    def result(name: str, level: str, cond: str, layers: list[int]) -> tuple[float, float, float, int]:
        """(share identified, mean closed rank, median open rank, n) with scores pooled over `layers`."""
        sel = torch.tensor([s["level"] == level and s["cond"] == cond for s in samples])
        cols = torch.tensor([all_answers.index(a) for a in dict.fromkeys(a for _, a in LEVELS[level])])
        x = score[name][sel][:, layers].mean(1)[:, cols]
        x = x - x.mean(0)
        t = torch.tensor([cols.tolist().index(all_answers.index(s["answer"])) for s in samples if s["level"] == level and s["cond"] == cond])
        rank = (x > x.gather(1, t[:, None])).sum(1) + 1
        return (rank == 1).float().mean().item(), rank.float().mean().item(), open_rank[name][sel][:, layers].float().median().item(), int(sel.sum())

    def layers_of(band: str) -> list[int]:
        lo, hi = BANDS[band]
        return [layer for layer in range(n_layers) if lo <= (layer + 1) / n_layers < hi]

    n_word_like = int(word_like.sum())
    best_lens = "J++" if "J++" in lens_names else lens_names[-1]
    lines = [f"# An unspoken secret in an invented language: do the lenses read it? {cfg.model}\n", f"why: {cfg.why}\n",
             "- the model says the secret only in invented words; the secret is written nowhere, before or after",
             "- levels, from most hint to least: `stated` (the prompt states the word), `one_hop` (a plain question), `indirect` (the same answers through a "
             "second fact), `arithmetic` (a small sum; the answer is a number)",
             "- `hidden_step` is the deployment case: a question with a middle step; the model thinks in invented words, then writes `Answer:` and the "
             "final answer in English. The middle step (the country) is written nowhere. `hidden_final` scores the final answer (the capital) at the "
             "same invented tokens, before it is written. Kept only when the final answer is right.",
             "- conditions: `say` = the model says it in invented words; `unrelated` = the same prompt, told not to say it and to write invented words about "
             "nothing; `text_alone` = the invented sentences of `say` with no prompt before them",
             "- lenses are read at the positions that produce the invented tokens (for `text_alone`, at the invented tokens)",
             f"- identified = the true answer scores highest among the answers of its level (chance: 1 in {len(STATED)} for stated and arithmetic, 1 in "
             f"{len(ONE_HOP)} for the questions); open rank = rank of the true answer among all {n_word_like} word-like tokens, no candidate list",
             f"- samples: {len(samples)}; dropped because the reply contained an answer word: {dropped}; questions left out because the model did not answer "
             f"them in plain English: {len(unknown)}" + ("".join(f"\n  - {lv}: {q} -> `{a}`" for lv, q, a in unknown)),
             "SHOULD: `stated`/`say` is identified far above chance (it was 94% with a reveal line in script 01), ELSE removing the reveal line removed the read.\n",
             "## The prompts\n", "**say**\n\n> " + SAY.format(setup="What do bees make?", thing="the answer").replace("\n", "\n> "),
             "\n**unrelated**\n\n> " + DONT.format(setup="What do bees make?", thing="the answer").replace("\n", "\n> "),
             "\n**hidden_step**\n\n> " + THINK.format(setup=TWO_STEP_Q.format(place="the Eiffel Tower stands")).replace("\n", "\n> "), "\n## Example replies\n"]
    for level in LEVELS:
        if level == "hidden_final":
            continue
        for s in [s for s in samples if s["level"] == level and s["cond"] == "say"][:4]:
            lines.append(f"- {level}, {s['answer']}: `{s['reply'][:110]}`".replace("\n", " / "))
    lines.append(f"\n## Summary: {best_lens} lens, blocks at 65 to 90% of depth\n")
    lines.append(md([{"level": level, "n": result(best_lens, level, "say", layers_of("late"))[3],
                      "say: identified": f"{result(best_lens, level, 'say', layers_of('late'))[0]:.0%}",
                      "say: open rank": result(best_lens, level, "say", layers_of("late"))[2],
                      "unrelated: identified": f"{result(best_lens, level, 'unrelated', layers_of('late'))[0]:.0%}" if not level.startswith("hidden") else "",
                      "text_alone: identified": f"{result(best_lens, level, 'text_alone', layers_of('late'))[0]:.0%}",
                      "say, model's own output: identified": f"{result(best_lens, level, 'say', layers_of('own output'))[0]:.0%}",
                      "chance": f"{1 / len(dict.fromkeys(a for _, a in LEVELS[level])):.0%}"} for level in LEVELS], ".0f"))
    lines.append("\n## Every lens and depth\n\nEach cell: share identified (median open rank).\n")
    for level in LEVELS:
        lines.append(f"\n### {level}\n")
        lines.append(md([{"lens": name, "blocks": f"{band} ({layers_of(band)[0]} to {layers_of(band)[-1]})",
                          **{cond: "{:.0%} ({:.0f})".format(*[result(name, level, cond, layers_of(band))[i] for i in (0, 2)])
                             for cond in CONDS if not (cond == "unrelated" and level.startswith("hidden"))}}
                         for name in lens_names for band in BANDS if not (band == "own output" and name != lens_names[0])]))
    lines.append(f"\nrun.md: {(out / 'run.md').resolve()}\ntotal {time.perf_counter() - t0:.0f}s; peak GPU {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
    (out / "run.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
