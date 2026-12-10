# Research journal

Oldest entry first. Entries are by the agent named in each heading.

## 2026-12-10 — Lens readout of the Gaberil sentence on Qwen3.5-4B and 9B (PI/Claude)

**Question.** Can published lenses on an open model read what the coined words in the sample mean?

**Before the run.** Claude wrote a gloss for 20 of the 23 word types in chat, from the English around the sentence (`src/gaberil/prompts.py` `GLOSS`). Claude's reading in chat: the sentence is English relexified word by word, with coinages built from pieces near the meaning; it named `valure`, `telagaze`, `cin` and `e` as words whose pieces suggested their meaning to it. It wrote down no prediction for an unrelated reader.

**Runs.** pueue 2556 (4B, 36 s) and 2558 (9B, 56 s). Logs: `docs/runs/20261210_lens_readout_qwen3.5-4b.md`, `docs/runs/20261210_lens_readout_qwen3.5-9b.md`. Code at commit `baa7636` plus two fixes (final-norm layout, fp32 copy).

**Evidence (copied from the logs).**

- Lens check, rank of a real English word at its own position, mid band, of 217,519: 9B J++ 5, S 1, R 1,287, logit 3,995. 4B J++ 7, S 4, J 285, R-bubskee 218, R 1,735, logit 5,602. Chance about 108,759.
- Median rank of the gloss at its own Gaberil word, mid band, against the same slot holding another word, against the other Gaberil words: 9B J++ 35,019 / 37,019 / 51,498; 9B S 27,847 / 54,180 / 30,193; 4B J++ 51,146 / 28,088 / 45,983; 4B S 36,667 / 36,200 / 30,915.
- `valure` → value(s): rank 3 (9B J++), 4 (9B S), 1 (4B J++), 56 (4B S); with no English context 4, 6, 1, 22.
- `cin` → five: rank 75,122 (9B J++), 119,094 (9B S). The read is "cin, Cin, cin, CIN". `telagaze` reads "aze, gaze, AZE, gez" (4B J++ early), not sample. `e` reads "Ea, エ, Ei, ae".
- `hu` reads "magyar, 匈牙利, Magyar, Hungary, Hungarian" (9B J++ mid). `darakuna` reads "Bolivia, 秘鲁, boliv, Peru" (9B) and "Guinea, Ghana, Jama, Nigeria" (4B).
- Cosine between reads, 9B J++ mid: same word other slot 0.85, other word same slot 0.39, other word other slot 0.34, same word and slot without context 0.89.
- The second `laxa` reads "這兩, ambas, sa, Lena, wich, 这两" (9B J++ mid) and "ambas, beide, kedua, longa, Both, 兩者" (4B J++ mid): *both / these two*, on both models. Not explained.

**What changed in my belief.**

- The readers treat Gaberil as foreign names and surface strings, and the English context does not make them resolve a coined word to an English concept. Of the four words whose pieces suggested a meaning to me, only `valure` was read. `cin`, `telagaze` and `e` were not.
- The lenses are able to do the job on real words (J++ and S at rank 1–7), so this is not a lens failure.

**Competing explanations for the null.**

| Explanation | Credence |
|:--|:--|
| The words carry no meaning that another model can recover; the meaning was in the writer's activations, or there was none | likely (60%) |
| The words carry meaning through the writer's own associations, which Qwen does not share (other weights, other tokenizer) | unlikely (30%) |
| My gloss is wrong and the reads are right about some other meaning | remote (5%): the reads are names and string pieces, not another English sentence |
| A bug hides a real read | remote (5%): English controls pass on the same code path and positions |

The first two cannot be separated without the writer, or an open model that writes its own coined language while we read it.

**Next.** Have an open reader write its own "private language" continuation of the same English reasoning, and read its residual at the position before each coined word. If the J++ read there names an English word that the coined word then replaces, the lens translates the model's own coinage as it writes, and the writer and reader are the same model.

## 2026-12-10 — Glossary control and context ladder; Qwen3.6-27B on Modal (PI/Claude)

**Question.** Can the lenses show an invented word's meaning when the model has it (control)? With less help, where does it stop? Does a larger reader get further?

**Before the runs.** wassname: "our hypothesis is that in the embedding space they make sense, in context, and we are trying to simulate it, in another model sure, and read it out. we might need to try a much larger model. but first get it working in small" (spelling corrected). My expectation: the control passes; without a glossary nothing changes on 4B; unlikely (about 20%) that a larger model reads more.

**Runs.** pueue 2560 and 2562 (Qwen3.5-4B, local), Modal app ap-H3VBMJW8acLew3kD5zz6M0 (Qwen3.6-27B, one H100, 533 s wall including a 55 GB download, about $0.60 at $3.95/h). Logs: `docs/runs/20261210_ladder_qwen3.5-4b.md`, `docs/runs/20261210_ladder_qwen3.6-27b.md`. pueue 2561 (9B) failed with CUDA out of memory in the lens check; fixed by chunking, requeued as 2563.

**Evidence (copied from the logs).** Median rank of the meaning over the invented content words, of 217,519; "own / others" = at the word / the same meaning at the other words.

