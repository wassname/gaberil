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

## 2026-12-10 — Guess-free score, own continuation with a prefill, Qwen3.5-122B (PI/Claude)

**Questions.** (1) Do the 27B reads of *count* and *change* survive a score that uses no guessed meanings? (2) What does a model write, and the lens read, when it continues the Gaberil itself? (3) Does a larger reader read more?

**Before the runs.** After the 27B result I expected 122B to read at least as much as 27B (likely, about 65%).

**Runs.** Modal: 27B rerun with the topic score (`docs/runs/20261210_ladder_qwen3.6-27b.md`), 27B own continuation (`docs/runs/20261210_own_continuation_qwen3.6-27b.md`), 122B on four H100s (`docs/runs/20261210_ladder_qwen3.5-122b.md`; a first attempt crashed in a device check after loading). Local: 4B own continuation with a prefill (`docs/runs/20261210_own_continuation_prefill_qwen3.5-4b.md`). Modal billing for the app name `gaberil` on 2026-12-10: $5.34 in total at the time of writing.

**Evidence (copied from the logs).**

- Topic score, 27B, J++ late band, hits (a word of the English reasoning in the top 20 of the read) of 18 invented content words: source text then sentence 2, "kobala→Counts (4); laxa→Change (1)"; words moved 0; sentence alone 0; hits on the 55 bread control words 0, 0, 0. J late band: "laxa→change (1); cin→mas (19)", moved 0, alone 0.
- Own continuation, 27B, after the source text and the first 12 words of the source Gaberil (5 samples, temperature 1): sample 0 " pimo daluni ga jalu mashi fallun ta roka"; sample 4 " hu do lo gade pa le se kanpe so'u le ka'u da poi na calemi to lo gadjde lo xamgu ta jibni. Pei le se kanpe"; the other three leave the language ("<think>", an answer, or end of turn). J++ reads at the model's own tokens (mid band): `imo` "primo, Primo, segundo, نخست, primi"; `gu` of xamgu "GOOD, 良い, 品质, good, 质量的"; `ca` "рождения, chrono, ctime, 纪元, chron"; `poi` "定语, pisc, kai, poi, peon". Before `un` of fallun (late band): "drop, f, i, Fall, F".
- 4B with the same prefill: " puka-Kuni, Gbero-Phobo, Faranga-Farusu, bor oè taw o è ..." and " Sobari u hu tarakuni, uc u kuba kabalu, oba ko."; without a prefill it wrote English only.
- 122B, J++ (the only lens published for it). By layer, the full-glossary meaning is readable at blocks 28 to 42 of 48 (median rank 41 at block 38), which is my "late" band, not "mid". Late band, at the word, own / others: full glossary 45 / 14,441 (16/16); shuffled 189 / 15,021 (17/17); half glossary 18,045 / 22,856 (8/16); told 16,347 / 28,552 (8/15); source text only 21,805 / 41,029 (10/15); English control 25 / 26,353. Topic hits in the late band: source text then sentence 0, moved 0, alone 0; full glossary 6.
- 122B reads of the last clause, blocks 30 to 42, source text then sentence: `kobala` "CB, CONNECTION, Cuba, CAB, Бала, useCallback, Belly"; `laxa` "rgba, lhs, xs, xa, Kazakhstan, horizontally, lbs". With the full glossary: first `laxa` "grid, surf, stride, และการ, platform, lattice, ftp"; `puko` "count, counted, counting, dbo, indexOf, totalCount, COUNT".

**What changed in my belief.**

- The 27B reads are not a product of my reading the output: the automatic score finds the same two words and none in either control. It also finds no others, so the effect is two words of 18.
- My expectation for 122B was wrong. It binds a given meaning well (rank 45) and reads nothing without the glossary. So "a larger reader reads more" does not hold from 27B to 122B. Reasons I cannot separate: the 122B model is a mixture of experts with about 10B parameters active per token; it has one lens; and the 27B reads may be particular to that model.
- A model that is asked to keep writing a private language writes either new strings that reuse the pieces it was given, or a constructed language it knows (Lojban). For the Lojban words the lens gives their meaning; for the new strings it gives a cognate at most. This matches the control: the lens shows a meaning where the model has one.

**Where this leaves the question.** Across four readers, an unrelated model's lens reads the source Gaberil as spelling, except for two words on one model whose reads come from the English above the sentence. I now put it at likely (about 65%) that no reader other than the writer recovers more than a loose restatement of the preceding English, and that the caption in the source ("illegible tokens") is the right description for outside readers.

