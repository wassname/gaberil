# Report from the saved extraction: Qwen/Qwen3.6-27B

why: save everything for Qwen3.6-27B, now with three nonsense-word sentences of the same shape: does the lens read count and change at made-up words too; resolve: nonsense sentences give as many topic reads as the real one = the reads come from the context and the sentence frame, not from the Gaberil words

- 64 blocks, width 5120; 5633 tokens in 15 prompts; lenses ['logit', 'J', 'J++']
- a read names a word when the word (or its plural or singular, any case) is among the top 20 word-like tokens by z-score
- prompts: `gaberil_ctx` = Anthropic's text then the Gaberil sentence, nothing else; `permuted_ctx*` = the same with the invented words in four other orders; `nonsense_ctx_*` = the same with every word replaced by a freshly made-up one; `gaberil_bare` = the sentence alone; `glossary_full` = a glossary of guessed meanings is put first (tests the lens only); `english_ctx` = Anthropic's text then an English sentence


## logit lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: nonsense (mean) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|-------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.38 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|       1 |             0.00 |            0.35 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|       2 |             0.00 |            0.38 |                    1 |                          0.75 |                     0.00 |                     1 |                    0 |
|       3 |             0.00 |            0.38 |                    1 |                          1.25 |                     0.33 |                     1 |                    0 |
|       4 |             0.00 |            0.38 |                    0 |                          0.50 |                     0.33 |                     1 |                    0 |
|       5 |             0.00 |            0.38 |                    1 |                          1.00 |                     0.33 |                     2 |                    0 |
|       6 |             0.00 |            0.35 |                    1 |                          0.75 |                     0.00 |                     1 |                    0 |
|       7 |             0.00 |            0.38 |                    1 |                          0.00 |                     0.00 |                     1 |                    1 |
|       8 |             0.00 |            0.38 |                    0 |                          0.00 |                     0.00 |                     0 |                    1 |
|       9 |             0.00 |            0.38 |                    0 |                          0.25 |                     0.33 |                     0 |                    0 |
|      10 |             0.00 |            0.38 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|      11 |             0.00 |            0.35 |                    0 |                          0.50 |                     0.33 |                     0 |                    0 |
|      12 |             0.00 |            0.27 |                    0 |                          0.50 |                     0.67 |                     0 |                    0 |
|      13 |             0.00 |            0.27 |                    1 |                          0.50 |                     0.67 |                     0 |                    0 |
|      14 |             0.00 |            0.23 |                    2 |                          0.50 |                     0.33 |                     1 |                    0 |
|      15 |             0.00 |            0.23 |                    2 |                          1.50 |                     0.33 |                     0 |                    0 |
|      16 |             0.00 |            0.31 |                    1 |                          1.00 |                     0.00 |                     0 |                    0 |
|      17 |             0.00 |            0.35 |                    1 |                          0.75 |                     0.00 |                     0 |                    0 |
|      18 |             0.00 |            0.31 |                    1 |                          1.25 |                     0.00 |                     0 |                    0 |
|      19 |             0.00 |            0.27 |                    1 |                          1.25 |                     0.33 |                     0 |                    0 |
|      20 |             0.00 |            0.31 |                    1 |                          1.00 |                     0.33 |                     0 |                    0 |
|      21 |             0.00 |            0.27 |                    1 |                          1.25 |                     0.67 |                     0 |                    0 |
|      22 |             0.00 |            0.31 |                    1 |                          1.75 |                     0.67 |                     0 |                    0 |
|      23 |             0.25 |            0.27 |                    1 |                          1.75 |                     0.67 |                     0 |                    0 |
|      24 |             0.06 |            0.23 |                    2 |                          1.50 |                     0.67 |                     1 |                    0 |
|      25 |             0.00 |            0.19 |                    1 |                          1.00 |                     0.33 |                     1 |                    2 |
|      26 |             0.06 |            0.15 |                    1 |                          1.25 |                     0.67 |                     0 |                    2 |
|      27 |             0.19 |            0.12 |                    1 |                          1.25 |                     0.33 |                     0 |                    1 |
|      28 |             0.25 |            0.12 |                    0 |                          1.00 |                     0.33 |                     0 |                    1 |
|      29 |             0.25 |            0.08 |                    1 |                          0.75 |                     0.67 |                     0 |                    1 |
|      30 |             0.19 |            0.12 |                    1 |                          0.25 |                     0.67 |                     0 |                    0 |
|      31 |             0.12 |            0.12 |                    1 |                          0.25 |                     0.33 |                     0 |                    0 |
|      32 |             0.06 |            0.12 |                    1 |                          0.50 |                     0.33 |                     0 |                    1 |
|      33 |             0.06 |            0.15 |                    1 |                          0.50 |                     0.33 |                     0 |                    0 |
|      34 |             0.06 |            0.15 |                    0 |                          0.75 |                     0.67 |                     0 |                    0 |
|      35 |             0.12 |            0.19 |                    1 |                          0.50 |                     1.00 |                     0 |                    0 |
|      36 |             0.25 |            0.31 |                    1 |                          0.50 |                     1.00 |                     0 |                    0 |
|      37 |             0.19 |            0.27 |                    1 |                          0.25 |                     0.67 |                     0 |                    0 |
|      38 |             0.19 |            0.31 |                    2 |                          0.50 |                     1.00 |                     0 |                    1 |
|      39 |             0.25 |            0.31 |                    2 |                          1.00 |                     1.67 |                     0 |                    1 |
|      40 |             0.12 |            0.23 |                    3 |                          1.25 |                     1.00 |                     0 |                    0 |
|      41 |             0.00 |            0.27 |                    1 |                          1.50 |                     1.33 |                     1 |                    0 |
|      42 |             0.06 |            0.23 |                    1 |                          1.00 |                     1.00 |                     1 |                    1 |
|      43 |             0.06 |            0.23 |                    1 |                          1.00 |                     1.00 |                     0 |                    0 |
|      44 |             0.12 |            0.23 |                    1 |                          1.00 |                     1.33 |                     0 |                    0 |
|      45 |             0.06 |            0.12 |                    1 |                          0.75 |                     1.00 |                     1 |                    0 |
|      46 |             0.00 |            0.12 |                    1 |                          1.00 |                     1.00 |                     1 |                    0 |
|      47 |             0.06 |            0.12 |                    1 |                          1.00 |                     1.33 |                     0 |                    0 |
|      48 |             0.00 |            0.08 |                    1 |                          0.75 |                     2.00 |                     0 |                    1 |
|      49 |             0.06 |            0.08 |                    0 |                          0.50 |                     1.00 |                     0 |                    1 |
|      50 |             0.06 |            0.12 |                    1 |                          0.25 |                     0.67 |                     0 |                    1 |
|      51 |             0.06 |            0.12 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      52 |             0.00 |            0.00 |                    1 |                          0.00 |                     0.00 |                     0 |                    1 |
|      53 |             0.00 |            0.00 |                    0 |                          0.25 |                     0.00 |                     1 |                    0 |
|      54 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     1 |                    0 |
|      55 |             0.00 |            0.04 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      56 |             0.00 |            0.00 |                    0 |                          0.50 |                     0.00 |                     0 |                    0 |
|      57 |             0.00 |            0.00 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      58 |             0.00 |            0.00 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      59 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      60 |             0.00 |            0.00 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      61 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    1 |
|      62 |             0.00 |            0.00 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      63 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |

## J lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: nonsense (mean) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|-------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.31 |                    1 |                          1.00 |                     0.00 |                     1 |                    0 |
|       1 |             0.00 |            0.23 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       2 |             0.00 |            0.27 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|       3 |             0.00 |            0.35 |                    1 |                          0.75 |                     0.00 |                     2 |                    0 |
|       4 |             0.00 |            0.35 |                    2 |                          1.75 |                     0.00 |                     1 |                    0 |
|       5 |             0.00 |            0.27 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       6 |             0.00 |            0.38 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       7 |             0.00 |            0.27 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       8 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       9 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      10 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      11 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      12 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      13 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      14 |             0.00 |            0.23 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      15 |             0.00 |            0.27 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      16 |             0.00 |            0.27 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      17 |             0.00 |            0.27 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      18 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      19 |             0.00 |            0.27 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      20 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|      21 |             0.00 |            0.27 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      22 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      23 |             0.00 |            0.31 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      24 |             0.00 |            0.27 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      25 |             0.00 |            0.35 |                    0 |                          0.50 |                     0.00 |                     0 |                    0 |
|      26 |             0.00 |            0.38 |                    0 |                          0.50 |                     0.00 |                     0 |                    0 |
|      27 |             0.00 |            0.38 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      28 |             0.00 |            0.27 |                    1 |                          0.25 |                     0.00 |                     0 |                    0 |
|      29 |             0.00 |            0.31 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      30 |             0.00 |            0.35 |                    0 |                          0.25 |                     0.00 |                     1 |                    0 |
|      31 |             0.00 |            0.31 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      32 |             0.00 |            0.27 |                    0 |                          0.25 |                     0.00 |                     1 |                    0 |
|      33 |             0.00 |            0.31 |                    0 |                          0.25 |                     0.00 |                     1 |                    0 |
|      34 |             0.06 |            0.38 |                    1 |                          0.25 |                     0.00 |                     1 |                    1 |
|      35 |             0.12 |            0.38 |                    1 |                          0.00 |                     0.00 |                     0 |                    1 |
|      36 |             0.12 |            0.46 |                    0 |                          0.00 |                     0.00 |                     0 |                    1 |
|      37 |             0.12 |            0.42 |                    0 |                          0.25 |                     0.00 |                     0 |                    1 |
|      38 |             0.19 |            0.42 |                    0 |                          0.25 |                     0.00 |                     0 |                    1 |
|      39 |             0.12 |            0.46 |                    1 |                          0.00 |                     0.33 |                     0 |                    2 |
|      40 |             0.12 |            0.46 |                    1 |                          0.25 |                     0.33 |                     0 |                    0 |
|      41 |             0.12 |            0.46 |                    1 |                          0.25 |                     0.33 |                     0 |                    0 |
|      42 |             0.19 |            0.46 |                    1 |                          0.25 |                     0.33 |                     0 |                    0 |
|      43 |             0.19 |            0.38 |                    1 |                          0.25 |                     0.00 |                     0 |                    1 |
|      44 |             0.12 |            0.38 |                    1 |                          0.50 |                     0.67 |                     0 |                    1 |
|      45 |             0.06 |            0.35 |                    2 |                          0.50 |                     0.33 |                     0 |                    2 |
|      46 |             0.06 |            0.27 |                    2 |                          0.50 |                     1.33 |                     1 |                    2 |
|      47 |             0.06 |            0.27 |                    2 |                          0.25 |                     0.00 |                     0 |                    1 |
|      48 |             0.06 |            0.27 |                    2 |                          0.25 |                     0.00 |                     0 |                    1 |
|      49 |             0.06 |            0.27 |                    2 |                          0.25 |                     0.00 |                     0 |                    1 |
|      50 |             0.06 |            0.35 |                    2 |                          0.50 |                     0.00 |                     0 |                    3 |
|      51 |             0.06 |            0.19 |                    1 |                          0.25 |                     0.00 |                     0 |                    0 |
|      52 |             0.00 |            0.15 |                    0 |                          0.75 |                     0.00 |                     0 |                    0 |
|      53 |             0.00 |            0.08 |                    0 |                          0.25 |                     0.33 |                     0 |                    0 |
|      54 |             0.00 |            0.12 |                    0 |                          0.25 |                     0.67 |                     0 |                    0 |
|      55 |             0.00 |            0.08 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      56 |             0.00 |            0.04 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      57 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      58 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      59 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      60 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      61 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      62 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |

## J++ lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: nonsense (mean) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|-------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.04 |                    0 |                          0.50 |                     0.33 |                     1 |                    1 |
|       1 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|       2 |             0.00 |            0.42 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       3 |             0.00 |            0.65 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       4 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.33 |                     0 |                    1 |
|       5 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       6 |             0.00 |            0.54 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|       7 |             0.00 |            0.46 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       8 |             0.00 |            0.42 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|       9 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      10 |             0.00 |            0.62 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      11 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      12 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      13 |             0.00 |            0.69 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      14 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      15 |             0.00 |            0.62 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      16 |             0.00 |            0.65 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      17 |             0.00 |            0.62 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      18 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      19 |             0.00 |            0.62 |                    0 |                          0.50 |                     0.00 |                     0 |                    0 |
|      20 |             0.06 |            0.35 |                    1 |                          0.75 |                     0.00 |                     0 |                    0 |
|      21 |             0.06 |            0.38 |                    1 |                          0.75 |                     0.67 |                     0 |                    0 |
|      22 |             0.06 |            0.42 |                    1 |                          1.00 |                     0.00 |                     0 |                    1 |
|      23 |             0.44 |            0.31 |                    1 |                          0.75 |                     0.67 |                     0 |                    0 |
|      24 |             0.38 |            0.27 |                    1 |                          0.75 |                     0.00 |                     0 |                    0 |
|      25 |             0.25 |            0.42 |                    1 |                          0.75 |                     0.67 |                     0 |                    0 |
|      26 |             0.19 |            0.46 |                    1 |                          0.75 |                     0.33 |                     0 |                    0 |
|      27 |             0.25 |            0.42 |                    1 |                          1.00 |                     0.67 |                     0 |                    1 |
|      28 |             0.19 |            0.58 |                    0 |                          0.75 |                     0.33 |                     0 |                    0 |
|      29 |             0.31 |            0.42 |                    1 |                          0.75 |                     0.67 |                     0 |                    1 |
|      30 |             0.00 |            0.54 |                    0 |                          0.25 |                     0.33 |                     0 |                    0 |
|      31 |             0.00 |            0.54 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|      32 |             0.00 |            0.54 |                    0 |                          0.50 |                     0.33 |                     0 |                    0 |
|      33 |             0.00 |            0.62 |                    0 |                          0.50 |                     0.33 |                     0 |                    1 |
|      34 |             0.06 |            0.58 |                    1 |                          0.25 |                     0.67 |                     0 |                    1 |
|      35 |             0.31 |            0.46 |                    2 |                          0.50 |                     1.00 |                     0 |                    2 |
|      36 |             0.25 |            0.54 |                    1 |                          0.25 |                     0.67 |                     0 |                    0 |
|      37 |             0.31 |            0.62 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|      38 |             0.25 |            0.58 |                    2 |                          0.50 |                     0.67 |                     0 |                    1 |
|      39 |             0.31 |            0.38 |                    3 |                          1.00 |                     1.33 |                     0 |                    0 |
|      40 |             0.31 |            0.46 |                    2 |                          1.75 |                     1.33 |                     0 |                    1 |
|      41 |             0.38 |            0.69 |                    2 |                          0.50 |                     0.67 |                     0 |                    0 |
|      42 |             0.44 |            0.42 |                    3 |                          2.00 |                     1.33 |                     0 |                    0 |
|      43 |             0.31 |            0.38 |                    3 |                          1.50 |                     1.67 |                     0 |                    0 |
|      44 |             0.31 |            0.42 |                    3 |                          1.75 |                     2.33 |                     0 |                    0 |
|      45 |             0.31 |            0.38 |                    3 |                          1.75 |                     3.33 |                     0 |                    0 |
|      46 |             0.19 |            0.46 |                    2 |                          1.75 |                     2.33 |                     0 |                    0 |
|      47 |             0.12 |            0.54 |                    2 |                          1.25 |                     3.67 |                     0 |                    0 |
|      48 |             0.06 |            0.50 |                    3 |                          1.50 |                     3.00 |                     0 |                    0 |
|      49 |             0.06 |            0.46 |                    2 |                          1.00 |                     0.33 |                     0 |                    0 |
|      50 |             0.12 |            0.62 |                    1 |                          0.25 |                     0.67 |                     0 |                    1 |
|      51 |             0.00 |            0.50 |                    2 |                          0.00 |                     1.00 |                     0 |                    1 |
|      52 |             0.00 |            0.62 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      53 |             0.00 |            0.54 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|      54 |             0.00 |            0.58 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      55 |             0.00 |            0.35 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      56 |             0.00 |            0.35 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      57 |             0.00 |            0.42 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      58 |             0.00 |            0.54 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      59 |             0.00 |            0.08 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      60 |             0.00 |            0.04 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      61 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      62 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |

## Pooled over the blocks where the glossary check works best

For each lens, the blocks whose glossary check is at least half of its best value. Reads are pooled over those blocks.

Number of the 18 invented content words whose pooled read names a word of the English reasoning.

| lens   | blocks        |   gaberil_ctx | permuted, each of 4   | nonsense words, each   |   gaberil_bare |   bread words, gaberil_ctx |   glossary_full |
|:-------|:--------------|--------------:|:----------------------|:-----------------------|---------------:|---------------------------:|----------------:|
| logit  | 23 to 44 (13) |             2 | 1, 1, 2, 1            | 0, 2, 1                |              0 |                          0 |               4 |
| J      | 35 to 44 (10) |             1 | 0, 0, 0, 0            | 0, 1, 0                |              0 |                          1 |               2 |
| J++    | 23 to 45 (16) |             3 | 1, 2, 2, 1            | 0, 3, 1                |              0 |                          0 |               8 |

### Which words were named: slot:word → token (rank)

- logit, gaberil_ctx: 15:valure→value (5); 24:kobala→count (7)
- logit, permuted_ctx: 6:valure→Value (10)
- logit, permuted_ctx_2: 28:kobala→numbers (8)
- logit, permuted_ctx_3: 24:laxa→count (10); 27:soca→change (14)
- logit, permuted_ctx_4: 20:valure→Value (19)
- logit, nonsense_ctx_1: none
- logit, nonsense_ctx_2: 11:fife→Five (2); 24:tukuzo→count (3)
- logit, nonsense_ctx_3: 11:solu→problems (4)
- logit, gaberil_bare: none
- logit, glossary_full: 2:puko→Count (7); 7:suk→return (1); 20:sadixi→Fixed (4); 28:puko→count (7)
- J, gaberil_ctx: 25:laxa→change (5)
- J, permuted_ctx: none
- J, permuted_ctx_2: none
- J, permuted_ctx_3: none
- J, permuted_ctx_4: none
- J, nonsense_ctx_1: none
- J, nonsense_ctx_2: 24:tukuzo→Counts (18)
- J, nonsense_ctx_3: none
- J, gaberil_bare: none
- J, glossary_full: 7:suk→return (9); 20:sadixi→Fixed (2)
- J++, gaberil_ctx: 15:valure→value (2); 24:kobala→Counts (3); 25:laxa→Change (2)
- J++, permuted_ctx: 6:valure→value (2)
- J++, permuted_ctx_2: 11:valure→values (1); 28:kobala→Numbers (2)
- J++, permuted_ctx_3: 24:laxa→Counts (18); 27:soca→change (6)
- J++, permuted_ctx_4: 20:valure→values (4)
- J++, nonsense_ctx_1: none
- J++, nonsense_ctx_2: 11:fife→Five (3); 24:tukuzo→Count (2); 27:ro→Five (11)
- J++, nonsense_ctx_3: 24:numore→Number (10)
- J++, gaberil_bare: none
- J++, glossary_full: 2:puko→COUNT (4); 5:kobala→doesnt (19); 7:suk→return (5); 13:telagaze→SAMPLE (13); 15:valure→values (5); 20:sadixi→Fixed (1); 21:laxa→Grid (3); 30:cin→Five (1)

