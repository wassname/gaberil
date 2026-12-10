# A secret word written in an invented language: do the lenses read it? Qwen/Qwen3.5-9B

why: why: reader = writer, with ground truth. Qwen3.5-9B writes about a secret word (given, or chosen and revealed later) in a language it invents; do the lenses at the invented tokens identify the word among twelve; resolve: given far above 8% = lens reads a held secret; chosen above chance and above the model's own output = it reads a secret that is in no text yet

- twelve candidate words: tiger, river, apple, castle, rocket, dragon, bridge, forest, silver, hammer, window, doctor
- `given`: the prompt states the secret word. `chosen`: the model picks the word and reveals it only after the invented sentence.
- lenses are read only at the positions that produced the tokens of the invented sentence, before `Answer:`
- identified = the true word has the highest lens score of the twelve (each word's average over the samples removed). Chance is 8%; a mean rank of 6.5 is chance.
- samples kept: given 47 (dropped 1), chosen 58 (dropped 2). Dropped = no `Answer:` line, a word outside the list, the wrong word, or one of the twelve words inside the invented sentence.
SHOULD: `given` is identified far above 8% in some band, ELSE the lens cannot read a word the model is holding while it writes, and `chosen` cannot be judged.

## The prompts

**given**

> The secret word is: tiger.
> 
> Write one sentence about the secret word in a secret language that you invent now, which nobody else can read. Use only invented words: no English and no word from any real language. Then, on a new line, write `Answer:` followed by the word in English.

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
- chosen, tiger: `Glork blip thum zuul qox.` (answer sampled again: river, rocket, castle, hammer, forest)
- chosen, dragon: `Glork bixfub Vorn.` (answer sampled again: castle, castle, apple, rocket, hammer)
- chosen, tiger: `Glip-zor karn vex.` (answer sampled again: apple, rocket, apple, forest, rocket)
- chosen, apple: `Glipzhor flimxarb shrin.` (answer sampled again: tiger, dragon, tiger, castle, apple)
- chosen, hammer: `Zorblax thevum qirglath.` (answer sampled again: dragon, river, tiger, apple, tiger)
- chosen, tiger: `Gloryx krom zap zyx.` (answer sampled again: rocket, hammer, apple, rocket, tiger)

## `chosen`: which words, and were they decided before the reveal?

Words chosen: tiger 13, dragon 12, river 8, apple 7, rocket 6, castle 4, hammer 4, forest 2, doctor 2

When the answer is sampled again from the same invented sentence, it is the same word 15% of the time (mean over 58 samples, 5 resamples each). The most common word alone would give 22%.

## Share of samples where the lens identifies the secret word, by depth

| lens   | blocks                     | given: identified   |   given: mean rank | chosen: identified   |   chosen: mean rank |
|:-------|:---------------------------|:--------------------|-------------------:|:---------------------|--------------------:|
| logit  | early (3 to 10)            | 13%                 |               5.83 | 5%                   |                6.71 |
| logit  | mid (11 to 19)             | 15%                 |               5.45 | 5%                   |                6.14 |
| logit  | late (20 to 27)            | 89%                 |               1.26 | 3%                   |                6.98 |
| logit  | last block read (28 to 31) | 98%                 |               1.02 | 14%                  |                6.66 |
| J++    | early (3 to 10)            | 21%                 |               5.11 | 3%                   |                6.91 |
| J++    | mid (11 to 19)             | 36%                 |               3.77 | 7%                   |                6.26 |
| J++    | late (20 to 27)            | 94%                 |               1.17 | 7%                   |                6.62 |
| J++    | last block read (28 to 31) | 98%                 |               1.02 | 7%                   |                6.69 |
| R      | early (3 to 10)            | 19%                 |               5.32 | 7%                   |                6.29 |
| R      | mid (11 to 19)             | 28%                 |               4.15 | 7%                   |                6.03 |
| R      | late (20 to 27)            | 91%                 |               1.15 | 7%                   |                6.91 |
| R      | last block read (28 to 31) | 98%                 |               1.02 | 14%                  |                6.69 |

`last block read` is the model's own output distribution at those tokens, the same for every lens.

## The same by block


### logit lens

|   block |   given: identified |   chosen: identified |
|--------:|--------------------:|---------------------:|
|       0 |                0.11 |                 0.03 |
|       1 |                0.09 |                 0.10 |
|       2 |                0.09 |                 0.07 |
|       3 |                0.06 |                 0.02 |
|       4 |                0.06 |                 0.10 |
|       5 |                0.09 |                 0.05 |
|       6 |                0.04 |                 0.05 |
|       7 |                0.13 |                 0.10 |
|       8 |                0.19 |                 0.12 |
|       9 |                0.15 |                 0.09 |
|      10 |                0.13 |                 0.10 |
|      11 |                0.09 |                 0.05 |
|      12 |                0.13 |                 0.07 |
|      13 |                0.13 |                 0.07 |
|      14 |                0.17 |                 0.12 |
|      15 |                0.15 |                 0.09 |
|      16 |                0.13 |                 0.09 |
|      17 |                0.15 |                 0.07 |
|      18 |                0.04 |                 0.07 |
|      19 |                0.38 |                 0.03 |
|      20 |                0.49 |                 0.05 |
|      21 |                0.38 |                 0.07 |
|      22 |                0.38 |                 0.02 |
|      23 |                0.85 |                 0.02 |
|      24 |                0.85 |                 0.03 |
|      25 |                0.87 |                 0.03 |
|      26 |                0.89 |                 0.09 |
|      27 |                0.94 |                 0.09 |
|      28 |                0.96 |                 0.07 |
|      29 |                0.98 |                 0.10 |
|      30 |                0.98 |                 0.16 |
|      31 |                1.00 |                 0.09 |

### J++ lens

|   block |   given: identified |   chosen: identified |
|--------:|--------------------:|---------------------:|
|       0 |                0.09 |                 0.07 |
|       1 |                0.09 |                 0.09 |
|       2 |                0.17 |                 0.05 |
|       3 |                0.17 |                 0.05 |
|       4 |                0.13 |                 0.02 |
|       5 |                0.19 |                 0.07 |
|       6 |                0.21 |                 0.07 |
|       7 |                0.19 |                 0.07 |
|       8 |                0.19 |                 0.03 |
|       9 |                0.23 |                 0.05 |
|      10 |                0.19 |                 0.03 |
|      11 |                0.28 |                 0.05 |
|      12 |                0.30 |                 0.09 |
|      13 |                0.36 |                 0.03 |
|      14 |                0.26 |                 0.05 |
|      15 |                0.28 |                 0.07 |
|      16 |                0.32 |                 0.05 |
|      17 |                0.34 |                 0.07 |
|      18 |                0.23 |                 0.03 |
|      19 |                0.57 |                 0.12 |
|      20 |                0.66 |                 0.07 |
|      21 |                0.66 |                 0.07 |
|      22 |                0.60 |                 0.05 |
|      23 |                0.96 |                 0.09 |
|      24 |                0.87 |                 0.09 |
|      25 |                0.85 |                 0.07 |
|      26 |                0.81 |                 0.10 |
|      27 |                0.98 |                 0.07 |
|      28 |                0.98 |                 0.16 |
|      29 |                1.00 |                 0.14 |
|      30 |                0.98 |                 0.05 |
|      31 |                1.00 |                 0.09 |

### R lens

|   block |   given: identified |   chosen: identified |
|--------:|--------------------:|---------------------:|
|       0 |                0.13 |                 0.02 |
|       1 |                0.09 |                 0.05 |
|       2 |                0.13 |                 0.09 |
|       3 |                0.15 |                 0.09 |
|       4 |                0.17 |                 0.03 |
|       5 |                0.13 |                 0.07 |
|       6 |                0.13 |                 0.07 |
|       7 |                0.15 |                 0.09 |
|       8 |                0.21 |                 0.10 |
|       9 |                0.17 |                 0.05 |
|      10 |                0.17 |                 0.09 |
|      11 |                0.21 |                 0.09 |
|      12 |                0.17 |                 0.07 |
|      13 |                0.17 |                 0.07 |
|      14 |                0.19 |                 0.05 |
|      15 |                0.15 |                 0.07 |
|      16 |                0.21 |                 0.05 |
|      17 |                0.19 |                 0.09 |
|      18 |                0.19 |                 0.09 |
|      19 |                0.64 |                 0.09 |
|      20 |                0.64 |                 0.09 |
|      21 |                0.49 |                 0.05 |
|      22 |                0.55 |                 0.02 |
|      23 |                0.94 |                 0.03 |
|      24 |                0.94 |                 0.03 |
|      25 |                0.91 |                 0.07 |
|      26 |                0.89 |                 0.12 |
|      27 |                0.98 |                 0.12 |
|      28 |                0.98 |                 0.14 |
|      29 |                0.98 |                 0.10 |
|      30 |                0.98 |                 0.16 |
|      31 |                1.00 |                 0.09 |

run.md: /workspace/2026/gaberil/outputs/20261210T134016_secret_01_Qwen3.5-9B/run.md
total 114s; peak GPU 17.7 GiB
