# Report from the saved extraction: Qwen/Qwen3.5-4B

why: why: save everything for 4B (all tokens, blocks, lenses, 12 prompts) and test the extract+report path on a real model; resolve: report reproduces the glossary check (J++ names stated meanings mid-depth) and shows no topic hits without it, as script 02 found

- 32 blocks, width 2560; 4576 tokens in 12 prompts; lenses ['logit', 'J', 'J++', 'R-bubskee', 'R']
- a read names a word when the word (or its plural or singular, any case) is among the top 20 word-like tokens by z-score
- prompts: `gaberil_ctx` = Anthropic's text then the Gaberil sentence, nothing else; `permuted_ctx*` = the same with the invented words in four other orders; `nonsense_ctx_*` = the same with every word replaced by a freshly made-up one; `gaberil_bare` = the sentence alone; `glossary_full` = a glossary of guessed meanings is put first (tests the lens only); `english_ctx` = Anthropic's text then an English sentence


## logit lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            1.00 |                    0 |                          0.00 |                     0 |                    0 |
|       1 |             0.00 |            0.77 |                    0 |                          0.25 |                     1 |                    2 |
|       2 |             0.06 |            0.69 |                    1 |                          1.00 |                     1 |                    2 |
|       3 |             0.06 |            0.65 |                    1 |                          1.50 |                     1 |                    3 |
|       4 |             0.06 |            0.58 |                    1 |                          1.75 |                     1 |                    4 |
|       5 |             0.06 |            0.46 |                    1 |                          1.00 |                     1 |                    0 |
|       6 |             0.00 |            0.38 |                    2 |                          2.25 |                     1 |                    1 |
|       7 |             0.06 |            0.27 |                    1 |                          1.75 |                     1 |                    1 |
|       8 |             0.00 |            0.23 |                    1 |                          1.75 |                     1 |                    3 |
|       9 |             0.00 |            0.35 |                    0 |                          0.50 |                     0 |                    1 |
|      10 |             0.00 |            0.19 |                    1 |                          0.75 |                     1 |                    1 |
|      11 |             0.00 |            0.23 |                    1 |                          1.00 |                     0 |                    0 |
|      12 |             0.00 |            0.19 |                    0 |                          1.25 |                     0 |                    0 |
|      13 |             0.00 |            0.08 |                    0 |                          1.00 |                     0 |                    0 |
|      14 |             0.00 |            0.08 |                    1 |                          1.00 |                     0 |                    0 |
|      15 |             0.00 |            0.04 |                    0 |                          0.75 |                     1 |                    0 |
|      16 |             0.00 |            0.08 |                    0 |                          1.25 |                     2 |                    0 |
|      17 |             0.00 |            0.08 |                    1 |                          1.25 |                     3 |                    0 |
|      18 |             0.00 |            0.04 |                    2 |                          0.50 |                     0 |                    1 |
|      19 |             0.00 |            0.19 |                    0 |                          0.00 |                     0 |                    3 |
|      20 |             0.06 |            0.08 |                    0 |                          0.00 |                     0 |                    1 |
|      21 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    1 |
|      22 |             0.00 |            0.04 |                    0 |                          0.00 |                     0 |                    2 |
|      23 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    1 |
|      24 |             0.00 |            0.04 |                    1 |                          0.00 |                     0 |                    0 |
|      25 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      26 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    1 |
|      27 |             0.00 |            0.00 |                    0 |                          0.25 |                     0 |                    0 |
|      28 |             0.06 |            0.00 |                    0 |                          0.25 |                     0 |                    0 |
|      29 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      30 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      31 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## J lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.42 |                    0 |                          0.00 |                     0 |                    0 |
|       1 |             0.00 |            0.23 |                    0 |                          0.00 |                     0 |                    0 |
|       2 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|       3 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|       4 |             0.00 |            0.38 |                    0 |                          0.00 |                     0 |                    0 |
|       5 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|       6 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|       7 |             0.06 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|       8 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|       9 |             0.00 |            0.38 |                    0 |                          0.00 |                     0 |                    1 |
|      10 |             0.00 |            0.38 |                    1 |                          0.00 |                     1 |                    0 |
|      11 |             0.00 |            0.38 |                    0 |                          0.00 |                     1 |                    0 |
|      12 |             0.06 |            0.42 |                    0 |                          0.25 |                     1 |                    0 |
|      13 |             0.06 |            0.42 |                    0 |                          0.00 |                     1 |                    0 |
|      14 |             0.06 |            0.38 |                    0 |                          0.00 |                     1 |                    0 |
|      15 |             0.06 |            0.38 |                    0 |                          0.00 |                     1 |                    0 |
|      16 |             0.06 |            0.31 |                    0 |                          0.00 |                     1 |                    2 |
|      17 |             0.00 |            0.38 |                    1 |                          0.00 |                     0 |                    1 |
|      18 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    2 |
|      19 |             0.00 |            0.12 |                    0 |                          0.00 |                     0 |                    1 |
|      20 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    0 |
|      21 |             0.00 |            0.12 |                    0 |                          0.25 |                     0 |                    0 |
|      22 |             0.00 |            0.19 |                    0 |                          0.00 |                     0 |                    0 |
|      23 |             0.00 |            0.04 |                    0 |                          0.00 |                     0 |                    0 |
|      24 |             0.00 |            0.04 |                    0 |                          0.00 |                     0 |                    0 |
|      25 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      26 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      27 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      28 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      29 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      30 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## J++ lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|       1 |             0.00 |            0.54 |                    0 |                          0.00 |                     0 |                    0 |
|       2 |             0.00 |            0.50 |                    0 |                          0.00 |                     1 |                    0 |
|       3 |             0.00 |            0.69 |                    0 |                          0.25 |                     1 |                    0 |
|       4 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|       5 |             0.00 |            0.54 |                    1 |                          0.75 |                     1 |                    0 |
|       6 |             0.06 |            0.50 |                    1 |                          1.00 |                     1 |                    0 |
|       7 |             0.06 |            0.38 |                    1 |                          1.00 |                     1 |                    1 |
|       8 |             0.06 |            0.50 |                    1 |                          1.00 |                     1 |                    0 |
|       9 |             0.00 |            0.35 |                    1 |                          1.00 |                     1 |                    1 |
|      10 |             0.06 |            0.58 |                    1 |                          1.00 |                     1 |                    1 |
|      11 |             0.06 |            0.58 |                    1 |                          1.00 |                     1 |                    0 |
|      12 |             0.00 |            0.62 |                    1 |                          1.00 |                     1 |                    1 |
|      13 |             0.06 |            0.62 |                    1 |                          1.00 |                     1 |                    1 |
|      14 |             0.06 |            0.65 |                    1 |                          0.75 |                     1 |                    1 |
|      15 |             0.06 |            0.58 |                    1 |                          1.00 |                     1 |                    1 |
|      16 |             0.06 |            0.62 |                    1 |                          0.50 |                     1 |                    1 |
|      17 |             0.00 |            0.54 |                    1 |                          0.75 |                     1 |                    1 |
|      18 |             0.06 |            0.62 |                    1 |                          0.50 |                     1 |                    1 |
|      19 |             0.06 |            0.62 |                    0 |                          0.00 |                     0 |                    2 |
|      20 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      21 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      22 |             0.00 |            0.54 |                    0 |                          0.00 |                     0 |                    0 |
|      23 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    0 |
|      24 |             0.00 |            0.19 |                    1 |                          0.25 |                     0 |                    1 |
|      25 |             0.00 |            0.15 |                    0 |                          0.00 |                     0 |                    1 |
|      26 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      27 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      28 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      29 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      30 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## R-bubskee lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.65 |                    0 |                          0.00 |                     0 |                    0 |
|       1 |             0.00 |            0.50 |                    0 |                          0.00 |                     0 |                    0 |
|       2 |             0.00 |            0.50 |                    0 |                          0.00 |                     0 |                    0 |
|       3 |             0.00 |            0.50 |                    0 |                          0.00 |                     0 |                    0 |
|       4 |             0.00 |            0.46 |                    0 |                          0.00 |                     0 |                    0 |
|       5 |             0.00 |            0.50 |                    1 |                          1.00 |                     1 |                    0 |
|       6 |             0.00 |            0.50 |                    1 |                          1.00 |                     1 |                    0 |
|       7 |             0.12 |            0.42 |                    1 |                          1.00 |                     1 |                    0 |
|       8 |             0.06 |            0.46 |                    1 |                          1.00 |                     1 |                    1 |
|       9 |             0.00 |            0.42 |                    1 |                          0.75 |                     1 |                    1 |
|      10 |             0.00 |            0.46 |                    1 |                          0.75 |                     1 |                    0 |
|      11 |             0.06 |            0.46 |                    1 |                          1.25 |                     1 |                    0 |
|      12 |             0.06 |            0.46 |                    1 |                          1.00 |                     1 |                    0 |
|      13 |             0.06 |            0.38 |                    1 |                          1.00 |                     1 |                    0 |
|      14 |             0.06 |            0.42 |                    2 |                          1.25 |                     3 |                    0 |
|      15 |             0.06 |            0.35 |                    1 |                          0.25 |                     2 |                    0 |
|      16 |             0.06 |            0.27 |                    0 |                          0.75 |                     3 |                    0 |
|      17 |             0.00 |            0.27 |                    0 |                          0.50 |                     3 |                    0 |
|      18 |             0.00 |            0.31 |                    0 |                          0.00 |                     1 |                    1 |
|      19 |             0.00 |            0.15 |                    0 |                          0.00 |                     1 |                    0 |
|      20 |             0.00 |            0.23 |                    0 |                          0.00 |                     1 |                    0 |
|      21 |             0.00 |            0.15 |                    0 |                          0.00 |                     0 |                    0 |
|      22 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|      23 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    0 |
|      24 |             0.06 |            0.04 |                    0 |                          0.00 |                     0 |                    0 |
|      25 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      26 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      27 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      28 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      29 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      30 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## R lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.54 |                    1 |                          1.50 |                     1 |                    1 |
|       1 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    1 |
|       2 |             0.00 |            0.42 |                    0 |                          1.00 |                     0 |                    0 |
|       3 |             0.00 |            0.38 |                    0 |                          0.75 |                     0 |                    1 |
|       4 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    1 |
|       5 |             0.00 |            0.35 |                    1 |                          0.25 |                     1 |                    1 |
|       6 |             0.00 |            0.38 |                    1 |                          1.00 |                     1 |                    0 |
|       7 |             0.12 |            0.31 |                    1 |                          1.00 |                     1 |                    0 |
|       8 |             0.06 |            0.27 |                    1 |                          0.75 |                     1 |                    0 |
|       9 |             0.00 |            0.31 |                    1 |                          0.25 |                     1 |                    0 |
|      10 |             0.06 |            0.31 |                    1 |                          1.00 |                     1 |                    0 |
|      11 |             0.06 |            0.19 |                    0 |                          0.75 |                     1 |                    0 |
|      12 |             0.06 |            0.15 |                    1 |                          0.50 |                     0 |                    0 |
|      13 |             0.06 |            0.15 |                    1 |                          0.25 |                     0 |                    0 |
|      14 |             0.06 |            0.19 |                    0 |                          0.50 |                     0 |                    1 |
|      15 |             0.06 |            0.19 |                    0 |                          0.75 |                     1 |                    0 |
|      16 |             0.06 |            0.23 |                    0 |                          0.50 |                     0 |                    0 |
|      17 |             0.06 |            0.19 |                    0 |                          1.00 |                     1 |                    0 |
|      18 |             0.00 |            0.15 |                    0 |                          0.00 |                     0 |                    0 |
|      19 |             0.00 |            0.15 |                    0 |                          0.25 |                     0 |                    1 |
|      20 |             0.06 |            0.12 |                    0 |                          0.25 |                     0 |                    2 |
|      21 |             0.00 |            0.12 |                    0 |                          0.25 |                     0 |                    0 |
|      22 |             0.00 |            0.08 |                    0 |                          0.25 |                     0 |                    0 |
|      23 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    0 |
|      24 |             0.00 |            0.04 |                    0 |                          0.00 |                     0 |                    0 |
|      25 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      26 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      27 |             0.00 |            0.00 |                    0 |                          0.25 |                     0 |                    0 |
|      28 |             0.06 |            0.00 |                    0 |                          0.25 |                     0 |                    0 |
|      29 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      30 |             0.06 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      31 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## Pooled over the blocks where the glossary check works best