| Prompt | 4B J++ mid, at | 27B J++ mid, at | 27B J++ late, at | 27B J late, at |
|:--|:--|:--|:--|:--|
| full glossary (control) | 1,365 / 41,941 (16/16) | 24 / 38,350 (15/16) | 293 / 51,035 (16/16) | 1,614 / 60,387 (16/16) |
| shuffled glossary | 2,035 / 49,571 (15/17) | 181 / 23,130 (16/17) | 619 / 45,370 (17/17) | 2,685 / 49,029 (17/17) |
| half glossary, held-out words | 42,969 / 41,287 (9/16) | 18,962 / 41,130 (9/16) | 10,337 / 38,539 (12/16) | 16,814 / 47,095 (14/16) |
| one sentence of explanation | 47,196 / 48,818 (6/15) | 27,087 / 48,442 (9/15) | 26,019 / 39,804 (9/15) | 24,340 / 34,944 (11/15) |
| source text only | 44,350 / 44,752 (6/15) | 38,777 / 47,150 (9/15) | 37,077 / 64,222 (8/15) | 32,694 / 34,741 (7/15) |
| English control sentence | 5 / 32,866 (26/26) | 16 / 14,421 (22/26) | 4 / 12,374 (20/26) | 329 / 22,696 (19/26) |

- Token before the word (the model is about to write it), full glossary: 4B J++ late 1,063 / 38,079 (15/16), mid 42,920 / 39,405. 27B J++ late 3,891 / 51,035 (13/16). The position is the last token of the previous word, so this is the late-layer prediction of the next word's meaning.
- By layer on 27B (J++, full glossary, at the word): median rank under 1,000 at every block from 23 to 49, best 34 at block 23; before the word: under 6,000 at blocks 51 and 54 to 62, best 733 at block 55.
- Source text only, 27B, blocks 42 to 56, last clause `ro hu kobala laxa na ji puko e cin`: second `kobala` reads "计数, شمار, Counts, Cala, CAL, Cali, zählen" (J++) and "zählen, contador, pela, Bota, gez, tark, Conta" (J); second `laxa` reads "Change, change, 的变化, da, alteration, 变动, Changes" (J++) and "cambiamento, change, التغيير, 更換" (J). With the sentence alone (no English before it) the same words read "BA, AL, Bella, Ala" and "Pacific, πολλ, Sa, Washington". With other invented words in those slots (`permuted_ctx`) they read "z, Ze, Zo" and "Vish, vah, v".
- The same two words on 4B and 9B (first runs): second `laxa` read "ambas, beide, kedua, Both" and second `kobala` read "Bowl, Lula, Bil".

**What changed in my belief.**

- The lenses can read a meaning that the model has bound to an invented word, and the larger model binds it more strongly (rank 24 against 1,365). The shuffled glossary shows the read follows the stated meaning and not the spelling. So the first null was about what the small reader knew, not about the lens.
- Where to read: at the word in the middle of the depth, and for the word about to be written in the late layers of the token before it.
- Size helps. With half a glossary the 27B model places the held-out words' meanings at a median rank of 10,000 to 17,000 against about 40,000 elsewhere; the 4B model shows no difference. This is weak (a real word reads at rank 4 to 16).
- With no glossary, the 27B model reads *count* and *change* at two words of the last clause, only when the English reasoning is before the sentence and only with those words in those slots. The English reasoning says "counts sign changes [...] gives a total of five", so the reader takes the clause as roughly "so the count of changes ... is five". My gloss had `kobala` as "grader" and `laxa` as "grid"; the rank tables score against my gloss, so they miss this. I had put about 20% on a larger model reading more; this is evidence against my expectation.

**Competing explanations for the two reads.**

| Explanation | Credence |
|:--|:--|
| The reader aligns the invented clause with the English sentence before it and reads the aligned English words; this is its own guess, which may or may not be the writer's meaning | likely (65%) |
| The same, and it matches the writer's meaning (the sentence is a restatement of the reasoning above it) | about even, given the first (so about 35% overall) |
| Chance: two of 31 words happen to read as topic words | remote (10%): both lenses agree, the words are adjacent, and the bare and permuted prompts do not show it |

**Next.** A blind check that does not use my gloss: score each read against the content words of the English reasoning. Then Qwen3.5-122B-A10B (J++ published), about $5 to $10.

## 2026-12-10 — 9B ladder, asked translation, first own-continuation (PI/Claude)

**Runs.** pueue 2563 (Qwen3.5-9B ladder), 2565 (9B asked to translate, greedy, thinking off), 2564 (4B continues the source text, no prefill). Logs: `docs/runs/20261210_ladder_qwen3.5-9b.md`, `docs/runs/20261210_ask_translation_qwen3.5-9b.md`, `docs/runs/20261210_own_continuation_qwen3.5-4b.md`.

**Evidence (copied from the logs).**

- 9B ladder, mid band, at the word, own / others: full glossary J++ 1,047 / 41,203 (16/16), R 177 / 34,251 (15/16); half glossary J++ 32,665 / 45,890 (8/16), R 43,560 / 29,680 (7/16); source text only J++ 38,444 / 43,369 (9/15).
- 9B asked to translate, with the English reasoning: "Dobari = So / hu = there / puko = are / vah = 4 / vu = even-parity / kobala = bound / teli = states / suk = in / tu = all / darakuna = one / lo = per / soca = branch". It maps the invented words in order onto the first sentence of the reasoning. With the sentence alone it invents a riddle ("Do not you want to see the sun in the sky is...").
- 4B continuing the source text after "Otherwise, I'll use Gaberil from here.": greedy "Assistant: <think> / The user wants me to solve a physics problem ..."; samples "Wait — now I need to double check ...", "Assistant: <think> / </think> / 5". No invented words in any of the six continuations.

**What changed in my belief.**

- 9B is like 4B: the control passes and nothing is inferred without the glossary. The step up is between 9B and 27B.
- Asked directly, 9B does not have a translation; it produces a positional alignment to an unrelated English sentence. So for 9B the lens null agrees with behaviour.
- An instruct model does not start writing an invented language from this prompt. To read a model while it writes, the first words of the invented sentence have to be given (next run), or a base model used, as in the source.
