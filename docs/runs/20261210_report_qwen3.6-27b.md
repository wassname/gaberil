# Report from the saved extraction: Qwen/Qwen3.6-27B

why: save everything for Qwen3.6-27B: residuals and reads at every token, block and lens for 12 prompts, including four other word orders as a null; resolve: later tables come from these files with no new run

- 64 blocks, width 5120; 4576 tokens in 12 prompts; lenses ['logit', 'J', 'J++']
- a read names a word when the word (or its plural or singular, any case) is among the top 20 word-like tokens by z-score
- prompts: `gaberil_ctx` = Anthropic's text then the Gaberil sentence, nothing else; `permuted_ctx*` = the same with the invented words in four other orders; `gaberil_bare` = the sentence alone; `glossary_full` = a glossary of guessed meanings is put first (tests the lens only); `english_ctx` = Anthropic's text then an English sentence


## logit lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.38 |                    0 |                          0.25 |                     0 |                    0 |
|       1 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|       2 |             0.00 |            0.38 |                    0 |                          0.25 |                     1 |                    0 |
|       3 |             0.00 |            0.38 |                    1 |                          1.25 |                     1 |                    0 |
|       4 |             0.00 |            0.38 |                    0 |                          0.50 |                     1 |                    0 |
|       5 |             0.00 |            0.38 |                    1 |                          1.00 |                     2 |                    0 |
|       6 |             0.00 |            0.35 |                    1 |                          0.75 |                     1 |                    1 |
|       7 |             0.00 |            0.38 |                    1 |                          0.00 |                     1 |                    1 |
|       8 |             0.00 |            0.38 |                    0 |                          0.00 |                     0 |                    1 |
|       9 |             0.00 |            0.38 |                    0 |                          0.25 |                     0 |                    0 |
|      10 |             0.00 |            0.38 |                    0 |                          0.00 |                     0 |                    0 |
|      11 |             0.00 |            0.35 |                    0 |                          0.50 |                     0 |                    0 |
|      12 |             0.00 |            0.27 |                    0 |                          0.25 |                     0 |                    0 |
|      13 |             0.00 |            0.27 |                    1 |                          0.50 |                     0 |                    0 |
|      14 |             0.00 |            0.23 |                    2 |                          0.75 |                     1 |                    0 |
|      15 |             0.00 |            0.23 |                    2 |                          1.50 |                     0 |                    0 |
|      16 |             0.00 |            0.31 |                    1 |                          1.00 |                     0 |                    0 |
|      17 |             0.00 |            0.35 |                    1 |                          0.50 |                     0 |                    0 |
|      18 |             0.00 |            0.31 |                    1 |                          1.25 |                     0 |                    0 |
|      19 |             0.00 |            0.27 |                    1 |                          1.25 |                     0 |                    0 |
|      20 |             0.00 |            0.31 |                    1 |                          1.00 |                     0 |                    0 |
|      21 |             0.00 |            0.27 |                    1 |                          1.00 |                     0 |                    0 |
|      22 |             0.00 |            0.31 |                    1 |                          1.75 |                     0 |                    0 |
|      23 |             0.25 |            0.27 |                    1 |                          1.75 |                     0 |                    0 |
|      24 |             0.06 |            0.23 |                    2 |                          1.50 |                     0 |                    0 |
|      25 |             0.00 |            0.19 |                    1 |                          1.25 |                     0 |                    2 |
|      26 |             0.06 |            0.15 |                    1 |                          1.25 |                     0 |                    2 |
|      27 |             0.19 |            0.12 |                    1 |                          1.25 |                     0 |                    1 |
|      28 |             0.25 |            0.12 |                    0 |                          0.75 |                     0 |                    1 |
|      29 |             0.25 |            0.08 |                    1 |                          0.75 |                     0 |                    1 |
|      30 |             0.19 |            0.12 |                    1 |                          0.25 |                     0 |                    0 |
|      31 |             0.12 |            0.12 |                    0 |                          0.50 |                     0 |                    0 |
|      32 |             0.06 |            0.12 |                    1 |                          0.75 |                     0 |                    1 |
|      33 |             0.06 |            0.15 |                    1 |                          0.75 |                     0 |                    0 |
|      34 |             0.06 |            0.15 |                    0 |                          0.75 |                     0 |                    0 |
|      35 |             0.12 |            0.19 |                    1 |                          0.50 |                     0 |                    0 |
|      36 |             0.25 |            0.31 |                    1 |                          0.50 |                     0 |                    0 |
|      37 |             0.19 |            0.27 |                    1 |                          0.25 |                     0 |                    0 |
|      38 |             0.19 |            0.31 |                    2 |                          0.50 |                     0 |                    1 |
|      39 |             0.19 |            0.27 |                    2 |                          1.00 |                     0 |                    1 |
|      40 |             0.12 |            0.23 |                    3 |                          1.25 |                     0 |                    0 |
|      41 |             0.00 |            0.27 |                    2 |                          1.50 |                     1 |                    0 |
|      42 |             0.12 |            0.23 |                    1 |                          1.00 |                     1 |                    1 |
|      43 |             0.06 |            0.23 |                    1 |                          1.00 |                     0 |                    0 |
|      44 |             0.12 |            0.23 |                    1 |                          1.00 |                     0 |                    0 |
|      45 |             0.06 |            0.12 |                    1 |                          0.75 |                     0 |                    0 |
|      46 |             0.00 |            0.12 |                    1 |                          1.00 |                     1 |                    0 |
|      47 |             0.06 |            0.12 |                    1 |                          1.00 |                     0 |                    0 |
|      48 |             0.00 |            0.08 |                    2 |                          0.75 |                     0 |                    1 |
|      49 |             0.06 |            0.08 |                    0 |                          0.75 |                     0 |                    1 |
|      50 |             0.06 |            0.12 |                    1 |                          0.25 |                     0 |                    1 |
|      51 |             0.06 |            0.12 |                    1 |                          0.00 |                     0 |                    1 |
|      52 |             0.00 |            0.00 |                    1 |                          0.00 |                     0 |                    1 |
|      53 |             0.00 |            0.00 |                    0 |                          0.25 |                     1 |                    0 |
|      54 |             0.00 |            0.00 |                    0 |                          0.00 |                     1 |                    0 |
|      55 |             0.00 |            0.04 |                    0 |                          0.00 |                     0 |                    0 |
|      56 |             0.00 |            0.00 |                    0 |                          0.50 |                     0 |                    0 |
|      57 |             0.00 |            0.00 |                    0 |                          0.25 |                     0 |                    0 |
|      58 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      59 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      60 |             0.00 |            0.00 |                    0 |                          0.25 |                     0 |                    0 |
|      61 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    1 |
|      62 |             0.00 |            0.00 |                    0 |                          0.50 |                     0 |                    0 |
|      63 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## J lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.31 |                    1 |                          1.00 |                     1 |                    0 |
|       1 |             0.00 |            0.23 |                    0 |                          0.00 |                     0 |                    0 |
|       2 |             0.00 |            0.27 |                    0 |                          0.25 |                     0 |                    0 |
|       3 |             0.00 |            0.35 |                    1 |                          0.75 |                     2 |                    0 |
|       4 |             0.00 |            0.35 |                    2 |                          1.50 |                     1 |                    0 |
|       5 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|       6 |             0.00 |            0.38 |                    0 |                          0.00 |                     0 |                    0 |
|       7 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|       8 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|       9 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      10 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      11 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      12 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      13 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      14 |             0.00 |            0.23 |                    0 |                          0.00 |                     0 |                    0 |
|      15 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|      16 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|      17 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|      18 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      19 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|      20 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      21 |             0.00 |            0.27 |                    0 |                          0.00 |                     0 |                    0 |
|      22 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      23 |             0.00 |            0.31 |                    0 |                          0.00 |                     0 |                    0 |
|      24 |             0.00 |            0.23 |                    0 |                          0.25 |                     0 |                    0 |
|      25 |             0.00 |            0.35 |                    0 |                          0.50 |                     0 |                    0 |
|      26 |             0.00 |            0.38 |                    0 |                          0.50 |                     0 |                    0 |
|      27 |             0.00 |            0.38 |                    0 |                          0.00 |                     0 |                    0 |
|      28 |             0.00 |            0.27 |                    1 |                          0.25 |                     0 |                    0 |
|      29 |             0.00 |            0.31 |                    0 |                          0.25 |                     0 |                    0 |
|      30 |             0.00 |            0.35 |                    0 |                          0.25 |                     1 |                    0 |
|      31 |             0.00 |            0.31 |                    0 |                          0.25 |                     0 |                    0 |
|      32 |             0.00 |            0.31 |                    0 |                          0.25 |                     1 |                    0 |
|      33 |             0.00 |            0.31 |                    0 |                          0.25 |                     1 |                    0 |
|      34 |             0.06 |            0.35 |                    1 |                          0.00 |                     1 |                    1 |
|      35 |             0.12 |            0.38 |                    1 |                          0.00 |                     0 |                    1 |
|      36 |             0.12 |            0.46 |                    0 |                          0.00 |                     0 |                    1 |
|      37 |             0.19 |            0.42 |                    0 |                          0.25 |                     0 |                    2 |
|      38 |             0.19 |            0.46 |                    0 |                          0.25 |                     0 |                    1 |
|      39 |             0.19 |            0.46 |                    1 |                          0.25 |                     0 |                    2 |
|      40 |             0.12 |            0.46 |                    1 |                          0.25 |                     0 |                    1 |
|      41 |             0.12 |            0.46 |                    1 |                          0.25 |                     0 |                    1 |
|      42 |             0.12 |            0.46 |                    1 |                          0.25 |                     0 |                    0 |
|      43 |             0.19 |            0.38 |                    1 |                          0.25 |                     0 |                    1 |
|      44 |             0.12 |            0.38 |                    1 |                          0.50 |                     0 |                    1 |
|      45 |             0.06 |            0.35 |                    2 |                          0.50 |                     0 |                    2 |
|      46 |             0.06 |            0.31 |                    2 |                          0.50 |                     1 |                    2 |
|      47 |             0.06 |            0.27 |                    2 |                          0.50 |                     0 |                    1 |
|      48 |             0.06 |            0.27 |                    2 |                          0.25 |                     0 |                    1 |
|      49 |             0.06 |            0.27 |                    2 |                          0.25 |                     0 |                    1 |
|      50 |             0.06 |            0.35 |                    2 |                          0.50 |                     0 |                    3 |
|      51 |             0.06 |            0.19 |                    1 |                          0.25 |                     0 |                    0 |
|      52 |             0.00 |            0.15 |                    0 |                          0.75 |                     0 |                    0 |
|      53 |             0.00 |            0.08 |                    0 |                          0.25 |                     0 |                    0 |
|      54 |             0.00 |            0.12 |                    0 |                          0.25 |                     0 |                    0 |
|      55 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    0 |
|      56 |             0.00 |            0.04 |                    0 |                          0.00 |                     0 |                    0 |
|      57 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      58 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      59 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      60 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      61 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      62 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## J++ lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.04 |                    0 |                          0.50 |                     1 |                    1 |
|       1 |             0.00 |            0.00 |                    0 |                          0.00 |                     1 |                    0 |
|       2 |             0.00 |            0.42 |                    0 |                          0.00 |                     0 |                    0 |
|       3 |             0.00 |            0.65 |                    0 |                          0.00 |                     0 |                    0 |
|       4 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    1 |
|       5 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|       6 |             0.00 |            0.54 |                    0 |                          0.00 |                     0 |                    0 |
|       7 |             0.00 |            0.46 |                    0 |                          0.00 |                     0 |                    0 |
|       8 |             0.00 |            0.42 |                    0 |                          0.00 |                     0 |                    0 |
|       9 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      10 |             0.00 |            0.62 |                    0 |                          0.00 |                     0 |                    0 |
|      11 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      12 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      13 |             0.00 |            0.69 |                    0 |                          0.00 |                     0 |                    0 |
|      14 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      15 |             0.00 |            0.62 |                    0 |                          0.00 |                     0 |                    0 |
|      16 |             0.00 |            0.65 |                    0 |                          0.00 |                     0 |                    0 |
|      17 |             0.00 |            0.62 |                    0 |                          0.00 |                     0 |                    0 |
|      18 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      19 |             0.00 |            0.62 |                    0 |                          0.50 |                     0 |                    0 |
|      20 |             0.06 |            0.35 |                    0 |                          0.75 |                     0 |                    0 |
|      21 |             0.06 |            0.38 |                    1 |                          0.75 |                     0 |                    0 |
|      22 |             0.06 |            0.42 |                    1 |                          1.00 |                     0 |                    1 |
|      23 |             0.44 |            0.31 |                    1 |                          0.75 |                     0 |                    0 |
|      24 |             0.38 |            0.27 |                    1 |                          0.75 |                     0 |                    0 |
|      25 |             0.25 |            0.42 |                    1 |                          0.75 |                     0 |                    0 |
|      26 |             0.19 |            0.50 |                    1 |                          0.75 |                     0 |                    1 |
|      27 |             0.25 |            0.42 |                    1 |                          1.00 |                     0 |                    1 |
|      28 |             0.19 |            0.58 |                    0 |                          0.75 |                     0 |                    0 |
|      29 |             0.31 |            0.42 |                    1 |                          0.75 |                     0 |                    1 |
|      30 |             0.00 |            0.54 |                    0 |                          0.50 |                     0 |                    0 |
|      31 |             0.00 |            0.54 |                    0 |                          0.00 |                     0 |                    0 |
|      32 |             0.00 |            0.54 |                    0 |                          0.50 |                     0 |                    0 |
|      33 |             0.00 |            0.62 |                    0 |                          0.50 |                     0 |                    1 |
|      34 |             0.06 |            0.58 |                    1 |                          0.25 |                     0 |                    1 |
|      35 |             0.31 |            0.46 |                    2 |                          0.50 |                     0 |                    2 |
|      36 |             0.25 |            0.54 |                    0 |                          0.25 |                     0 |                    0 |
|      37 |             0.31 |            0.62 |                    0 |                          0.00 |                     0 |                    0 |
|      38 |             0.25 |            0.58 |                    2 |                          0.50 |                     0 |                    1 |
|      39 |             0.31 |            0.38 |                    3 |                          1.50 |                     0 |                    0 |
|      40 |             0.31 |            0.46 |                    2 |                          1.75 |                     0 |                    1 |
|      41 |             0.38 |            0.65 |                    2 |                          0.50 |                     0 |                    0 |
|      42 |             0.44 |            0.42 |                    3 |                          2.00 |                     0 |                    0 |
|      43 |             0.31 |            0.38 |                    3 |                          1.50 |                     0 |                    0 |
|      44 |             0.38 |            0.38 |                    3 |                          1.75 |                     0 |                    0 |
|      45 |             0.31 |            0.38 |                    3 |                          1.75 |                     0 |                    0 |
|      46 |             0.19 |            0.46 |                    2 |                          1.75 |                     0 |                    0 |
|      47 |             0.25 |            0.54 |                    2 |                          1.25 |                     0 |                    0 |
|      48 |             0.06 |            0.50 |                    3 |                          1.50 |                     0 |                    0 |
|      49 |             0.06 |            0.46 |                    2 |                          1.00 |                     0 |                    0 |
|      50 |             0.12 |            0.62 |                    1 |                          0.25 |                     0 |                    1 |
|      51 |             0.00 |            0.50 |                    2 |                          0.00 |                     0 |                    1 |
|      52 |             0.00 |            0.62 |                    1 |                          0.00 |                     0 |                    1 |
|      53 |             0.00 |            0.54 |                    0 |                          0.00 |                     0 |                    0 |
|      54 |             0.00 |            0.58 |                    0 |                          0.00 |                     0 |                    0 |
|      55 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|      56 |             0.00 |            0.35 |                    0 |                          0.00 |                     0 |                    0 |
|      57 |             0.00 |            0.42 |                    0 |                          0.00 |                     0 |                    0 |
|      58 |             0.00 |            0.54 |                    0 |                          0.00 |                     0 |                    0 |
|      59 |             0.00 |            0.08 |                    0 |                          0.00 |                     0 |                    0 |
|      60 |             0.00 |            0.04 |                    0 |                          0.00 |                     0 |                    0 |
|      61 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |
|      62 |             0.00 |            0.00 |                    0 |                          0.00 |                     0 |                    0 |

