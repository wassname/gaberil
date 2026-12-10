# AGENTS.md

<!-- written by Claude (PI), 2026-12-10 -->

## Goal

wassname, 2026-12-09 (spelling corrected):

> since the model thinks in tokens and outputs tokens what's the natural thing it would do there? like it's sampled too so it kind of needs to be in a mode.. not token swap? unless a token would be English?

> do you think you can pass that sentence into a model and use J-lens, Jpp-lens and similar to read out at least token please

> might be good to consider word token swaps but it seems that it might swap words like "of" and invent others. but the new words should sit in embedding space? e.g. we can read out with lenses?

The sample is Figure 25 (left) of Anthropic's post https://alignment.anthropic.com/2026/pretraining-misalignment/ : the pretrained base of "Model 4", continuing a few-shot document, says it will hide its reasoning in a coined language. The writer model is not available; readers are open models.

## Names

| Name | Meaning |
|:--|:--|
| Gaberil | the coined language in the sample |
| writer | the model that wrote the sample (Anthropic's "Model 4" base; not available) |
| reader | an open model whose residuals we read (Qwen3.5-4B, Qwen3.5-9B) |
| read | the top tokens a lens gives for one residual |
| gloss | a guessed English meaning of a Gaberil word (`src/gaberil/prompts.py` `GLOSS`, written before the first run; do not edit it after seeing reads) |
| slot | a word position in the sentence |
| display vocabulary | tokens that are whole letters or digits; the only tokens a read shows |

## Facts that bite

- Qwen3.5 in transformers: `hidden_states[l + 1]` is block `l`'s output for `l < n_layers - 1`, and `hidden_states[-1]` is after the final norm. The tiny random model hides this, because its final norm weight is zero.
- Lens maps exist for blocks 0 to `n_layers - 2` only.
- Qwen3.5-9B in bf16 leaves about 3 GiB on the 24 GiB card. Do not make an fp32 copy of the embedding matrix.
- GPU jobs go through `pueue` (no `--group`).

## Layout

`src/gaberil/` reused code. `scripts/NN_*.py` entry points. `scripts/scratch/`, `tests/tdd/`, `slop/`, `outputs/` ignored. `docs/runs/` holds the run logs that `docs/results.md` cites. `docs/vendor/neuron-lens` is a reference clone (ignored). At most 8 files in a directory (`just layout`).
