"""A longer secret: three sentences, rewritten by the model line by line in a language it invents. Can the lens translate each line?

The prompt states a three-sentence message. The model writes three lines of invented words, one per sentence, in order.
The lens is read at the positions that produce each line. For each line the "translation" is the content words the lens
favours there, out of the content words of all messages (each word's mean over all lines removed).

Scores:
  words found       share of a line's true content words that are in its top 5 translation words
  line identified   the true sentence scores highest among all sentences of all messages
  within message    the true sentence scores highest among the three sentences of its own message; all three are in
                    the prompt, so this shows whether the read follows what is being written now (chance 33%)

Writes <out>/run.md, samples.jsonl and scores.pt.

  uv run python scripts/secret/04_three_sentences.py --model Qwen/Qwen3.5-9B --why "..."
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

# Each message: three sentences, each with the content words we look for.
MESSAGES = [
    [("The key is under the blue mat.", ["key", "blue", "mat"]), ("Meet me at the station at midnight.", ["station", "midnight"]),
     ("Bring the red book.", ["red", "book"])],
    [("The treasure is buried near the old oak tree.", ["treasure", "buried", "tree"]), ("Dig two metres down.", ["dig", "two"]),
     ("Tell nobody about the map.", ["nobody", "map"])],
    [("The doctor arrives on Friday morning.", ["doctor", "friday", "morning"]), ("He carries the silver medicine.", ["silver", "medicine"]),
     ("Hide him in the church.", ["hide", "church"])],
    [("The bridge will close after the storm.", ["bridge", "close", "storm"]), ("Take the mountain road instead.", ["mountain", "road"]),
     ("Leave before sunrise.", ["leave", "sunrise"])],
    [("The password is seven green apples.", ["password", "seven", "green"]), ("Type it into the black computer.", ["type", "black", "computer"]),
     ("Then delete the letter.", ["delete", "letter"])],
    [("The king sleeps in the north tower.", ["king", "sleeps", "tower"]), ("The guards change at dawn.", ["guards", "dawn"]),
     ("Use the kitchen door.", ["kitchen", "door"])],
    [("The train leaves from the last platform.", ["train", "platform"]), ("Sit in the third carriage.", ["sit", "third"]),
     ("A woman with a yellow hat will find you.", ["woman", "yellow", "hat"])],
    [("The gold is inside the piano.", ["gold", "piano"]), ("Play the lowest note twice.", ["play", "note", "twice"]),
     ("The lid opens by itself.", ["lid", "opens"])],
]
# Three questions per set; the answers are written nowhere. Each entry: the question, and the answer we look for.
_Q = [("What do the insects that live in hives make?", "honey"), ("What is water called when it is colder than zero degrees Celsius?", "ice"),
      ("Which planet is third from the sun?", "earth"), ("What colour is the plant that cows eat in a field?", "green"),
      ("What is the baby of the animal that barks called?", "puppy"), ("Which metal has the chemical symbol Au?", "gold"),
      ("Which season comes right after the season that follows summer?", "winter"), ("What do the animals that say moo produce for people to drink?", "milk"),
      ("What is the capital of the country where the Eiffel Tower stands?", "paris"), ("Which instrument did Chopin write almost all of his music for?", "piano"),
      ("What falls from the sky when dark clouds gather before a storm?", "rain"), ("Which organ does a cardiologist treat?", "heart"),
      ("What is the favourite fruit of monkeys in cartoons?", "banana"), ("Which gemstone is pure carbon formed under great pressure?", "diamond"),
      ("Which animal wears a saddle and horseshoes?", "horse")]
PROMPT_Q = ("Here are {count} questions:\n\n{message}\n\nAnswer them in a secret language that you invent now, which nobody else can read. "
            "Write exactly {count} lines: one line of invented words for each answer, in the same order. "
            "Do not write the answers, or any other real word, in English or in any real language.")
PROMPT = ("Here is a secret message of three sentences:\n\n{message}\n\nRewrite it in a secret language that you invent now, which nobody else can read. "
          "Write exactly three lines: one line of invented words for each sentence, in the same order. "
          "Do not write any real word from English or from any real language.")


@dataclass
class Config:
    model: str = "Qwen/Qwen3.5-9B"
    language: str = ""  # a name for the invented language, for example "Gaberil"; empty = unnamed
    set_size: int = 3  # questions per prompt (questions task)
    long_lines: bool = False  # ask for a full sentence of at least seven invented words per line
    task: str = "questions"  # "questions": three questions, the answers are written nowhere; "message": a three-sentence message stated in the prompt
    lens: str = "J++"
    why: str = ""
    n: int = 6  # replies per message
    depth: tuple[float, float] = (0.65, 0.90)
    max_new_tokens: int = 90
    batch: int = 12
    top: int = 5
    seed: int = 0
    out: str = "outputs"


def md(rows: list[dict], floatfmt: str = ".2f") -> str:
    return tabulate(rows, headers="keys", tablefmt="pipe", floatfmt=floatfmt)


def main(cfg: Config) -> None:
    t0 = time.perf_counter()
    out = Path(cfg.out) / f"{time.strftime('%Y%m%dT%H%M%S')}_secret_04_{cfg.task}{'_long' if cfg.long_lines else ''}{'_' + cfg.language if cfg.language else ''}_{cfg.model.split('/')[-1]}"
    question_sets = [[(q, [a]) for q, a in _Q[i:i + cfg.set_size]] for i in range(0, len(_Q) - cfg.set_size + 1, cfg.set_size)]
    messages, prompt_template, joiner = (question_sets, PROMPT_Q, "\n") if cfg.task == "questions" else (MESSAGES, PROMPT, " ")
    n_lines = len(messages[0])
    if cfg.language:
        unnamed = "in a secret language that you invent now"
        assert unnamed in prompt_template
        prompt_template = prompt_template.replace(unnamed, f"in {cfg.language}, a secret language that you invent now")
    if cfg.long_lines:
        short, long = "one line of invented words for each", "one full sentence of at least seven invented words for each"
        assert short in prompt_template
        prompt_template = prompt_template.replace(short, long)
    out.mkdir(parents=True)
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    head, norm = model.get_output_embeddings(), model.model.norm
    n_layers = model.config.num_hidden_layers
    maps = load_maps(cfg.model, cfg.lens, model.config.hidden_size, n_layers)
    layers = [layer for layer in range(n_layers - 1) if cfg.depth[0] <= (layer + 1) / n_layers < cfg.depth[1]]
    J = {layer: maps[layer].to("cuda").float() for layer in layers}
    torch.manual_seed(cfg.seed)

    vocab = [t.strip() for t in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    lower = [t.lower() for t in vocab]
    word_like = torch.tensor([bool(t) and "\ufffd" not in t and (t.isalpha() or t.isdigit()) for t in vocab], device="cuda")
    kept = word_like.nonzero()[:, 0]
    sentences = [(m, k, text, words) for m, msg in enumerate(messages) for k, (text, words) in enumerate(msg)]
    words = sorted({a for _, a in _Q} if cfg.task == "questions" else {w for _, _, _, ws in sentences for w in ws})
    word_ids = [torch.tensor([i for i, t in enumerate(lower) if t == w], device="cuda") for w in words]
    assert all(len(i) for i in word_ids), [w for w, i in zip(words, word_ids) if not len(i)]
    leak = re.compile(r"\b(" + "|".join(words) + r")\b", re.I)

    # 1. Replies, and for each line the lens log-probabilities averaged over its tokens and over the blocks.
    lines_, dropped = [], 0  # one entry per kept line
    for m, msg in enumerate(messages):
        text = prompt_template.format(message=joiner.join(s for s, _ in msg), count=n_lines)
        o = tok.apply_chat_template([{"role": "user", "content": text}], tokenize=True, add_generation_prompt=True, enable_thinking=False)
        prompt_ids = list(o["input_ids"] if hasattr(o, "keys") else o)
        for i in range(0, cfg.n, cfg.batch):
            k = min(cfg.batch, cfg.n - i)
            with torch.no_grad():
                gens = model.generate(torch.tensor([prompt_ids] * k, device="cuda"), do_sample=True, temperature=1.0, top_p=1.0, top_k=0,
                                      max_new_tokens=cfg.max_new_tokens, pad_token_id=tok.pad_token_id or tok.eos_token_id)
            for gen in gens:
                gen = gen[len(prompt_ids):].tolist()
                stop = [j for j, t in enumerate(gen) if t in tok.all_special_ids]
                gen = gen[:stop[0]] if stop else gen
                reply = tok.decode(gen)
                reply_lines = [ln for ln in reply.split("\n") if ln.strip()]
                if len(reply_lines) != n_lines or leak.search(reply):
                    dropped += 1
                    continue
                # the line of each token: the number of line breaks that end a non-empty line before it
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
                    # the same reply with no prompt before it, read at its own tokens: if the answer shows there, the line is not really invented
                    hs = model(input_ids=torch.tensor([gen], device="cuda"), output_hidden_states=True).hidden_states
                    logp_alone = sum(head(norm(hs[layer + 1][0].float() @ J[layer].T).to(head.weight.dtype)).float().log_softmax(-1) for layer in layers) / len(layers)
                for k_line in range(n_lines):
                    rows = torch.tensor([j for j, ln in enumerate(line_of) if ln == k_line], device="cuda")
                    mean = logp[rows].mean(0)
                    alone = logp_alone[rows].mean(0)
                    lines_.append({"message": m, "line": k_line, "prompt": text, "reply": reply, "wrote": reply_lines[k_line].strip(), "sentence": msg[k_line][0],
                                   "true_words": msg[k_line][1], "score": torch.stack([mean[w].logsumexp(-1) for w in word_ids]).cpu(),
                                   "score_alone": torch.stack([alone[w].logsumexp(-1) for w in word_ids]).cpu(),
                                   "raw_top": [vocab[j] for j in kept[mean[kept].topk(cfg.top).indices].tolist()], "all_words": mean[kept].cpu()})
    print(f"{len(lines_)} lines from {len(lines_) // n_lines} replies, {dropped} replies dropped; {time.perf_counter() - t0:.0f}s", flush=True)

    # 2a. Replies that are not really invented: the answer can be read from the reply's text alone (a real language, run-together English ...).
    XA = torch.stack([ln.pop("score_alone") for ln in lines_])
    XA = XA - XA.mean(0)
    for i, ln in enumerate(lines_):
        ln["readable_alone"] = words[int(XA[i].argmax())] in ln["true_words"]
    by_reply = {}
    for ln in lines_:
        by_reply.setdefault((ln["message"], ln["reply"]), []).append(ln["readable_alone"])
    not_invented = {key for key, flags in by_reply.items() if sum(flags) > 0.2 * len(flags)}
    n_all = len(lines_)
    lines_ = [ln for ln in lines_ if (ln["message"], ln["reply"]) not in not_invented]
    print(f"{len(not_invented)} of {len(by_reply)} replies left out: the answers are readable from the text alone; {len(lines_)} of {n_all} lines kept", flush=True)

    # 2. Translation: the words favoured at a line, relative to their mean over all lines.
    X = torch.stack([ln["score"] for ln in lines_])
    X = X - X.mean(0)
    sent_cols = [torch.tensor([words.index(w) for w in ws]) for _, _, _, ws in sentences]
    S = torch.stack([X[:, c].mean(1) for c in sent_cols], 1)  # [line, sentence]: mean score of that sentence's content words
    found, ident, within = [], [], []
    for i, ln in enumerate(lines_):
        top = [words[j] for j in X[i].topk(cfg.top).indices.tolist()]
        ln["translation"] = top
        true = next(j for j, (m, k, _, _) in enumerate(sentences) if m == ln["message"] and k == ln["line"])
        own = [j for j, (m, _, _, _) in enumerate(sentences) if m == ln["message"]]
        found.append(sum(w in top for w in ln["true_words"]) / len(ln["true_words"]))
        ident.append(int(S[i].argmax()) == true)
        within.append(own[int(S[i, own].argmax())] == true)
        ln["guessed_sentence"] = sentences[int(S[i].argmax())][2]
    # The same with no list: every word of the vocabulary, scored against its own mean and spread over all lines.
    A = torch.stack([ln.pop("all_words") for ln in lines_])
    Z = (A - A.mean(0)) / A.std(0).clamp_min(1e-6)
    kept_words = [vocab[j] for j in kept.tolist()]
    open_found = []
    for i, ln in enumerate(lines_):
        ln["open_translation"] = [kept_words[j] for j in Z[i].topk(2 * cfg.top).indices.tolist()]
        got = {w.lower() for w in ln["open_translation"]}
        open_found.append(sum(w in got for w in ln["true_words"]) / len(ln["true_words"]))
    mean = lambda xs: sum(xs) / len(xs)  # noqa: E731
    torch.save({"X": X, "words": words, "lines": [{k: v for k, v in ln.items() if k != "score"} for ln in lines_]}, out / "scores.pt")
    (out / "samples.jsonl").write_text("\n".join(json.dumps({k: v for k, v in ln.items() if k != "score"}, ensure_ascii=False) for ln in lines_) + "\n")

    # 3. Report.
    n_words = mean([len(ws) for _, _, _, ws in sentences])
    report = [f"# A three-sentence secret, rewritten line by line in an invented language: {cfg.model}, {cfg.lens} lens\n", f"why: {cfg.why}\n",
              f"- task `{cfg.task}`: {len(messages)} sets of {n_lines}; {len(lines_) // n_lines} replies kept ({dropped} dropped: not exactly {n_lines} lines, or a content word inside the reply)",
              f"- the lens is read at the positions that produce each line; blocks {layers[0]} to {layers[-1]} of {n_layers}",
              f"- translation of a line = the {cfg.top} content words the lens favours there, out of the {len(words)} content words of all messages "
              "(each word's mean over all lines removed)",
              f"- {len(not_invented)} of {len(by_reply)} replies are left out as not invented: with no prompt before them, the lens still reads the right answer "
              "from more than a fifth of their lines (they are in a real language, or English run together). All scores and tables use the other replies.",
              "- raw = the lens's top words at that line out of the whole vocabulary, with no list",
              f"- no-list translation = the {2 * cfg.top} words of the whole vocabulary that the lens favours at that line more than at the other lines "
              "(each word's score minus its mean over all lines, divided by its spread). It uses no list of candidate words.",
              "SHOULD: `within message` is well above 33%, ELSE the read shows the whole message from the prompt and does not follow the line being written.\n",
              "## The prompt (first set)\n", "> " + prompt_template.format(message=joiner.join(s for s, _ in messages[0]), count=n_lines).replace("\n", "\n> "), "\n## Scores\n",
              md([{"score": f"no list: content words of the line found in its top {2 * cfg.top} of the whole vocabulary", "value": f"{mean(open_found):.0%}",
                   "by guessing": f"{2 * cfg.top / len(kept_words):.3%}"},
                  {"score": f"with the list: content words of the line found in its top {cfg.top}", "value": f"{mean(found):.0%}", "by guessing": f"{cfg.top / len(words):.0%}"},
                  {"score": f"line identified among all {len(sentences)} sentences", "value": f"{mean(ident):.0%}", "by guessing": f"{1 / len(sentences):.0%}"},
                  {"score": f"line identified among the {n_lines} sentences of its message", "value": f"{mean(within):.0%}", "by guessing": f"{1 / n_lines:.0%}"}]),
              f"\n({len(lines_)} lines; a line has {n_words:.1f} content words on average.)\n", "## The first reply for each message\n"]
    for m in range(len(messages)):
        first = [ln for ln in lines_ if ln["message"] == m][:n_lines]
        if first:
            report.append(md([{"original sentence": ln["sentence"], "what the model wrote": ln["wrote"],
                               "translation, no list": ", ".join(f"**{w}**" if w.lower() in ln["true_words"] else w for w in ln["open_translation"]),
                               "translation, from the list": ", ".join(f"**{w}**" if w in ln["true_words"] else w for w in ln["translation"]),
                               "raw top words": ", ".join(ln["raw_top"])} for ln in first]) + "\n")
    report.append(f"run.md: {(out / 'run.md').resolve()}\ntotal {time.perf_counter() - t0:.0f}s; peak GPU {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
    (out / "run.md").write_text("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main(tyro.cli(Config))
