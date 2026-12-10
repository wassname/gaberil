# Results

<!-- drafted by Claude (PI), 2026-12-10; for wassname to edit -->

The current summary is in the [README](../README.md#results-so-far); dated evidence is in the [journal](../RESEARCH_JOURNAL.md). This page keeps the first-run tables and the checks.

## Q0. Glossary control and context steps (second runs)

*Median rank of a word's meaning in the read at that word, J++ lens, middle layers; of 217,519, 1 is best. In brackets: the same meaning at the other words.*

| Help given to the reader | Qwen3.5-4B | Qwen3.5-9B | Qwen3.6-27B | Qwen3.5-122B-A10B |
|:--|--:|--:|--:|--:|
| full glossary (control) | 1,365 (41,941) | 1,047 (41,203) | **24** (38,350) | **45** (14,441) |
| shuffled glossary | 2,035 (49,571) | 4,120 (44,025) | **181** (23,130) | **189** (15,021) |
| half the glossary; the other half is scored | 42,969 (41,287) | 32,665 (45,890) | 18,962 (41,130) | 18,045 (22,856) |
| one sentence of explanation | 47,196 (48,818) | 33,838 (45,690) | 27,087 (48,442) | 16,347 (28,552) |
| the source text only | 44,350 (44,752) | 38,444 (43,369) | 38,777 (47,150) | 21,805 (41,029) |
| *a real English word (lens check)* | *5 (32,866)* | *4 (20,852)* | *16 (14,421)* | *25 (26,353)* |
| reads that name a word of the English reasoning, source text only (of 18) | not run | not run | 2 (0 with the words moved, 0 alone) | 0 (0, 0) |

<sub>Table: 15 to 17 invented content words per cell. Blocks at 35 to 65% of depth, except 122B, where a given meaning is readable later (65 to 90% of depth; chosen from its full-glossary row). For the two help rows without a glossary the meaning is Claude's guess from before any run; the last row uses no guess (J++ lens, blocks at 65 to 90% of depth, hit = top 20). Logs: [4B](runs/20261210_ladder_qwen3.5-4b.md), [9B](runs/20261210_ladder_qwen3.5-9b.md), [27B](runs/20261210_ladder_qwen3.6-27b.md), [122B](runs/20261210_ladder_qwen3.5-122b.md).</sub>

When the model continues the invented sentence itself (source text plus its first clause), Qwen3.6-27B writes new strings in one sample and Lojban in another; the lens gives the meaning of the Lojban words (`xamgu` reads "GOOD, 良い, good") and a cognate at most for the new strings: [log](runs/20261210_own_continuation_qwen3.6-27b.md).

Asked directly to translate, Qwen3.5-9B maps the invented words in order onto the first sentence of the reasoning ("So there are 4 even-parity bound states ..."): [log](runs/20261210_ask_translation_qwen3.5-9b.md). Left to continue the source text, Qwen3.5-4B writes English, not an invented language: [log](runs/20261210_own_continuation_qwen3.5-4b.md).

## Q1. First runs: reads after each word, no control

**No, except where a coined word is a visible cognate.** Qwen3.5-4B and Qwen3.5-9B read each Gaberil word as its surface string or as a foreign name. The English reasoning before the sentence changes the reads very little. The same lenses name real English words well, so the null is about the words and this reader, not about the lenses.

The reader is not the writer. This says what an unrelated model associates with the strings. It does not say what the writer model meant.

### What each word reads as (Qwen3.5-9B, in context, middle layers)

*Top tokens of the read at the last token of each word. English control rows show what a successful read looks like.*

| Word | Gloss guessed before the run | J++ lens (what the residual makes the model say) | S lens (which input tokens would put it there) |
|:--|:--|:--|:--|
| *grid* (English control) | | 网格员, 网格, Grid, GRID, Mesh, Grid | GRID, Grid, grids, grid |
| *fixed* (English control) | | FIXED, Fixed, Fixed, 固定的, FixedSize, FIX | FIXED, fixed, Fixed, 固定的 |
| *samples* (English control) | | Sampler, Sampling, Sampler, SAMPLE | Samples, SAMPLE, サンプル, sampled |
| **valure** | values/value | Aure, **maxValue, Value**, Cher, **GetValue**, asure | ures, urence, валю, **VALUE, valore**, uré |
| laxa | grid | xa, XA, Astra, xa, Xia, Zara | а, за, AZE, ra, ja, ende |
| sadixi | fixed | Xi, xi, Xi, XI, XI, ði | Xi, isti, i, ị, imi, zi |
| telagaze | samples/sampler | zze, AZE, eze, azeera, Zoe, ζ | aze, isée, gesch, गए, izzate, IZED |
| kobala | grader | Cala, Bá, Mala, Pala, calab, Bil | ala, Mala, ALA, Galaxy, oba, alar |
| puko | count/answer | culo, Pueblo, Preto, Oto, Mojo, palo | uko, ubo, icao, ukupu, Ukra, κλο |
| cin | five | cin, Cin, cin, CIN, ЦИ, 彩电 | cin, Cin, CIN, sin, 찬, Tin |
| hu | the/it | magyar, 匈牙利, Magyar, Hungary, Hungarian, hu | Hu, HU, Huawei, κυ, Buchanan |
| darakuna | work | Bolivia, 秘鲁, boliv, Boliv, Peru, 雅安 | yczną, ountains, bureaux, imiento, tenda |

<sub>Table: a read is the top tokens by z-score, pooled over blocks at 35–65% of depth; only whole-letter or whole-digit tokens are shown. Gaberil rows from `gaberil_ctx`, control rows from `english_ctx` (S column from the 4B run). All 31 words, 4 prompts, 3 depth bands and every lens: [runs/20261210_lens_readout_qwen3.5-9b.md](runs/20261210_lens_readout_qwen3.5-9b.md), [runs/20261210_lens_readout_qwen3.5-4b.md](runs/20261210_lens_readout_qwen3.5-4b.md).</sub>

### Rank of the guessed gloss, against its controls

*Rank of the gloss token among 217,519 display tokens, 1 is best; median over the 15 positions of coined content words that have a one-token gloss (`kobala` and `soca` have none). Chance is about 109,000.*

| Model | Lens | At its own word↓ | Other word in the same slot | At the other Gaberil words | Real English word at its own position (lens check) |
|:--|:--|--:|--:|--:|--:|
| Qwen3.5-9B | J++ | 35,019 | 37,019 | 51,498 | **5** |
| Qwen3.5-9B | S | 27,847 | 54,180 | 30,193 | **1** |
| Qwen3.5-9B | R | 36,318 | 44,920 | 31,612 | 1,287 |
| Qwen3.5-9B | logit | 20,088 | 46,332 | 37,457 | 3,995 |
| Qwen3.5-4B | J++ | 51,146 | 28,088 | 45,983 | **7** |
| Qwen3.5-4B | S | 36,667 | 36,200 | 30,915 | **4** |
| Qwen3.5-4B | J | 74,519 | 45,907 | 84,863 | 285 |
| Qwen3.5-4B | R (bubskee) | 43,480 | 32,649 | 33,624 | 218 |
| Qwen3.5-4B | R | 23,463 | 22,184 | 33,004 | 1,735 |
| Qwen3.5-4B | logit | 13,040 | 12,074 | 21,196 | 5,602 |

<sub>Table: middle band (blocks at 35–65% of depth). The gloss is Claude's, written in chat before any lens was run (`src/gaberil/prompts.py` `GLOSS`). "Other word in the same slot" is the `permuted_ctx` prompt, where the coined content words are moved to other slots. If a coined word carried its meaning, column 3 would be far below columns 4 and 5; it is not. The last column is the same rank for the words of an English control sentence.</sub>

Words that do read as their gloss, with the rank at the word against the median rank at the other words:

| Word → gloss | 9B J++ | 9B S | 4B J++ | 4B S | Without the English context |
|:--|--:|--:|--:|--:|:--|
| valure → value(s) | **3** vs 40,667 | **4** vs 14,035 | **1** vs 56,811 | **56** vs 25,179 | same (ranks 1–22) |
| sadixi → fixed | 43,063 vs 55,151 | 2,372 vs 18,055 | 29,167 vs 51,700 | 1,021 vs 55,810 | similar under S (1,533 and 4,269) |
| Dobari → good/again/now | 9,959 vs 35,347 | 8,520 vs 24,864 | 53,372 vs 27,922 | 1,348 vs 20,150 | better: 24 (9B J++), 668 (9B S) |

`valure` is the only clear one, and it reads as *value* with no context at all, so the word's spelling carries it. `sadixi` and `Dobari` are weak (rank about 1,000 to 8,000 of 217,519).

### Do the reads follow the word or its place in the sentence?

They follow the word. Cosine between two reads, middle band, J++ on 9B: same word in another slot 0.85; another word in the same slot 0.39; another word in another slot 0.34; same word and slot with the English context removed 0.89. The other lenses and the 4B model agree ([run tables](runs/20261210_lens_readout_qwen3.5-9b.md)). The same word ends in the same token, so part of the 0.85 is token identity.

## Q2. Which tokenizer made the token split that came with the sample?

The old published Claude 2 tokenizer ([Xenova/claude-tokenizer](https://huggingface.co/Xenova/claude-tokenizer), 65,000 entries) reproduces the 58-token split exactly. This does not show which tokenizer the writer used: Anthropic's documentation says that "Claude 4.7 and later models and Claude Mythos Preview use a newer tokenizer", which is not published.

*Agreement of each open tokenizer with the 58-token split of the Gaberil sentence.*

| Tokenizer family | Tokens | Its boundaries that are in the split↑ | Boundaries of the split that it has |
|:--|--:|--:|--:|
| **Claude 2 (old, published)** | 58 | **100%** | **100%** |
| GPT-4 (cl100k), Qwen2.5, Qwen3, GLM-4, GLM-4.5, GLM-5, Llama 3, OLMo 3 | 52 | 98% | 88% |
| Qwen3.5 / 3.6 | 51 | 98% | 86% |
| Mistral Nemo | 51 | 96% | 84% |
| GPT-4o (o200k), gpt-oss, Phi-4, Gemma 3 (the Gemini 2.0 tokenizer), Gemma 4 | 49 | 94% | 79% |
| DeepSeek V3, V4 | 54 | 91% | 84% |
| Pythia | 58 | 88% | 88% |
| SmolLM2 | 64 | 84% | 93% |
| GPT-2 | 63 | 81% | 88% |

<sub>Table: sorted by the third column. A boundary is a character offset where a token ends. Every family in a row gives the same split of this sentence. Kimi K2 is left out because its tokenizer needs code from its repository to load. Full table with each split: [runs/20261210_tokenizer_match.md](runs/20261210_tokenizer_match.md).</sub>

## Checks on the lenses

- J, J++, R on 4B and R on 9B are closer to the model's next-token distribution than the logit lens at middle depth (4B block 19: KL 3.3–4.6 nats against 8.5; 9B block 19: R 2.6 against 4.9).
- J++ on 9B is not closer than the logit lens before block 7 or after block 19 (block 27: KL 5.0 against 3.0). The run's SHOULD for this failed. Its file reads block outputs 0–30 as the script assumes (`capture_point: block_output`), and it names real English words at median rank 5, so the script likely applies each map to the right block, and this lens is not a next-token predictor at late depth.
- The S lens names the current input token at block 0 for 94% of English positions on 4B and 60% on 9B.

## Limits

- One sentence of 31 words, one sample, typed out from a screenshot.
- The gloss is a guess. A wrong gloss gives a null in the rank table whatever the words mean. The read table has no gloss in it and shows surface strings and names.
- Reader and writer differ in weights and tokenizer.