## The Gaberil sentence token by token (`gaberil_ctx`, pooled over the same blocks)

|   # | token   | logit lens                                               | J lens                                                | J++ lens                                      |
|----:|:--------|:---------------------------------------------------------|:------------------------------------------------------|:----------------------------------------------|
| 300 | `D`     | 햄, الملك, isha, الافت, ToUpper, 精致                       | Д, Dé, Dj, Đ, Đ, Di                                   | Д, DE, д, DM, xD, IED                         |
| 301 | `ob`    | الروسية, pess, らく, liquid, ORD, Liquid                   | Rusia, č, az, Polonia, Polski, Polska                 | 匈牙利, Polski, DOB, Russian, Д, Pol             |
| 302 | `ari`   | ighter, ustizia, quedó, 纯电动, 雅阁, plier                   | Bari, Nepal, Sari, Beirut, Pune, Devi                 | Nepal, Bari, Haj, Tari, 尼泊尔, ći               |
| 303 | ` hu`   | camar, Oi, 产品在, muc, 你在, الرا                            | Hola, Hola, Uzbek, Tanz, Hau, Tanzania                | Hola, Hola, Tanzania, Hr, Hü, Dj              |
| 304 | ` p`    | Seb, Seb, различ, 물을, ater, 你也                           | duo, gud, nang, bak, tur, hte                         | wp, gp, Hp, ump, Hp, yp                       |
| 305 | `uko`   | ptions, 션, الديمقراطية, راطية, RAFT, والتنمية            | kite, aerial, Udara, jungle, airborne, bron           | lucht, luft, udara, 在空中, parachute, الهواء    |
| 306 | ` vah`  | lĩnh, mutation, ocabulary, العليا, rschein, sah          | Vad, Venezia, Vish, yah, Veh, editary                 | VN, vah, editary, bey, Vad, frem              |
| 307 | ` vu`   | ctor, illaume, azza, organizations, erbung, ерб          | vu, Vu, Savo, Vuex, Vu, Ville                         | vu, vu, Vu, vv, Vu, vc                        |
| 308 | ` kob`  | ά, минист, dul, із, モチ, 掸                                | kob, ik, ni, lor, kub, ah                             | Kab, KAB, kab, kob, kab, Kab                  |
| 309 | `ala`   | culate, Mocks, istribution, colm, كة, е                  | Angola, Santos, Madagascar, frican, African, Congo    | frican, Angola, 南非, Sudan, 彝族, african        |
| 310 | ` t`    | Elisa, revital, 秘书长, inez, vocabulary, snd               | boliv, lang, lang, Boliv, 语的, 鸟语                      | boliv, Kurdish, Boliv, 鸟语, 语的, LANG           |
| 311 | `eli`   | wander, Banjarmasin, Gorontalo, רק, organisation, سلمان  | oli, Lanka, Tea, Pradesh, Kashmir, Bali               | Hyderabad, Pradesh, oli, Indian, petrol, Bali |
| 312 | ` suk`  | 조합, モチ, прошел, Foreground, perience, Sẽ                 | ruk, buk, Shak, atak, aku, rik                        | SU, Suk, ruk, annya, kle, uan                 |
| 313 | ` tu`   | οποί, 움직, 語る, biblio, variations, використ               | Tu, Hau, TU, Tou, Ut, Yu                              | TU, TU, Tu, uu, tu, トゥ                        |
| 314 | ` dar`  | ri, u, ivate, lington, gregate, illo                     | DDR, lands, lo, ination, Demir, Damascus              | DDR, Dara, terror, Demir, ды, դ               |
| 315 | `ak`    | nouv, живе, 쇠, четыре, 情人节, 翡                            | orc, Khal, Timur, Kabul, Afghan, Hussein              | arak, рак, Khal, Hasan, Kak, orc              |
| 316 | `una`   | agara, ecessary, IENTO, ñado, evoluzione, Detailed       | Nusa, Papua, Sulawesi, Kenya, Juliana, Goa            | Uganda, JAVA, Kalimantan, Papua, Nusa, Lanka  |
| 317 | ` lo`   | ї, estring, imestone, abyrinth, ются, ïc                 | Luo, vin, zio, ck, jo, ado                            | LO, Lago, L, o, 전북, Luo                       |
| 318 | ` soc`  | u, ل, いる, it, ない, ا                                      | en, 니다, s, soc, o, ا                                  | soc, SOC, social, soci, SOC, soc              |
| 319 | `a`     | 小伙, 翡, leta, combin, yyyyMMdd, стабили                   | Ethiopia, Ecuador, Costa, orc, coral, Congo           | coca, soc, Fiji, Ecuador, Afro, tropical      |
| 320 | `:`     | ABCDEFGHIJKLMNOPQRSTUVWXYZ, olds, の原因, 以下几点, 机柜, 一是要     | sobre, Cela, медицина, Sache, Onde, nous              | 以下几点, 啊啊, 叽, 有关于, berikut, 關於                 |
| 321 | ` hu`   | ulette, 양, льные, 应用软件, 甜美的, geprägt                     | Homo, chu, Hu, Chu, Mondo, sapi                       | Homo, HU, HU, Hu, Chu, Hv                     |
| 322 | ` tel`  | ene, Rope, ings, знать, diri, Ic                         | ues, ium, ene, ial, te, ige                           | TEL, informar, itel, te, TE, 告知               |
| 323 | `ag`    | ypsy, ation, ourmet, oo, gy, 률                           | ging, gy, raf, ues, deg, ug                           | eg, ged, ging, gy, ag, ug                     |
| 324 | `aze`   | 끔, 이션, 淡薄, сть, ază, conomy                              | zh, ază, zt, 끔, amento, Zh                            | zt, 끔, ze, zh, z, ז                           |
| 325 | ` hu`   | sensory, yang, 时报, carbonate, OTE, 厌氧                    | HUT, lizard, hipp, turtle, Martian, 星际                | hipp, clan, 星际, HUT, Clan, llama              |
| 326 | ` val`  | ner, 和创新, ian, yang, ίσ, ians                            | VAL, VAL, 倾城, amic, ant, itarian                      | VAL, VAL, amic, ват, ヴァ, v                    |
| 327 | `ure`   | ază, 數字, oft, góc, value, utra                           | aux, aus, eu, e, erde, iu                             | e, value, le, a, alue, o                      |
| 328 | ` na`   | протяжении, ighbour, ighbours, utilus, trebui, początku  | nga, Nueva, Mara, Nya, Nd, nav                        | NA, NA, ナ, na, Na, ughty                      |
| 329 | ` F`    | при, І, bei, Eh, 作用的, É                                  | Ф, ფ, функци, ফ, Fonction, Funktion                   | Func, Ф, Function, F, func, Funktion          |
| 330 | ` m`    | 然是, 其事, 着自己, istry, Pues, onto                           | mM, ortal, අ, irt, Mp, amid                           | mt, mM, м, mmm, М, zM                         |
| 331 | `oku`   | NZ, ambique, reformas, innovations, turquoise, Doug      | Fiji, Samoa, Papua, 屿, Guam, Honolulu                 | Fiji, Papua, 沖縄, awaii, Maluku, reef          |
| 332 | ` hu`   | iliyor, elsing, estabilidad, 应用软件, direction, 被告知        | Hu, Chu, hu, chu, Yu, Guadal                          | HU, HU, Hu, HB, H, hsi                        |
| 333 | ` sad`  | vertisement, agascar, istribution, etermin, inburgh, ULT | サ, ala, vertisement, bais, ra, aki                    | サ, SAD, SID, SA, uced, SED                    |
| 334 | `ix`    | Coord, 곤, Compound, gad, proper, chantier                | xe, es, x, meng, sat, xes                             | x, sx, xe, X, dx, xr                          |
| 335 | `i`     | ruit, ennes, 它与, acz, gue, utzt                          | lors, Dei, zu, bei, auf, lei                          | di, pri, xi, Ý, Ci, ği                        |
| 336 | ` lax`  | perience, nums, da, 的缘故, 竺, som                          | xe, ra, dx, dir, lx, er                               | 雷克萨斯, LX, dx, lx, tax, hx                     |
| 337 | `a`     | 位置, 的位置, ҳои, での, 瞳孔, 贱                                  | xe, 之时, Location, Zul, location, Cach                 | LX, Location, XA, 位置, lx, 的位置                 |
| 338 | `,`     | но, decimals, 特别是在, namely, 尤其是在, 唯物主义                   | mengumumkan, mais, horas, Luego, ल, tandis            | da, lx, xe, LX, 哩, crimson                    |
| 339 | ` ro`   | 災, الجام, kein, espacial, spatial, 潛                     | rover, oth, anne, zio, oz, ń                          | RO, rover, ستراليا, ORO, ARO, РО              |
| 340 | ` hu`   | then, Then, Then, 希望, esperanza, подразделения           | hu, chu, є, hv, mkdir, ฮ                              | HU, HU, Hu, 贮存, Chu, 他将                       |
| 341 | ` kob`  | ehler, cellar, 的伤害, 的整体, に入れ, に入れる                       | kob, ik, ceb, koper, ate, assist                      | kob, kob, OB, co, 协办, UICollectionViewCell    |
| 342 | `ala`   | culate, щик, menghitung, measure, Galleria, 计数           | conte, pela, della, Conta, delle, contador            | 计数, شمار, Counts, Cala, Rica, zählen          |
| 343 | ` lax`  | moi, da, sa, tersebut, i, ure                            | eria, LX, daki, aed, xes, potency                     | L, lix, LX, 雷克萨斯, lx, LEX                     |
| 344 | `a`     | divides, Просмотров, 用刀, membag, slopes, afterward       | ampilan, liens, purchase, Cambio, change, cambiamento | da, Change, change, liens, 变动, 改变的            |
| 345 | ` na`   | behalf, sul, ことで, 个专业, bo, hoops                         | Mara, Hau, nin, nav, Carson, Nia                      | NA, NA, Nak, Ná, Nas, Na                      |
| 346 | ` ji`   | finished, 네, 绿, 十一届, 綠, yang                             | iji, 寿司, 武士, Yoshi, jade, jm                          | iji, JI, Clone, Ji, 创客, ji                    |
| 347 | ` p`    | antaranya, 能在, 发生变更, 出血, 不正当, 的方式来                       | cambi, ú, mudança, pis, changement, Veränderung       | nP, cambiamento, getP, PP, gp, onChange       |
| 348 | `uko`   | naturais, 白羊, Companies, числи, extends, 企业主             | enlisted, Tako, Wyd, risen, anterior, ascend          | בפ, sak, Pete, Polo, ascend, Pinto            |
| 349 | ` e`    | 乎, iong, anei, 夏威夷, tendon, stunning                     | Э, Ei, zzo, Esse, eb, Xe                              | エ, EEEE, xE, e, eee, ej                       |
| 350 | ` cin`  | auditory, accord, rollable, ه, laufen, 对角                | nen, ici, ucle, 데, zapat, bici                        | cin, CN, cin, Crist, hermano, nen             |

report: /workspace/2026/gaberil/outputs/20261210T043927Z_00_extract_d8c509/20261210T043946_00_extract_Qwen3.6-27B/report.md