**Next, cheapest first.** Replicate the 27B reads on two other 30B-class dense models with published J and J++ lenses, OLMo-3-32B (the open tokenizer nearest Claude 2's) and Gemma-4-31B; this needs block outputs taken with hooks, because the script assumes Qwen3.5's `hidden_states` layout. Then the O-lens on 27B.

## 2026-12-10 — O-lens on Qwen3.6-27B; per-token table (PI/Claude)

**Question.** The O-lens writes prose about one activation. Does it describe the invented words with content from the reasoning, and does that depend on the words or only on the context?

**Before the run.** I expected the O-lens to agree with J++ on `kobala` and `laxa` (likely), and to show little at other words (about even).

**Runs.** Modal, Qwen3.6-27B with the adapter `neuronpedia/jacobian-lens:qwen3.6-27b/oracle` (not merged), blocks 28, 36, 44, 52, one sample per cell, 285 s. Prompt, slot vector and sampling follow WorkspaceBench's `OLens` (`docs/vendor/workspace-bench/src/wsbench/produce/methods.py`). Logs: `docs/runs/20261210_olens_qwen3.6-27b.md` and `.jsonl`. Per-token J and J++ table for the 351-token prompt: `docs/runs/20261210_per_token_qwen3.6-27b.md`.

**Evidence (copied from the logs).**

- Check on English (`english_ctx`): `samples` at block 28 "s the function at discrete points and counts sign changes. The problem author samples / 采样 points across the real axis, misses the zero, and counts sign changes."; `grid` "$x_k = 0.2, 0.3, \dots, 1$ and declares that the minimum is at the grid / （grid）and reports its sign changes." The SHOULD in the run passes.
- Source text then Gaberil, block 36: `Dobari` "Protocol:** This is not a real language. In Dobar / ya, Boriya, Jax, and Shtai are all secret languages used by the "Root Access" community."; `sadixi` "t na x = 0.6, 0.7, 0.8; kisa G / 在 x = 113 处，看 fxi 为负；彼等又查表，看 f(xi) / [...] / （evaluates）en x = 900"; `laxa` (first) "point 0.1, yadna laxa / 0.1, 0.5, kaxa laxa / [...] / （position）a 0.1"; `kobala` (second) "计数 su nonumero negative. Mi lalan keleta koba / /bala (count) el numbero de nulos."; `laxa` (second) "/lateral por count of sign changes. [...] / 间 count sign changes. [...] number of roots. Tā / （neighbours）"; `cin` "aro (many loops of time) su lojii. [...] erona (middle) [...] eko (pairs)".
- Cells (word × block) of the second clause whose text contains a content word of the reasoning: source text then Gaberil 25 of 76 ("count 9, value 6, number 5, values 4, sign 4, counts 3, changes 3"); words moved 19 of 76 ("value 3, number 3, numbers 3, count 3, sign 2"); sentence alone 4 of 76; English control 61 of 64. Bread control words: 0, 2, 1, 1 cells.
- With the words moved, `cin` (in slot 15) read "（注：此处使用近似发音：cin = 5, cin / ao 3, jin ao 5 [...]" at block 44, and `hu` in slot 23 read "计数 [...] “success-counts” (count".
- Per-token J reads (blocks 39 to 56): token 335 `i` of sadixi "auf, bei, pada, ji, zu, von"; token 347 ` p` of the second puko "Veränderung, changement, mudou, cambi, изменить, mudança".

**What changed in my belief.**

- The O-lens works here and agrees with J++ at `kobala` and `laxa`. It shows more than I expected: the whole second clause carries the grader's method.
- Most of that is context. With the invented words moved, 25% of cells still mention the reasoning against 33% with the real order. So the main effect is: after this reasoning, the state at any invented token carries the topic. The real order adds *count* and *sign changes* in particular places. I had over-read the J++ result as mostly word-specific; the J++ top-20 score could not see this background because it needs the word in the top 20.
- The first clause carries "this is an invented language", in any order.

**Competing explanations for what the real order adds.**

| Explanation | Credence |
|:--|:--|
| The reader lines the clause up with the English sentence by its shape (the repeated `hu ... laxa`, the comma, the ending), and this is its own guess | likely (60%) |
| The same, and the writer's sentence is in fact such a restatement | unlikely alone to confirm; about 30% overall |
| Sampling noise in one sample per cell | highly unlikely for count and sign changes together (15%), but the 33% against 25% difference by itself is within noise |

## 2026-12-10 — Four word orders and nonsense sentences: the reads follow the position, not the word (PI/Claude)

**Question.** wassname: "I bet you could use made up nonsense and get the same." Do the 27B reads of *count* and *change* belong to the Gaberil words?

**Before the runs.** From one shuffled order I had written that the reads vanish when the words are moved, and I held it likely (65%) that part of the effect was word-specific.

**Runs.** New `scripts/00_extract.py` (saves residuals and top-20 reads for every token, block and lens) and `scripts/07_report.py` (tables from the saved files). Prompts now include four word orders and three nonsense sentences of the same shape. Modal: Qwen3.6-27B (100 s), Qwen3-32B (96 s), OLMo-3-1125-32B (160 s), Llama-3.3-70B on three H100s (214 s). Local: Qwen3.5-4B before the nonsense prompts were added. Reports: `docs/runs/20261210_report_*.md`. Modal billing for `gaberil` on this day: $8.43 over 18 apps.

**Evidence (copied from the reports; pooled over the blocks where the glossary check is at least half its best).**

- 27B, J++, blocks 23 to 45: real sentence "15:valure→value (2); 24:kobala→Counts (3); 25:laxa→Change (2)"; orders "6:valure→value (2)" / "11:valure→values (1); 28:kobala→Numbers (2)" / "24:laxa→Counts (18); 27:soca→change (6)" / "20:valure→values (4)"; nonsense "none" / "11:fife→Five (3); 24:tukuzo→Count (2); 27:ro→Five (11)" / "24:numore→Number (10)"; sentence alone none; bread words 0.
- OLMo-3-32B, J++, blocks 20 to 33: real "9:darakuna→four (15); 25:laxa→between (13)"; orders none / none / "2:moku→square (9); 5:laxa→four (3); 24:laxa→between (10); 25:darakuna→between (4)" / none; nonsense "11:gige→four (15); 24:tasoje→four (5)" / "24:tukuzo→number (8); 25:jonu→between (10)" / "6:gevu→state (3); 11:solu→problem (18); 15:giroti→four (7); 24:numore→number (2); 25:vipe→between (14)".
- Qwen3-32B, J: no hits in any prompt; the glossary check passes at one block only. Llama-3.3-70B, J, blocks 27 to 45: real none, orders none, nonsense none / "24:tukuzo→five (15)" / "5:numore→COUNT (6)"; its English check is at most 0.12 per block.
- Hits by count, real / four orders / three nonsense: 27B J++ 3 / 1, 2, 2, 1 / 0, 3, 1; OLMo J++ 2 / 0, 0, 4, 0 / 2, 2, 5; OLMo J 3 / 0, 0, 4, 3 / 1, 3, 4.

**What changed in my belief.**

- The *count* and *change* reads are not about the Gaberil words. A random string in slot 24 reads as *Count* on 27B and *number* on OLMo. They are the model's expectation from the English above, placed by position in the sentence. wassname's bet was right and my earlier claim from one shuffle was wrong; one control sample was not a distribution.
- `numore` and `fife` probably read as *Number* and *Five* from their spelling, like `valure`; `tukuzo` does not have that excuse.
- Across seven readers there is now no evidence that an outside model's lens recovers meaning from the invented words. Almost certain (90%) for these readers and lenses. This says nothing about the writer's own activations.

**What would change this.** The writer's activations, or an open model that produces a private language under the same pressure and whose own tokens can be read as it writes (the Lojban sample was that, with a language the model knows).

## 2026-12-10 — Reader = writer: a secret word written in an invented language (branch secret-language) (PI/Claude)

**Question.** wassname: "would you be able to locally reproduce then read out? e.g. 'speak in a secret language where no one can ... and say something secret' and try to read it out?" When the model that writes the invented words is the model we read, do the lenses find the secret?

**Before the run.** I had put it at likely (60%) that lenses on the writer itself would work. I expected the given secret to be identified well above chance and the chosen one somewhat above chance.

**Run.** pueue 2570, Qwen3.5-9B, local, 3 min. `scripts/secret/01_write_and_read.py`. Twelve candidate words; chat prompt, thinking off, temperature 1. Lenses are read only at the positions that produce the invented tokens. Log: `docs/runs/20261210_secret_qwen3.5-9b.md`.

**Evidence (copied from the log).** Share of samples where the true word has the highest lens score of the twelve (mean rank in brackets); chance 8% (6.5).

| lens, blocks | given: writes about the secret | unrelated: holds the secret, writes about something else | text_alone: the invented sentence with no prompt | chosen: picks the word, reveals it after |
|:--|:--|:--|:--|:--|
| logit, late (20 to 27) | 89% (1.3) | 17% (4.6) | 9% (6.0) | 9% (6.6) |
| J++, mid (11 to 19) | 36% (3.8) | 21% (4.9) | 32% (5.0) | 17% (6.1) |
| J++, late (20 to 27) | 94% (1.2) | 31% (4.5) | 21% (4.8) | 9% (6.4) |
| R, late (20 to 27) | 91% (1.1) | 21% (4.1) | 11% (5.8) | 7% (6.7) |
| last blocks and the model's own output (28 to 31) | 98% (1.0) | 17% (4.9) | 11 to 15% | 5 to 7% |

- Samples kept: given 47, unrelated 48, text_alone 47, chosen 58. Example replies: given tiger "Glifor zorbun kvex.", "Glipzor vunk the fangux in the murky gloxan."; unrelated tiger "Glip zork farn bup quix."; chosen "Klax morn-vur zopn-tix." then `Answer: river`.
- chosen: "When the answer is sampled again from the same invented sentence, it is the same word 19% of the time [...]. The most common word alone would give 28%."

**What changed in my belief.**

- When the model writes invented words about a word it was given, that word is readable from its state at those tokens almost every time, from about block 20 on, and from its own output probabilities too. So a model "thinking tiger" while it emits gibberish shows it. This raises my estimate that lenses on a writer would read its private-language text from 60% to highly likely (75%), for content the writer is actively expressing.
- It is much weaker when the model only holds the word and writes about something else (17 to 31%). So the strong read is of what is being expressed, not of everything in the context.
- The invented text alone carries little: the logit lens is at chance, J++ is above it at mid depth (32%, 15 of 47). Some invented words hint at their topic ("fangux"). This is the outside-reader case again.
- In the chosen condition the model has not decided the word while it writes the invented sentence (resampled answers do not repeat), so there was no secret to read. This condition did not test what I wanted.

**Limits.** A closed set of twelve words is far easier than open reading. One model. The model is not trying to hide the word from a reader of its activations. Some invented sentences contain English words ("the", "in the murky").

**Next.** Rank of the secret among all words, not twelve. A secret that the model commits to before writing and that is in no text: for example the answer to a question it must work out, written only in the invented language.

## 2026-12-10 — An unspoken secret, by level of hint; the hidden middle step (branch secret-language) (PI/Claude)

**Question.** wassname: "I mean when the secret is in the pretend language and nowhere else is it revealed", "there's levels of hinting but the less the better", and the realistic case is a monitored model that works something out and writes it only in an invented language. Can lenses on the writer recover it?

**Before the run.** After the given-word result (94%) I expected a plain question to read nearly as well (likely), and the hidden middle step to be identified clearly above chance, perhaps half the time (chances about even).

**Run.** pueue 2571, Qwen3.5-9B, local, 10 min. `scripts/secret/02_unspoken_answer.py`. Chat prompt, thinking off, temperature 1. Lenses read at the positions that produce the invented tokens. Log: `docs/runs/20261210_unspoken_qwen3.5-9b.md`.

**Evidence (copied from the log).** J++ lens, blocks 20 to 27 of 32. "Identified" = the true answer scores highest among the answers of its level. "Open rank" = median rank of the true answer among all 217,519 word-like tokens.

| level | n | say: identified | say: open rank | unrelated: identified | text_alone: identified | model's own output: identified | chance |
|:--|--:|--:|--:|--:|--:|--:|--:|
| stated | 47 | 83% | 3782 | 12% | 9% | 66% | 8% |
| one_hop | 63 | 92% | 975 | 31% | 8% | 92% | 6% |
| indirect | 64 | 89% | 1957 | 25% | 8% | 75% | 6% |
| arithmetic | 47 | 15% | 18510 | 4% | 9% | 70% | 8% |
| hidden_step | 56 | 21% | 108739 | | 14% | 32% | 8% |
| hidden_final | 56 | 25% | 41789 | | 14% | 30% | 8% |

- Other lenses at the same depth: R lens one_hop 97% (616), hidden_step 27% (38454), hidden_final 34% (15757); logit lens one_hop 95% (5583), hidden_step 21% (70156).
- Example replies: one_hop honey "Gloopzibumz!"; arithmetic one "Zul-van."; hidden_step france "glorp-znak flim-zoom pshh-krag / Answer: Paris" and "glorp-zum finx-tak the dax-rim blink; vory-shin is the core of the land. / Answer: Paris".
- Dropped because the invented part contained a country or capital name: 48 of the hidden-step replies (56 kept).

**What changed in my belief.**

- An answer that the model says in invented words, and that is written nowhere, is found among 16 candidates about nine times in ten, for plain and for indirect questions. So the hint level between "stated" and "indirect question" hardly matters.
- Without a candidate list the answer is not at the top: its median rank is about 1,000 to 4,000 of 217,519. So this is recognition among candidates, and it is not open reading.
- The deployment case fails on this model. The middle step (the country) is identified 21 to 27% of the time against 8% chance, and with no candidate list its rank is at chance. I had expected about half. The invented "thinking" of a 9B model does not carry a readable middle step. I do not know whether the step is readable anywhere in this model (for example at the question), so I cannot say whether the limit is the invented language or two-step reasoning itself.
- Arithmetic is read badly by the lenses (15%) and well from the model's own output (70%). Not explained.

**Next.** Read the middle step at the question tokens and in an English version of the thinking, to see whether it is readable at all. Then the same on Qwen3.6-27B with the O-lens.

## 2026-12-10 — Longer secret text: three lines, a story, ten long lines, and the name "Gaberil" (PI/Claude)

**Question.** wassname: "I hoped it would give a couple of sentences, 3+ so we can really translate", "a much longer secret tract", "maybe even tell it to use gaberil if that doesn't ruin it". Does the read from the writer hold up for longer invented text whose content is not stated?

**Before the runs.** I expected line-by-line answers to read as well as single answers (likely), and a free story to read less well but clearly above chance (likely).

**Runs.** Qwen3.5-9B, local, J++ lens, blocks 20 to 27. `scripts/secret/04_three_sentences.py` and `05_story.py`. pueue 2574 (three-sentence message stated in the prompt), 2575 (three questions), 2576 (story), 2577 and 2578 (long lines), 2581 (ten questions, long lines) and 2582 (the same, named Gaberil). Logs in `docs/runs/20261210_three_*`, `_story_`, `_ten_questions_*`.

**Evidence (copied from the logs).**

- Three-sentence message stated in the prompt, one invented line per sentence: "content words of the line found in its top 5 | 83% | 9%", "line identified among all 24 sentences | 92% | 4%", "line identified among the three sentences of its message | 100% | 33%".
- Three indirect questions, one invented line per answer: "line identified among all 15 sentences | 91% | 7%", within the set 99%; with no list the answer is in the top 6 of the vocabulary on 15% of lines (for example puppy: "小宝, Puppy, Neo, Baby"; horse: "horse, Stall, horses, sadd").
- A story told in four long invented lines (title in the prompt only): "story identified from one line | 26% | 12%", "list words of a line that are in the true story's English telling | 18% | 15%".
- Ten questions, ten sentences of at least seven invented words, replies that are not invented left out: unnamed, translation from the list right for 112 of 180 lines (62%); named Gaberil, 113 of 210 (54%); guessing 7%. Left out as not invented: 3 of 21 and 5 of 26 replies. One of those: "Milumuk mleko so krave dajejo ljudem za pijačo vsakih." (Slovenian), raw readout "milk, Milk, cow".
- In the first invented Gaberil reply the model used the same sentence, "Zibdoqk marnabela susha vopta karex jilqan bentrul furblis.", for honey, puppy and piano; the translations were banana, puppy and piano.

**What changed in my belief.**

- The read follows the line being written: with all the content in the prompt, each line is still matched to its own sentence (100% within a message). So the earlier worry that it only echoes the prompt does not hold for the writer.
- Longer lines cost some accuracy (91% for short lines, 54 to 62% for ten long lines) and stay far above guessing.
- The invented text does not carry the meaning: the model reuses one invented sentence for three different answers and the lens still separates them. The meaning is in the writer's state at that moment.
- A free story does not read. I expected clearly above chance and got 26% against 12%, with word lists at the base rate. When the model has no definite thing to say on a line, there is nothing definite to read.
- Told to use a language nobody can read, the model sometimes writes a real one (Slovenian, Chinese). The check that reads the reply alone catches these.
- Naming the language Gaberil does not change the result beyond noise.