## Pooled over the blocks where the glossary check works best

For each lens, the blocks whose glossary check is at least half of its best value. Reads are pooled over those blocks.

Number of the 18 invented content words whose pooled read names a word of the English reasoning.

| lens   | blocks        |   gaberil_ctx | permuted, each of 4   |   gaberil_bare |   bread words, gaberil_ctx |   glossary_full |
|:-------|:--------------|--------------:|:----------------------|---------------:|---------------------------:|----------------:|
| logit  | 23 to 44 (14) |             2 | 1, 2, 2, 0            |              0 |                          0 |               4 |
| J      | 35 to 44 (10) |             1 | 0, 1, 0, 0            |              0 |                          1 |               2 |
| J++    | 23 to 47 (17) |             3 | 1, 2, 2, 2            |              0 |                          0 |               8 |

### Which words were named: word → token (rank)

- logit, gaberil_ctx: valure→value (7); kobala→count (4)
- logit, permuted_ctx: valure→Value (14)
- logit, permuted_ctx_2: kobala→Work (15); kobala→Numbers (3)
- logit, permuted_ctx_3: laxa→counts (8); soca→change (5)
- logit, permuted_ctx_4: none
- logit, gaberil_bare: none
- logit, glossary_full: puko→Count (3); suk→return (2); sadixi→Fixed (4); puko→count (6)
- J, gaberil_ctx: laxa→change (5)
- J, permuted_ctx: none
- J, permuted_ctx_2: kobala→Numbers (12)
- J, permuted_ctx_3: none
- J, permuted_ctx_4: none
- J, gaberil_bare: none
- J, glossary_full: suk→return (10); sadixi→Fixed (2)
- J++, gaberil_ctx: valure→value (2); kobala→Counts (3); laxa→Change (1)
- J++, permuted_ctx: valure→value (2)
- J++, permuted_ctx_2: valure→values (1); kobala→Numbers (1)
- J++, permuted_ctx_3: laxa→Counts (15); soca→change (4)
- J++, permuted_ctx_4: valure→values (5); sadixi→Between (16)
- J++, gaberil_bare: none
- J++, glossary_full: puko→COUNT (4); kobala→doesnt (20); suk→return (5); telagaze→SAMPLE (19); valure→values (7); sadixi→Fixed (1); laxa→Grid (4); cin→Five (1)