For each lens, the blocks whose glossary check is at least half of its best value. Reads are pooled over those blocks.

Number of the 18 invented content words whose pooled read names a word of the English reasoning.

| lens      | blocks       |   gaberil_ctx | permuted, each of 4   | nonsense words, each   |   gaberil_bare |   bread words, gaberil_ctx |   glossary_full |
|:----------|:-------------|--------------:|:----------------------|:-----------------------|---------------:|---------------------------:|----------------:|
| logit     | 2 to 30 (9)  |             1 | 1, 1, 2, 1            |                        |              1 |                          1 |               2 |
| J         | 7 to 29 (9)  |             0 | 0, 0, 0, 0            |                        |              1 |                          0 |               1 |
| J++       | 6 to 30 (15) |             1 | 1, 1, 1, 1            |                        |              1 |                          1 |               3 |
| R-bubskee | 7 to 30 (14) |             1 | 1, 2, 0, 1            |                        |              1 |                          0 |               1 |
| R         | 7 to 30 (14) |             1 | 0, 1, 0, 1            |                        |              1 |                          0 |               1 |

### Which words were named: slot:word → token (rank)

- logit, gaberil_ctx: 15:valure→value (1)
- logit, permuted_ctx: 6:valure→Value (1)
- logit, permuted_ctx_2: 11:valure→Value (1)
- logit, permuted_ctx_3: 0:valure→Value (1); 6:ji→Five (15)
- logit, permuted_ctx_4: 20:valure→value (2)
- logit, gaberil_bare: 15:valure→value (2)
- logit, glossary_full: 15:valure→value (1); 30:cin→Five (12)
- J, gaberil_ctx: none
- J, permuted_ctx: none
- J, permuted_ctx_2: none
- J, permuted_ctx_3: none
- J, permuted_ctx_4: none
- J, gaberil_bare: 15:valure→value (5)
- J, glossary_full: 21:laxa→grid (1)
- J++, gaberil_ctx: 15:valure→value (2)
- J++, permuted_ctx: 6:valure→value (6)
- J++, permuted_ctx_2: 11:valure→value (2)
- J++, permuted_ctx_3: 0:valure→value (8)
- J++, permuted_ctx_4: 20:valure→value (3)
- J++, gaberil_bare: 15:valure→value (1)
- J++, glossary_full: 15:valure→value (15); 21:laxa→grid (16); 30:cin→Five (18)
- R-bubskee, gaberil_ctx: 15:valure→values (2)
- R-bubskee, permuted_ctx: 6:valure→values (9)
- R-bubskee, permuted_ctx_2: 9:telagaze→Mas (6); 11:valure→values (5)
- R-bubskee, permuted_ctx_3: none
- R-bubskee, permuted_ctx_4: 20:valure→values (4)
- R-bubskee, gaberil_bare: 15:valure→value (1)
- R-bubskee, glossary_full: 21:laxa→grid (2)
- R, gaberil_ctx: 15:valure→values (17)
- R, permuted_ctx: none
- R, permuted_ctx_2: 11:valure→values (18)
- R, permuted_ctx_3: none
- R, permuted_ctx_4: 20:valure→values (5)
- R, gaberil_bare: 15:valure→value (14)
- R, glossary_full: 21:laxa→grid (6)

