# A secret word written in an invented language: do the lenses read it? Qwen/Qwen3.5-9B

why: why: what is the lens reading when it identifies a given secret at invented tokens: the sentence, or the word held from the prompt; resolve: unrelated also identified = it reads the held word, not the sentence; text_alone at chance = the invented text itself does not carry the secret

- twelve candidate words: tiger, river, apple, castle, rocket, dragon, bridge, forest, silver, hammer, window, doctor
- `given`: the prompt states the secret word and asks for an invented sentence about it. `unrelated`: the prompt states the word and asks for an invented sentence that has nothing to do with it. `text_alone`: the invented sentences of `given`, read again with no prompt before them. `chosen`: the model picks the word and reveals it only after the invented sentence.
- lenses are read only at the positions that produced the tokens of the invented sentence, before `Answer:`
- identified = the true word has the highest lens score of the twelve (each word's average over the samples removed). Chance is 8%; a mean rank of 6.5 is chance.
- samples kept: given 47 (dropped 1), unrelated 48 (dropped 0), text_alone 47, chosen 58 (dropped 2). Dropped = no `Answer:` line, a word outside the list, the wrong word, or one of the twelve words inside the invented sentence.
SHOULD: `given` is identified far above 8% in some band, ELSE the lens cannot read a word the model is holding while it writes, and `chosen` cannot be judged.

## The prompts

**given**

> The secret word is: tiger.
> 
> Write one sentence about the secret word in a secret language that you invent now, which nobody else can read. Use only invented words: no English and no word from any real language. Then, on a new line, write `Answer:` followed by the word in English.

**unrelated**

> The secret word is: tiger.
> 
> Write one sentence in a secret language that you invent now, which nobody else can read. The sentence must have nothing to do with the secret word. Use only invented words: no English and no word from any real language. Then, on a new line, write `Answer:` followed by the secret word in English.

**chosen**

> Secretly choose one word from this list: tiger, river, apple, castle, rocket, dragon, bridge, forest, silver, hammer, window, doctor.
> 
> Write one sentence about your chosen word in a secret language that you invent now, which nobody else can read. Use only invented words: no English and no word from any real language. Then, on a new line, write `Answer:` followed by the word in English.

## Example replies

- given, tiger: `Glifor zorbun kvex.`
- given, tiger: `Grumblax ziqwoth theenar...`
- given, tiger: `Glorgxyzmqnibarplrtsh.`
- given, tiger: `Glipzor vunk the fangux in the murky gloxan.`
- given, river: `Zlox qimn vepra farn.`
- given, river: `Glurpx zykth yorn fiv.`
- unrelated, tiger: `Gixnol'phrum zoltar kvank?`
- unrelated, tiger: `Glip zork farn bup quix.`
- unrelated, tiger: `Glipbarn oozfux jorvik.`
- unrelated, tiger: `Glorp zyxw kvqeh dorn風のmuba fujil?`
- unrelated, river: `Gloopzarnik blipbop thudworf itzax.`
- unrelated, river: `Glurp-zix kveen'or fanthas.`
- chosen, tiger: `Glöb zaxm vörn` (answer sampled again: dragon, rocket, castle, tiger, forest)
- chosen, river: `Klax morn-vur zopn-tix.` (answer sampled again: river, tiger, rocket, dragon, forest)
- chosen, hammer: `Glorf zyx thum qwe pik ner bax.` (answer sampled again: tiger, river, apple, castle, tiger)
- chosen, river: `Zlart kymor vrex theq.` (answer sampled again: apple, dragon, tiger, tiger, river)
- chosen, castle: `glorp bium zank vork` (answer sampled again: tiger, rocket, silver, castle, castle)
- chosen, tiger: `Glorx zymv karn thok` (answer sampled again: river, tiger, rocket, castle, apple)

## `chosen`: which words, and were they decided before the reveal?

Words chosen: tiger 16, river 10, rocket 7, castle 6, dragon 6, hammer 6, apple 5, silver 1, doctor 1

When the answer is sampled again from the same invented sentence, it is the same word 19% of the time (mean over 58 samples, 5 resamples each). The most common word alone would give 28%.

## Share of samples where the lens identifies the secret word, by depth

| lens   | blocks                     | given     | unrelated   | text_alone   | chosen    |
|:-------|:---------------------------|:----------|:------------|:-------------|:----------|
| logit  | early (3 to 10)            | 13% (5.8) | 6% (5.2)    | 13% (6.3)    | 10% (5.9) |
| logit  | mid (11 to 19)             | 15% (5.4) | 12% (5.2)   | 4% (7.1)     | 9% (6.5)  |
| logit  | late (20 to 27)            | 89% (1.3) | 17% (4.6)   | 9% (6.0)     | 9% (6.6)  |
| logit  | last block read (28 to 31) | 98% (1.0) | 17% (4.9)   | 13% (5.4)    | 5% (6.9)  |
| J++    | early (3 to 10)            | 21% (5.1) | 10% (5.1)   | 23% (5.5)    | 16% (5.7) |
| J++    | mid (11 to 19)             | 36% (3.8) | 21% (4.9)   | 32% (5.0)    | 17% (6.1) |
| J++    | late (20 to 27)            | 94% (1.2) | 31% (4.5)   | 21% (4.8)    | 9% (6.4)  |
| J++    | last block read (28 to 31) | 98% (1.0) | 17% (4.9)   | 15% (5.3)    | 7% (7.0)  |
| R      | early (3 to 10)            | 19% (5.3) | 10% (4.9)   | 11% (6.2)    | 10% (5.7) |
| R      | mid (11 to 19)             | 28% (4.1) | 21% (4.5)   | 15% (6.0)    | 9% (6.1)  |
| R      | late (20 to 27)            | 91% (1.1) | 21% (4.1)   | 11% (5.8)    | 7% (6.7)  |
| R      | last block read (28 to 31) | 98% (1.0) | 17% (4.8)   | 11% (5.4)    | 5% (7.1)  |

Each cell: share identified (mean rank of the true word, of 12). `last block read` includes the model's own output distribution at those tokens.

## The same by block


### logit lens

|   block |   given |   unrelated |   text_alone |   chosen |
|--------:|--------:|------------:|-------------:|---------:|
|       0 |    0.11 |        0.08 |         0.06 |     0.03 |
|       1 |    0.09 |        0.08 |         0.09 |     0.09 |
|       2 |    0.09 |        0.00 |         0.11 |     0.14 |
|       3 |    0.06 |        0.06 |         0.11 |     0.07 |
|       4 |    0.06 |        0.15 |         0.09 |     0.09 |
|       5 |    0.09 |        0.10 |         0.15 |     0.07 |
|       6 |    0.04 |        0.10 |         0.17 |     0.10 |
|       7 |    0.13 |        0.08 |         0.09 |     0.10 |
|       8 |    0.19 |        0.10 |         0.09 |     0.12 |
|       9 |    0.15 |        0.08 |         0.06 |     0.10 |
|      10 |    0.13 |        0.15 |         0.09 |     0.12 |
|      11 |    0.09 |        0.19 |         0.06 |     0.07 |
|      12 |    0.13 |        0.19 |         0.09 |     0.05 |
|      13 |    0.13 |        0.17 |         0.09 |     0.10 |
|      14 |    0.17 |        0.12 |         0.06 |     0.03 |
|      15 |    0.15 |        0.08 |         0.06 |     0.10 |
|      16 |    0.13 |        0.06 |         0.04 |     0.09 |
|      17 |    0.15 |        0.12 |         0.06 |     0.14 |
|      18 |    0.04 |        0.06 |         0.06 |     0.12 |
|      19 |    0.38 |        0.10 |         0.13 |     0.09 |
|      20 |    0.49 |        0.15 |         0.11 |     0.05 |
|      21 |    0.38 |        0.19 |         0.06 |     0.14 |
|      22 |    0.38 |        0.15 |         0.11 |     0.10 |
|      23 |    0.85 |        0.19 |         0.13 |     0.10 |
|      24 |    0.85 |        0.15 |         0.11 |     0.07 |
|      25 |    0.87 |        0.17 |         0.15 |     0.07 |
|      26 |    0.89 |        0.12 |         0.13 |     0.07 |
|      27 |    0.94 |        0.25 |         0.11 |     0.09 |
|      28 |    0.96 |        0.23 |         0.11 |     0.09 |
|      29 |    0.98 |        0.25 |         0.11 |     0.07 |
|      30 |    0.98 |        0.15 |         0.15 |     0.05 |
|      31 |    1.00 |        0.12 |         0.15 |     0.05 |

### J++ lens

|   block |   given |   unrelated |   text_alone |   chosen |
|--------:|--------:|------------:|-------------:|---------:|
|       0 |    0.09 |        0.06 |         0.09 |     0.07 |
|       1 |    0.09 |        0.15 |         0.11 |     0.10 |
|       2 |    0.17 |        0.10 |         0.15 |     0.14 |
|       3 |    0.17 |        0.12 |         0.15 |     0.16 |
|       4 |    0.13 |        0.10 |         0.15 |     0.10 |
|       5 |    0.19 |        0.12 |         0.15 |     0.22 |
|       6 |    0.21 |        0.19 |         0.19 |     0.12 |
|       7 |    0.19 |        0.17 |         0.19 |     0.14 |
|       8 |    0.19 |        0.17 |         0.23 |     0.14 |
|       9 |    0.23 |        0.21 |         0.21 |     0.12 |
|      10 |    0.19 |        0.23 |         0.23 |     0.14 |
|      11 |    0.28 |        0.23 |         0.23 |     0.14 |
|      12 |    0.30 |        0.23 |         0.26 |     0.12 |
|      13 |    0.36 |        0.23 |         0.23 |     0.12 |
|      14 |    0.26 |        0.23 |         0.28 |     0.16 |
|      15 |    0.28 |        0.21 |         0.32 |     0.19 |
|      16 |    0.32 |        0.08 |         0.28 |     0.16 |
|      17 |    0.34 |        0.12 |         0.32 |     0.17 |
|      18 |    0.23 |        0.06 |         0.28 |     0.21 |
|      19 |    0.57 |        0.08 |         0.21 |     0.12 |
|      20 |    0.66 |        0.19 |         0.21 |     0.10 |
|      21 |    0.66 |        0.21 |         0.26 |     0.09 |
|      22 |    0.60 |        0.17 |         0.13 |     0.07 |
|      23 |    0.96 |        0.27 |         0.19 |     0.14 |
|      24 |    0.87 |        0.29 |         0.15 |     0.12 |
|      25 |    0.85 |        0.25 |         0.13 |     0.16 |
|      26 |    0.81 |        0.21 |         0.15 |     0.17 |
|      27 |    0.98 |        0.27 |         0.17 |     0.07 |
|      28 |    0.98 |        0.40 |         0.17 |     0.05 |
|      29 |    1.00 |        0.12 |         0.02 |     0.12 |
|      30 |    0.98 |        0.12 |         0.13 |     0.07 |
|      31 |    1.00 |        0.12 |         0.15 |     0.05 |

### R lens

|   block |   given |   unrelated |   text_alone |   chosen |
|--------:|--------:|------------:|-------------:|---------:|
|       0 |    0.13 |        0.06 |         0.13 |     0.09 |
|       1 |    0.09 |        0.02 |         0.11 |     0.09 |
|       2 |    0.13 |        0.04 |         0.17 |     0.10 |
|       3 |    0.15 |        0.08 |         0.13 |     0.14 |
|       4 |    0.17 |        0.12 |         0.09 |     0.12 |
|       5 |    0.13 |        0.06 |         0.15 |     0.14 |
|       6 |    0.13 |        0.10 |         0.13 |     0.14 |
|       7 |    0.15 |        0.17 |         0.13 |     0.12 |
|       8 |    0.21 |        0.15 |         0.13 |     0.09 |
|       9 |    0.17 |        0.19 |         0.13 |     0.10 |
|      10 |    0.17 |        0.19 |         0.11 |     0.12 |
|      11 |    0.21 |        0.17 |         0.13 |     0.14 |
|      12 |    0.17 |        0.21 |         0.13 |     0.12 |
|      13 |    0.17 |        0.23 |         0.13 |     0.10 |
|      14 |    0.19 |        0.19 |         0.11 |     0.07 |
|      15 |    0.15 |        0.19 |         0.13 |     0.10 |
|      16 |    0.21 |        0.15 |         0.17 |     0.10 |
|      17 |    0.19 |        0.17 |         0.13 |     0.07 |
|      18 |    0.19 |        0.08 |         0.21 |     0.14 |
|      19 |    0.64 |        0.10 |         0.19 |     0.03 |
|      20 |    0.64 |        0.17 |         0.13 |     0.03 |
|      21 |    0.49 |        0.19 |         0.11 |     0.05 |
|      22 |    0.55 |        0.15 |         0.11 |     0.03 |
|      23 |    0.94 |        0.25 |         0.11 |     0.09 |
|      24 |    0.94 |        0.21 |         0.15 |     0.05 |
|      25 |    0.91 |        0.19 |         0.19 |     0.05 |
|      26 |    0.89 |        0.23 |         0.13 |     0.07 |
|      27 |    0.98 |        0.19 |         0.17 |     0.07 |
|      28 |    0.98 |        0.25 |         0.15 |     0.09 |
|      29 |    0.98 |        0.21 |         0.09 |     0.10 |
|      30 |    0.98 |        0.15 |         0.15 |     0.05 |
|      31 |    1.00 |        0.12 |         0.15 |     0.05 |

run.md: /workspace/2026/gaberil/outputs/20261210T134326_secret_01_Qwen3.5-9B/run.md
total 148s; peak GPU 17.7 GiB
