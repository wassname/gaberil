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