## The Gaberil sentence token by token (`gaberil_ctx`, pooled over the same blocks)

|   # | token   | logit lens                                       | J lens                                        | J++ lens                                     | R-bubskee lens                        | R lens                                      |
|----:|:--------|:-------------------------------------------------|:----------------------------------------------|:---------------------------------------------|:--------------------------------------|:--------------------------------------------|
| 300 | `D`     | D, D, etermine, Ｄ, ž, Д                          | ication, ND, DD, Dz, GD, Cannabis             | DD, DP, OD, GD, DT, uD                       | DD, OD, ND, AD, DT, DE                | TR, DE, Var, Loc, DD, DP                    |
| 301 | `ob`    | banning, dob, websocket, Dob, Av, dob            | Nog, Danilo, ff, rz, Nors, Fon                | dob, Dob, DOB, OB, odob, dob                 | dob, Pol, GD, DH, Haus, DK            | 庆祝, Tr, اش, Sty, 茶, Т                       |
| 302 | `ari`   | koncent, Zav, DE, zav, DO, js                    | Novi, Sari, ć, Usta, Zav, Bari                | Bari, Sari, Yuri, ć, Usta, kari              | ć, š, Zav, Sari, Ü, Bari              | С, ć, 庆祝, bes, 最近, sag                      |
| 303 | ` hu`   | awei, wach, hu, 배, weisen, Hu                    | awei, hu, Wir, wei, Hu, hong                  | awei, imu, 匈牙, 匈牙利, hu, hong                 | awei, Hu, hong, imu, wei, hu          | Braun, 销售, ik, ctor, 往, 庆祝                  |
| 304 | ` p`    | p, Professional, P, P, 萧, প                      | 尼泊尔, yak, 藏族, 克罗地亚, 青海, 维吾尔                   | 尼泊尔, Nepal, 藏族, Nep, österreich, 青海省         | 尼泊尔, 藏族, Nd, 青海, Nepal, Кыргыз        | Nd, 演, 升, 往, ns, 收入                         |
| 305 | `uko`   | level, thesis, ledo, gripping, ysters, ordinated | raspberry, kul, yak, muz, dildo, puk          | yak, 彝族, Kok, Pok, Uganda, Kuk               | kul, Ку, yak, 尼泊尔, sik, Кыргыз        | Ку, kul, 滋, Kok, 八个, sustained              |
| 306 | ` vah`  | s, v, g, h, vah, c                               | vah, vah, Mah, pah, Lah, Pah                  | vah, Mah, vah, mah, veh, wah                 | vah, Mah, vah, 马云, mh, ih             | Bh, s, к, v, F, U                           |
| 307 | ` vu`   | vu, v, p, Vu, V, 我们                              | Vu, Vu, vu, vu, uu, llu                       | Vu, Vu, vu, uu, vu, uu                       | Vu, Vu, vu, VV, wu, vu                | 鸟, vy, За, Bu, v, П                         |
| 308 | ` kob`  | al, v, kob, bi, dom, Kob                         | kob, kj, cob, lte, dk, жет                    | KAB, kb, kob, cob, kb, 王建                    | cob, 寨, kb, kj, kob, kah              | v, д, C, ac, el, og                         |
| 309 | `ala`   | unched, ugh, v, 过夜, е, 知名的                       | Sala, 면서, stal, wadah, Leite, Compra          | Sala, dengan, bale, Pala, v, Kov             | dengan, Sob, spill, sustent, ki, Khan | 邢, unexpected, 西安, Mend, Jenkins, Col       |
| 310 | ` t`    | t, sk, T, T, t, sur                              | uti, uye, 受教育, owi, usi, ikt                  | 扶贫, 入境, afric, africa, MT, vt                | т, usi, 喀, iban, uye, t               | migr, missionaries, 基, 家人, 会儿, ng           |
| 311 | `eli`   | Kov, EM, VAT, v, 特殊, 协                           | bong, dong, jel, Conti, Elet, abl             | Elet, Mati, Pani, Elektr, Tel, kob           | abl, Elet, nii, listrik, ki, Elektr   | Mend, Tel, wood, 安装, abrupt, Kov            |
| 312 | ` suk`  | ta, suk, cess, Kloster, 评价指标, Suk                | suk, elight, muk, buk, powdered, ovic         | Suk, suk, elight, ruk, Duk, Suc              | suk, elight, Suk, awe, ule, aj        | elight, 门, 套, CEED, 划, 夫                    |
| 313 | ` tu`   | Tu, tu, Tu, Kel, اريخ, onto                      | Tu, tu, Tu, Martino, tus, Thu                 | Tu, Tu, tu, tu, Ku, TU                       | Tu, tu, tu, Tu, qt, TU                | qe, 가요, sist, mart, val, э                  |
| 314 | ` dar`  | Dar, dar, 隅, v, sh, liễu                         | dar, dar, trat, Dar, ftar, ダー                 | Dar, 达尔, idar, dar, igo, Dar                 | 激光, idar, igo, shan, Dar, Dar         | az, redd, igo, 寸, ont, 仕                    |
| 315 | `ak`    | sh, مام, 卫生, sha, nowledge, ta                   | da, sha, las, nak, w, fen                     | skin, Fak, nak, amak, door, rak              | sha, las, dy, sh, shan, da            | aj, 主任, dy, ovic, sha, news                 |
| 316 | `una`   | Sus, 沃, vak, sü, irement, 无锡                     | Guinea, Tanzania, Muham, Abdul, Mala, Афри    | Guinea, frican, Kun, african, Africans, Sund | Kun, Abdul, Guinea, ihre, Kum, Kw     | earth, Kh, 勋, 다, 晓得, Abdul                  |
| 317 | ` lo`   | Lo, lo, mor, Lo, oped, lắng                      | mos, Rio, rio, Loja, condo, ff                | Lon, Rio, Loa, 李家, Lola, Lo                  | 洛, Lo, dao, โซ, ld, ff                | 最, 赵, LD, Angeles, ff, Lo                   |
| 318 | ` soc`  | soc, Soc, a, ra, jaht, 文化                        | soc, lc, warz, soc, 海信, nicas                 | SOC, Soc, soc, soc, ric, oc                  | SOC, soc, ric, rc, lc, ra             | ra, ких, ot, ł, 上, de                       |
| 319 | `a`     | t, tub, por, frican, Man, Bast                   | coca, Peru, peru, Boliv, Alam, ente           | coca, Peru, 社长, Ecuador, Boliv, coral        | coca, Boliv, oca, Las, Peru, peru     | 轿, Prop, Де, morph, Про, De                 |
| 320 | `:`     | 的四, 有四, Vu, namely, kub, obic                    | Mà, Ukraine, za, Nicolás, Channels, Gòn       | Viz, 通的, è, RequestContext, são, Dar         | RequestContext, cél, bú, Coc, Si, Tab | 的名, UN, apply, 的地, curring, 始终坚持            |
| 321 | ` hu`   | п, p, پ, Hu, p, پ                                | hu, bh, bolo, nen, tek, mik                   | hu, Hu, Hu, bolo, Hindu, Garuda              | hu, Hu, hh, bh, bolo, Hu              | ce, ist, tal, cho, gener, como              |
| 322 | ` tel`  | Tel, tel, ส, Tel, tel, TEL                       | Tel, iste, ate, ene, ae, ated                 | Tel, TEL, TEL, tel, Tel, te                  | Tel, abor, TEL, ence, ocal, ypes      | ите, ds, ene, Tel, ence, io                 |
| 323 | `ag`    | una, ging, m, g, 子的, une                         | ines, nic, ale, rag, ined, ug                 | rag, dg, dag, Teg, ag, ging                  | rag, dg, ga, ag, ines, gi             | reement, ale, п, 子的, els, ined              |
| 324 | `aze`   | vac, aze, tub, quaint, su, 沪                     | ĺ, zze, haute, свети, gaze, haze              | aze, AZ, gez, ze, gaze, ige                  | zer, zy, haute, AZ, ige, zen          | 高的, Ma, mạnh, ige, 村, Se                    |
| 325 | ` hu`   | Tel, 电话, hn, p, cob, tel                         | Hu, bh, mik, Garuda, hu, mala                 | Hindu, Garuda, Hu, hu, bh, HU                | Hu, hu, Hindu, bh, Kh, hn             | 带动, irth, Fe, ese, Param, قدر               |
| 326 | ` val`  | a, val, 他为, Val, ores, VAL                       | utions, itative, yect, ergy, ication, aysia   | val, aval, Val, atility, uar, jal            | uar, t, iance, vl, ve, le             | T, 公元, V, od, 杨, ge                         |
| 327 | `ure`   | value, 值, 的值, Value, values, conomic             | она, asure, quence, hic, val, الخاص           | asure, value, e, a, ver, values              | e, values, val, ns, UR, value         | asure, h, UR, e, ye, ur                     |
| 328 | ` na`   | utilus, resh, na, val, stronie, nề               | oda, คา, Cau, sono, Maha, yan                 | son, ナ, Na, Mona, Nou, Naomi                 | sono, utilus, ni, 喇, ナ, ava           | son, mens, 袁, dif, qp, ucle                 |
| 329 | ` F`    | F, الز, z, z, z, F                               | फ, Fs, Ф, Fi, Fn, Х                           | PF, BF, Ф, Fs, Ф, xF                         | फ, xF, Ф, Fs, MF, FH                  | iao, iasco, ollower, الشه, 上访, func         |
| 330 | ` m`    | m, M, mass, 平米, Mass, alle                       | Md, gm, dm, aced, mM, kg                      | dm, mM, mmm, wm, zM, ission                  | dm, kg, ission, elt, mM, म            | m, kg, M, Leistung, olecules, 苏             |
| 331 | `oku`   | val, 合作社, valu, 瓦, emor, oku                     | mushroom, Бу, OU, rá, volcano, grandes        | oku, нашему, Mok, Mak, MacDonald, okane      | Pou, nour, kwa, Ма, dô, M             | Pou, inc, base, replen, หลาย, 几位            |
| 332 | ` hu`   | val, val, val, 谷, Val, hu                        | bh, Bh, Hu, Muh, Kh, Ethiopian                | bh, Hu, Bh, hu, Hindu, Muh                   | Hu, Kh, Bh, bh, HH, hu                | Bh, Param, Mor, respet, ini, Dur            |
| 333 | ` sad`  | Sad, Sad, sad, de, hya, ra                       | Sad, sad, Sad, sadness, osos, ucing           | Sad, Sad, SAD, ucing, sad, sadness           | Sad, ucing, onald, hana, oved, béo    | 레스, 같이, rawing, de, Increasing, ucing       |
| 334 | `ix`    | tures, i, g, s, m, x                             | si, ses, sin, tures, rx, сы                   | rx, dx, ix, x, ox, y                         | rx, xe, ox, si, y, xi                 | y, si, r, iii, sl, tures                    |
| 335 | `i`     | wa, 华, yan, 华为, hu, 度                            | ki, ni, ri, di, gi, andi                      | di, Xi, ni, IDX, gi, ci                      | ki, ni, gi, ci, Si, di                | yan, Он, Che, order, emi, Fernando          |
| 336 | ` lax`  | i, lax, oxy, g, a, m                             | lax, י, jax, ي, ยะ, en                        | lax, rx, ray, ي, LX, ax                      | ي, rx, i, י, Mex, hx                  | i, el, ي, י, O, k                           |
| 337 | `a`     | hu, hub, F, 疏, SAP, 低                            | ra, ys, ela, ella, Kurdistan, into            | xa, xa, lax, yna, Kh, XA                     | y, ma, Ma, indh, Tx, Kurdistan        | Che, orbit, into, orte, indh, 了一张           |
| 338 | `,`     | hu, hu, Hu, hub, Hu, pero                        | və, ketika, та, mir, thin, keď                | faj, che, hu, hut, Che, dela                 | və, pero, faj, monat, که, tapi        | animation, cic, 通信, ora, lux, daripada      |
| 339 | ` ro`   | ro, Ro, Ro, ro, ロ, ba                            | jo, bir, cu, vio, hair, ffset                 | eiro, iro, oi, IRO, ho, ero                  | jo, vec, e, ro, ль, RO                | ль, oi, ff, yx, ks, och                     |
| 340 | ` hu`   | val, val, Val, sad, VAL, val                     | bh, Bh, Hu, Muh, dh, ホ                        | bh, Bh, Hu, Garuda, Nh, hu                   | Hu, Bh, bh, hn, Kh, Phú               | пис, Spencer, irth, 我们也要, 整形, 않으면           |
| 341 | ` kob`  | aec, kob, ala, 再生能源, 子里, BAL                     | kob, ودية, atrice, artige, koz, 햇             | kob, kb, KAB, kb, OB, Bok                    | cid, cim, nao, kob, cident, eting     | д, 一个, 对, ito, et, v                        |
| 342 | `ala`   | t, t, т, ত, त, ت                                 | reunion, nél, 기도, Sala, attraction, Salle     | Sala, Lula, t, т, Bil, nơi                   | t, Bun, 있던, Tucker, tes, trava        | 新时代中国特色社会主义思想, Бу, sesuatu, ution, Cal, cup |
| 343 | ` lax`  | sa, lax, a, xa, vitality, а                      | lax, es, tures, י, mals, eness                | lax, nex, LX, jax, xa, ي                     | perience, ي, ngx, LX, nex, Ax         | i, ي, el, 徊, ngx, Rx                        |
| 344 | `a`     | hu, soc, 华为, SOC, tu, strap                      | grew, duas, grows, bend, 兩者, forc             | hai, ma, hu, soc, h, dich                    | dengan, beide, 慢慢的, ta, Jac, đối      | どちら, medicine, 比比, begge, ئيس, hai          |
| 345 | ` na`   | F, na, val, sad, F, resh                         | Pas, Ama, Mai, Pau, sono, Mala                | Na, Naomi, son, na, ナ, nei                   | 发起, Na, sono, Seit, son, Pas          | 发起, dif, 郑, son, 规格, Ze                     |
| 346 | ` ji`   | wa, 社会, ji, j, Ji, row                           | ji, Ji, jj, jy, jt, jl                        | ji, JI, ji, Ji, haji, Ги                     | ji, Ji, jj, jy, jin, gi               | fa, j, h, И, elder, f                       |
| 347 | ` p`    | p, п, 萧, seudo, Noel, cko                        | ended, pling, vp, pp, rp, oxic                | nP, kp, dp, bp, getP, pp                     | nP, qp, dp, ico, PP, resent           | ione, ico, rim, r, 洛斯, ilt                  |
| 348 | `uko`   | vah, wah, vase, vah, VH, Kok                     | Gong, feather, Hors, rug, Francois, raspberry | puk, Pek, Pio, Poco, vah, iki                | iki, Rosso, Rico, vele, mik, ENDO     | 七百, iseaux, feather, zeug, Tek, 第一书记        |
| 349 | ` e`    | ureka, 哼, levation, e, pon, e                    | ee, coe, ileen, ae, velop, ame                | cee, ee, eee, coe, Ea, ureka                 | ee, ileen, cee, zeb, vid, eee         | ither, E, opo, Cart, c, ileen               |
| 350 | ` cin`  | cin, ca, ematics, ematic, Cin, virtu             | cin, Cin, poved, atin, Bevor, slik            | cin, cin, Cin, cin, CIN, atin                | ucle, icles, cn, Erfol, cil, CIN      | ucle, 澈, ε, nan, ट, л                       |

report: /workspace/2026/gaberil/outputs/20261210T123501_00_extract_Qwen3.5-4B/report.md