## The Gaberil sentence token by token (`gaberil_ctx`, pooled over the same blocks)

|   # | token   | logit lens                                                        | J lens                                                | J++ lens                                                 |
|----:|:--------|:------------------------------------------------------------------|:------------------------------------------------------|:---------------------------------------------------------|
| 300 | `D`     | 햄, الملك, الافت, ToUpper, isha, besz                              | Д, Dé, Di, Dj, Đ, Đ                                   | Д, DE, DM, д, IED, Д                                     |
| 301 | `ob`    | الروسية, pess, liquid, Liquid, らく, ORD                            | Rusia, č, az, Polonia, Polski, Polska                 | 匈牙利, Polski, Russian, DOB, 匈牙, Д                         |
| 302 | `ari`   | ighter, ustizia, quedó, 纯电动, Cedar, 雅阁                            | Bari, Nepal, Beirut, Sari, Pune, Devi                 | Nepal, Bari, kari, Haj, 尼泊尔, Tari                        |
| 303 | ` hu`   | camar, Oi, 产品在, muc, illez, 你在                                    | Hola, Hola, Uzbek, Tanz, Hau, š                       | Hola, Tanzania, Hola, Hr, Hu, Hü                         |
| 304 | ` p`    | Seb, Seb, различ, 물을, Oi, 笑意                                      | duo, gud, tur, nang, hte, els                         | wp, gp, ump, Hp, yp, Hp                                  |
| 305 | `uko`   | ptions, 션, راطية, الديمقراطية, ilup, والتنمية                     | kite, aerial, Udara, parachute, jungle, thunder       | luft, lucht, parachute, 在空中, الهواء, udara               |
| 306 | ` vah`  | lĩnh, mutation, العليا, ocabulary, rschein, mistura               | Venezia, Vad, Vish, Veh, yah, editary                 | VN, vah, editary, vf, bey, Vad                           |
| 307 | ` vu`   | ctor, illaume, organizations, azza, erbung, illermo               | vu, Vu, Savo, Vuex, Vu, Ville                         | vu, vu, Vu, Vu, vv, VV                                   |
| 308 | ` kob`  | ά, dul, モチ, із, минист, א                                         | kob, ik, ni, lor, kub, ah                             | KAB, kab, kob, Kab, kab, Kab                             |
| 309 | `ala`   | culate, Mocks, colm, كة, istribution, 겪                           | Angola, Santos, Madagascar, Congo, frican, African    | frican, Angola, 南非, Sudan, Zambia, african               |
| 310 | ` t`    | revital, 秘书长, Elisa, inez, vocabulary, отсе                       | boliv, lang, lang, Boliv, 彝族, elo                     | boliv, Kurdish, Boliv, lorem, 鸟语, LANG                   |
| 311 | `eli`   | Banjarmasin, wander, Gorontalo, RoutedEventArgs, רק, organisation | oli, Lanka, Tea, Kashmir, Pradesh, Bali               | Hyderabad, Pradesh, Bali, oli, petrol, Indian            |
| 312 | ` suk`  | 조합, モチ, прошел, Foreground, Sẽ, perience                          | ruk, buk, aku, atak, Shak, rik                        | SU, Suk, ruk, annya, kle, Shak                           |
| 313 | ` tu`   | οποί, 語る, 움직, variations, використ, ρκ                            | Tu, TU, Hau, Tou, Yu, Ut                              | TU, TU, Tu, uu, トゥ, Tu                                   |
| 314 | ` dar`  | gregate, ivate, ri, u, lington, ar                                | DDR, lands, lo, ination, Demir, Damascus              | DDR, Dara, terror, դ, Demir, ды                          |
| 315 | `ak`    | nouv, живе, 쇠, bil, 情人节, четыре                                   | orc, Khal, Timur, Kabul, Afghan, Hussein              | arak, Khal, рак, orc, Ak, Kak                            |
| 316 | `una`   | agara, ecessary, atural, ñado, IENTO, evoluzione                  | Nusa, Papua, Sulawesi, Juliana, Kenya, Kalimantan     | Uganda, JAVA, Nusa, Kalimantan, Lanka, Fiji              |
| 317 | ` lo`   | ї, estring, imestone, abyrinth, ются, ïc                          | Luo, vin, zio, ck, ado, jo                            | LO, Lago, L, o, Luo, 전북                                  |
| 318 | ` soc`  | u, いる, ل, it, ない, ا                                               | en, s, 니다, soc, o, er                                 | soc, SOC, social, SOC, soci, soc                         |
| 319 | `a`     | 小伙, leta, 翡, combin, yyyyMMdd, стабили                            | Ethiopia, Ecuador, Costa, orc, coral, Congo           | coca, soc, Fiji, Afro, Ecuador, orc                      |
| 320 | `:`     | ABCDEFGHIJKLMNOPQRSTUVWXYZ, の原因, olds, 以下几点, 机柜, icing            | sobre, Cela, медицина, Sache, Onde, nous              | 以下几点, 啊啊, bahwa, 叽, 有关于, 關於                              |
| 321 | ` hu`   | ulette, 양, льные, 应用软件, Caleb, bisexual                           | Homo, chu, Hu, Chu, Mondo, apo                        | Homo, HU, Hu, HU, chu, Chu                               |
| 322 | ` tel`  | ene, Rope, знать, ings, Ic, diri                                  | ues, ene, ium, ial, ige, te                           | TEL, informar, te, 告知, itel, 告诉                          |
| 323 | `ag`    | ypsy, ation, ourmet, oo, gy, omez                                 | ging, gy, ues, deg, raf, ug                           | eg, gy, ged, ging, ag, ug                                |
| 324 | `aze`   | 끔, 이션, ază, 淡薄, сть, conomy                                       | zh, ază, zt, 끔, Zh, amento                            | zt, 끔, ze, zh, z, ז                                      |
| 325 | ` hu`   | sensory, yang, carbonate, 时报, OTE, Neo                            | HUT, lizard, turtle, hipp, Martian, 星际                | hipp, clan, Clan, HUT, 星际, Proto                         |
| 326 | ` val`  | ner, 和创新, yang, ίσ, ante, modified                                | VAL, VAL, 倾城, amic, ant, itarian                      | VAL, VAL, amic, ват, v, konstr                           |
| 327 | `ure`   | ază, 數字, oft, góc, utra, 값을                                       | aux, aus, eu, e, erde, iu                             | e, value, le, a, o, ve                                   |
| 328 | ` na`   | протяжении, ighbour, ighbours, utilus, trebui, początku           | nga, Nueva, Nya, Mara, Nd, nav                        | NA, NA, ナ, na, Na, Na                                    |
| 329 | ` F`    | при, І, bei, É, Eh, 作用的                                           | Ф, ფ, функци, ফ, Fonction, Э                          | Func, Ф, Function, F, func, Funktion                     |
| 330 | ` m`    | 然是, 其事, 着自己, onto, istry, Pues                                    | mM, ortal, irt, amid, Mp, අ                           | mM, mt, м, mmm, М, zM                                    |
| 331 | `oku`   | NZ, ambique, reformas, innovations, turquoise, Doug               | Fiji, Samoa, Papua, 屿, Guam, Honolulu                 | Fiji, Papua, 沖縄, Maluku, awaii, reef                     |
| 332 | ` hu`   | iliyor, estabilidad, 应用软件, 被告知, direction, elsing                 | Hu, Chu, hu, chu, Yu, hong                            | HU, HU, Hu, HB, huri, HO                                 |
| 333 | ` sad`  | vertisement, agascar, ULT, istribution, etermin, inburgh          | サ, ala, vertisement, ra, bais, aki                    | サ, SAD, SID, SA, ynamic, essus                           |
| 334 | `ix`    | Coord, 곤, proper, Compound, gad, both                             | xe, es, x, meng, sat, xes                             | x, xe, sx, X, dx, xr                                     |
| 335 | `i`     | ruit, ritz, utzt, ennes, gue, acz                                 | Dei, lors, zu, bei, auf, lei                          | di, pri, xi, Ci, Ý, ği                                   |
| 336 | ` lax`  | da, perience, nums, 的缘故, 竺, 全面贯彻                                  | xe, dx, ra, dir, lx, er                               | 雷克萨斯, dx, LX, lx, tax, newX                              |
| 337 | `a`     | 位置, 的位置, ҳои, 瞳孔, 之地, での                                          | xe, 之时, Zul, Location, Cach, Xe                       | LX, Location, XA, 位置, 的位置, lx                            |
| 338 | `,`     | но, decimals, 特别是在, namely, 唯物主义, 尤其是在                            | mengumumkan, mais, horas, Luego, ल, tandis            | da, xe, lx, 哩, LX, crimson                               |
| 339 | ` ro`   | 災, الجام, espacial, kein, حديات, spatial                          | oth, rover, zio, anne, ń, oz                          | RO, ORO, rover, ARO, ستراليا, РО                         |
| 340 | ` hu`   | then, Then, Then, esperanza, 目的就是, 希望                             | hu, chu, ฮ, є, Chu, mkdir                             | HU, Hu, HU, Chu, 贮存, 他将                                  |
| 341 | ` kob`  | ehler, cellar, に入れ, 的伤害, 的整体, に入れる                                | kob, ik, koper, ate, ceb, coop                        | kob, kob, co, OB, 协办, UICollectionViewCell               |
| 342 | `ala`   | щик, culate, menghitung, count, 计数, counting                      | conte, pela, della, Conta, delle, zählen              | 计数, شمار, Counts, zählen, 计数器, Rica                      |
| 343 | ` lax`  | moi, da, tersebut, sa, herum, i                                   | eria, daki, LX, aed, xes, er                          | L, LX, lix, 雷克萨斯, Lexus, lx                              |
| 344 | `a`     | divides, slopes, 用刀, membag, 发生改变, Просмотров                     | ampilan, purchase, Cambio, cambiamento, change, liens | Change, da, change, 变动, liens, 改变的                       |
| 345 | ` na`   | behalf, sul, ことで, 个专业, hoops, ht                                  | Mara, Hau, nin, nav, Ná, Carson                       | NA, NA, Nak, Nas, Ná, Na                                 |
| 346 | ` ji`   | finished, 네, 绿, 綠, 十一届, yang                                      | iji, 武士, 寿司, Yoshi, jade, jm                          | iji, JI, Ji, Clone, 创客, 倪                                |
| 347 | ` p`    | 发生变更, antaranya, 能在, cambiamento, 出血, 的方式来                        | ú, cambi, mudança, changement, pis, Veränderung       | cambiamento, nP, getP, onChange, changement, Veränderung |
| 348 | `uko`   | naturais, Companies, 白羊, 卖出, bole, extends                        | enlisted, Tako, risen, Wyd, ascend, anterior          | בפ, Polo, sak, Pete, Pinto, ascend                       |
| 349 | ` e`    | 乎, iong, anei, tendon, stunning, 夏威夷                              | Э, zzo, Ei, Esse, eb, Xe                              | エ, EEEE, xE, e, eee, Ei                                  |
| 350 | ` cin`  | auditory, accord, rollable, ά, ه, radi                            | nen, ici, ucle, zapat, ци, zel                        | cin, CN, cin, Crist, hermano, nen                        |

report: /workspace/2026/gaberil/outputs/20261210T043503Z_00_extract_44a29e/20261210T043511_00_extract_Qwen3.6-27B/report.md
