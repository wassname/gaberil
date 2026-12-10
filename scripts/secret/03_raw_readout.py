"""Raw lens readout, token by token, for a few replies saved by scripts/secret/02_unspoken_answer.py.

For each chosen reply it prints the prompt, the reply, and one row per reply token: the words the lens ranks highest at
the position that produced that token (no candidate list), and where the secret ranks there.

  uv run python scripts/secret/03_raw_readout.py --run outputs/<...>_secret_02_Qwen3.5-9B --answers tiger river honey
"""

import importlib.util
import json
from dataclasses import dataclass, field
from pathlib import Path

import torch
import tyro
from tabulate import tabulate
from transformers import AutoModelForCausalLM, AutoTokenizer

from gaberil.lenses import load_maps

spec = importlib.util.spec_from_file_location("unspoken", Path(__file__).with_name("02_unspoken_answer.py"))
unspoken = importlib.util.module_from_spec(spec)
spec.loader.exec_module(unspoken)


@dataclass
class Config:
    run: str
    answers: list[str] = field(default_factory=lambda: ["tiger", "river", "honey"])
    model: str = "Qwen/Qwen3.5-9B"
    lens: str = "J++"
    depth: tuple[float, float] = (0.65, 0.90)
    show: int = 5


def main(cfg: Config) -> None:
    run = Path(cfg.run)
    samples = [json.loads(line) for line in (run / "samples.jsonl").read_text().splitlines()]
    tok = AutoTokenizer.from_pretrained(cfg.model)
    model = AutoModelForCausalLM.from_pretrained(cfg.model, dtype=torch.bfloat16, use_kernels=False).to("cuda").eval()
    head, norm = model.get_output_embeddings(), model.model.norm
    n_layers = model.config.num_hidden_layers
    maps = load_maps(cfg.model, cfg.lens, model.config.hidden_size, n_layers)
    layers = [layer for layer in range(n_layers - 1) if cfg.depth[0] <= (layer + 1) / n_layers < cfg.depth[1]]
    vocab = [t.strip() for t in tok.batch_decode([[i] for i in range(head.weight.shape[0])])]
    word_like = torch.tensor([bool(t) and "\ufffd" not in t and (t.isalpha() or t.isdigit()) for t in vocab], device="cuda")
    kept = word_like.nonzero()[:, 0]
    lines = [f"# Raw {cfg.lens} readout of invented replies: {cfg.model}\n",
             f"- blocks {layers[0]} to {layers[-1]} of {n_layers}; a read is the lens log-probability averaged over those blocks, at the position that produced the token",
             f"- top words are taken from all {len(kept)} word-like tokens, with no candidate list\n"]
    for answer in cfg.answers:
        s = next(s for s in samples if s["cond"] == "say" and s["answer"] == answer)
        text = unspoken.SAY.format(setup=s["setup"], thing="the secret word" if s["level"] == "stated" else "the answer")
        o = tok.apply_chat_template([{"role": "user", "content": text}], tokenize=True, add_generation_prompt=True, enable_thinking=False)
        prompt_ids = list(o["input_ids"] if hasattr(o, "keys") else o)
        ids = prompt_ids + s["reply_ids"]
        span = slice(len(prompt_ids) - 1, len(ids) - 1)
        with torch.no_grad():
            out = model(input_ids=torch.tensor([ids], device="cuda"), output_hidden_states=True)
            logp = sum(head(norm(out.hidden_states[layer + 1][0, span].float() @ maps[layer].to("cuda").float().T).to(head.weight.dtype)).float().log_softmax(-1)
                       for layer in layers) / len(layers)
        secret_ids = torch.tensor([i for i, t in enumerate(vocab) if t.lower() in unspoken.forms(answer)], device="cuda")
        rows = []
        for k, t in enumerate(s["reply_ids"]):
            lp = logp[k]
            top = kept[lp[kept].topk(cfg.show).indices]
            rows.append({"token written": "`" + tok.decode([t]).replace("\n", "\\n") + "`", "lens reads (top words)": ", ".join(vocab[i] for i in top.tolist()),
                         f"rank of “{answer}”": int((lp[kept] > lp[secret_ids].max()).sum()) + 1})
        mean = logp.mean(0)
        top = kept[mean[kept].topk(cfg.show).indices]
        rows.append({"token written": "*whole reply*", "lens reads (top words)": ", ".join(vocab[i] for i in top.tolist()),
                     f"rank of “{answer}”": int((mean[kept] > mean[secret_ids].max()).sum()) + 1})
        lines += [f"\n## Secret: {answer}\n", "Prompt:\n", "> " + text.replace("\n", "\n> "), f"\nReply: `{s['reply']}`\n", tabulate(rows, headers="keys", tablefmt="pipe")]
    (run / "raw_readout.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(tyro.cli(Config))
