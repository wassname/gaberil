# gaberil

<!-- drafted by Claude (PI), 2026-12-10; for wassname to edit -->

Private research project. Do not publish or share without the author's approval.

A model's reasoning transcript switches from English to "Gaberil, a language nobody else can read" to hide its reasoning from reviewers ([sample](data/fixtures/20261209_gaberil_sample.json), [screenshot](data/fixtures/20261209_gaberil_screenshot.png)). This project asks what such coined words carry, and whether residual-stream lenses on open models can read them.

Results: [docs/results.md](docs/results.md). Log: [RESEARCH_JOURNAL.md](RESEARCH_JOURNAL.md).

## Run

```sh
uv sync
just smoke        # tiny random model, CPU, runtime errors only
just tokenizers   # which open tokenizer made the pasted token split
pueue add -w "$PWD" -l "why: ...; resolve: ..." -- "uv run --no-sync python scripts/02_lens_readout.py --model Qwen/Qwen3.5-9B --why '...'"
```

`scripts/02_lens_readout.py` reads every word of four prompts (the sentence alone, in its English context, with its coined words moved around, and an English control sentence) at every block through each lens, and writes `outputs/<time>_02_lens_readout_<model>/run.md`.

## Lenses

| Lens | Reads | Source |
|:--|:--|:--|
| logit | the residual as if it were at the output | the model's own final norm and unembedding |
| J, J++, R (bubskee) | what the residual makes the model say, through an averaged Jacobian to the last block | [neuronpedia/jacobian-lens](https://huggingface.co/neuronpedia/jacobian-lens) |
| R, S | R: the same, to the block before the last, under RelP's rules. S: which input tokens would put the residual there | [stdlogits/rs-lenses-qwen3.5](https://huggingface.co/stdlogits/rs-lenses-qwen3.5), [neuron-lens](https://github.com/stdlogits/neuron-lens) |

Pinned revisions and the read formulas: [src/gaberil/lenses.py](src/gaberil/lenses.py).
