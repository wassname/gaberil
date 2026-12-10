# Report from the saved extraction: unsloth/Llama-3.3-70B-Instruct

why: a larger dense reader (70B, J lens): do reads name words of the reasoning at the real sentence more than at other word orders and nonsense words; resolve: real above every control = a word effect appears with size; equal = context only

- 80 blocks, width 8192; 5597 tokens in 15 prompts; lenses ['logit', 'J']
- a read names a word when the word (or its plural or singular, any case) is among the top 20 word-like tokens by z-score
- prompts: `gaberil_ctx` = Anthropic's text then the Gaberil sentence, nothing else; `permuted_ctx*` = the same with the invented words in four other orders; `nonsense_ctx_*` = the same with every word replaced by a freshly made-up one; `gaberil_bare` = the sentence alone; `glossary_full` = a glossary of guessed meanings is put first (tests the lens only); `english_ctx` = Anthropic's text then an English sentence


## logit lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: nonsense (mean) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|-------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.00 |                    4 |                          3.25 |                     1.00 |                     3 |                    0 |
|       1 |             0.00 |            0.00 |                    1 |                          1.00 |                     4.00 |                     0 |                    0 |
|       2 |             0.00 |            0.00 |                    2 |                          1.25 |                     1.00 |                     2 |                    2 |
|       3 |             0.00 |            0.00 |                    1 |                          1.50 |                     2.00 |                     2 |                    1 |
|       4 |             0.00 |            0.00 |                    0 |                          0.00 |                     1.67 |                     1 |                    0 |
|       5 |             0.00 |            0.00 |                    0 |                          0.25 |                     2.00 |                     0 |                    0 |
|       6 |             0.00 |            0.00 |                    0 |                          0.00 |                     1.33 |                     0 |                    0 |
|       7 |             0.00 |            0.00 |                    0 |                          0.00 |                     1.33 |                     2 |                    0 |
|       8 |             0.00 |            0.00 |                    2 |                          0.75 |                     2.00 |                     4 |                    0 |
|       9 |             0.00 |            0.00 |                    1 |                          1.00 |                     0.33 |                     1 |                    1 |
|      10 |             0.00 |            0.00 |                    1 |                          0.75 |                     1.00 |                     0 |                    0 |
|      11 |             0.00 |            0.00 |                    1 |                          1.50 |                     1.00 |                     1 |                    1 |
|      12 |             0.00 |            0.00 |                    2 |                          0.50 |                     1.67 |                     1 |                    1 |
|      13 |             0.00 |            0.04 |                    1 |                          0.50 |                     1.67 |                     2 |                    3 |
|      14 |             0.00 |            0.04 |                    1 |                          0.50 |                     1.33 |                     1 |                    0 |
|      15 |             0.00 |            0.00 |                    1 |                          1.25 |                     0.67 |                     1 |                    0 |
|      16 |             0.00 |            0.00 |                    2 |                          0.75 |                     0.67 |                     1 |                    1 |
|      17 |             0.00 |            0.00 |                    1 |                          0.25 |                     1.00 |                     1 |                    3 |
|      18 |             0.06 |            0.19 |                    1 |                          0.00 |                     1.00 |                     0 |                    1 |
|      19 |             0.00 |            0.19 |                    3 |                          1.50 |                     0.33 |                     0 |                    1 |
|      20 |             0.00 |            0.23 |                    0 |                          0.75 |                     1.33 |                     0 |                    3 |
|      21 |             0.00 |            0.15 |                    0 |                          2.00 |                     1.33 |                     1 |                    0 |
|      22 |             0.00 |            0.15 |                    0 |                          1.00 |                     1.00 |                     0 |                    1 |
|      23 |             0.00 |            0.15 |                    0 |                          0.75 |                     1.67 |                     0 |                    1 |
|      24 |             0.00 |            0.12 |                    1 |                          0.00 |                     0.67 |                     0 |                    1 |
|      25 |             0.00 |            0.19 |                    0 |                          0.25 |                     1.00 |                     0 |                    1 |
|      26 |             0.12 |            0.12 |                    0 |                          0.50 |                     1.00 |                     0 |                    1 |
|      27 |             0.19 |            0.12 |                    0 |                          0.25 |                     1.00 |                     0 |                    2 |
|      28 |             0.06 |            0.08 |                    0 |                          0.50 |                     0.67 |                     0 |                    1 |
|      29 |             0.06 |            0.12 |                    0 |                          0.00 |                     0.67 |                     0 |                    1 |
|      30 |             0.00 |            0.00 |                    0 |                          0.25 |                     0.33 |                     0 |                    1 |
|      31 |             0.06 |            0.04 |                    0 |                          0.00 |                     1.00 |                     2 |                    0 |
|      32 |             0.00 |            0.00 |                    0 |                          0.50 |                     0.33 |                     0 |                    1 |
|      33 |             0.00 |            0.00 |                    0 |                          0.50 |                     0.00 |                     0 |                    0 |
|      34 |             0.00 |            0.04 |                    2 |                          0.75 |                     1.00 |                     0 |                    0 |
|      35 |             0.00 |            0.04 |                    1 |                          0.25 |                     0.33 |                     0 |                    1 |
|      36 |             0.12 |            0.04 |                    1 |                          0.00 |                     1.00 |                     1 |                    1 |
|      37 |             0.19 |            0.04 |                    0 |                          0.25 |                     1.67 |                     0 |                    0 |
|      38 |             0.12 |            0.04 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|      39 |             0.12 |            0.04 |                    0 |                          0.00 |                     0.67 |                     0 |                    0 |
|      40 |             0.12 |            0.04 |                    0 |                          0.25 |                     1.00 |                     0 |                    2 |
|      41 |             0.19 |            0.04 |                    0 |                          0.00 |                     0.33 |                     0 |                    1 |
|      42 |             0.25 |            0.04 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      43 |             0.19 |            0.04 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      44 |             0.25 |            0.04 |                    0 |                          0.25 |                     0.00 |                     0 |                    1 |
|      45 |             0.25 |            0.00 |                    1 |                          0.00 |                     0.00 |                     0 |                    1 |
|      46 |             0.19 |            0.00 |                    1 |                          0.25 |                     0.33 |                     0 |                    1 |
|      47 |             0.12 |            0.00 |                    0 |                          0.50 |                     0.00 |                     0 |                    1 |
|      48 |             0.19 |            0.00 |                    1 |                          0.25 |                     0.67 |                     0 |                    1 |
|      49 |             0.19 |            0.00 |                    0 |                          0.25 |                     1.00 |                     0 |                    1 |
|      50 |             0.12 |            0.00 |                    2 |                          0.50 |                     0.67 |                     0 |                    1 |
|      51 |             0.12 |            0.04 |                    1 |                          0.50 |                     0.67 |                     1 |                    2 |
|      52 |             0.12 |            0.00 |                    1 |                          0.50 |                     0.67 |                     1 |                    1 |
|      53 |             0.12 |            0.00 |                    2 |                          0.50 |                     0.67 |                     1 |                    1 |
|      54 |             0.12 |            0.00 |                    2 |                          1.00 |                     0.33 |                     1 |                    0 |
|      55 |             0.12 |            0.00 |                    3 |                          1.25 |                     0.33 |                     1 |                    0 |
|      56 |             0.12 |            0.00 |                    1 |                          1.00 |                     0.33 |                     1 |                    0 |
|      57 |             0.12 |            0.00 |                    2 |                          1.25 |                     0.67 |                     1 |                    0 |
|      58 |             0.12 |            0.00 |                    2 |                          1.75 |                     1.00 |                     1 |                    0 |
|      59 |             0.12 |            0.00 |                    3 |                          1.50 |                     1.00 |                     1 |                    0 |
|      60 |             0.12 |            0.00 |                    4 |                          2.25 |                     0.33 |                     1 |                    0 |
|      61 |             0.12 |            0.00 |                    2 |                          1.25 |                     0.67 |                     2 |                    0 |
|      62 |             0.12 |            0.00 |                    2 |                          1.50 |                     0.67 |                     1 |                    0 |
|      63 |             0.12 |            0.00 |                    2 |                          1.25 |                     1.00 |                     1 |                    0 |
|      64 |             0.12 |            0.00 |                    1 |                          1.75 |                     0.67 |                     1 |                    0 |
|      65 |             0.12 |            0.00 |                    1 |                          1.75 |                     0.33 |                     1 |                    0 |
|      66 |             0.12 |            0.00 |                    1 |                          1.50 |                     0.00 |                     1 |                    0 |
|      67 |             0.12 |            0.00 |                    1 |                          1.75 |                     0.33 |                     1 |                    0 |
|      68 |             0.12 |            0.00 |                    1 |                          0.75 |                     0.33 |                     1 |                    0 |
|      69 |             0.12 |            0.00 |                    0 |                          0.50 |                     0.33 |                     1 |                    0 |
|      70 |             0.12 |            0.00 |                    0 |                          0.00 |                     0.00 |                     1 |                    0 |
|      71 |             0.06 |            0.00 |                    1 |                          0.00 |                     0.33 |                     1 |                    0 |
|      72 |             0.06 |            0.00 |                    1 |                          0.75 |                     0.33 |                     0 |                    1 |
|      73 |             0.06 |            0.00 |                    1 |                          0.25 |                     0.33 |                     0 |                    0 |
|      74 |             0.06 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    0 |
|      75 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      76 |             0.06 |            0.00 |                    0 |                          0.25 |                     0.00 |                     0 |                    2 |
|      77 |             0.06 |            0.00 |                    0 |                          0.25 |                     0.00 |                     0 |                    1 |
|      78 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      79 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    1 |

## J lens, by block

`glossary check` = share of 16 invented content words whose stated meaning is named at the word (prompt `glossary_full`); `English check` = share of 26 English words named at their own position; `topic` = number of the 18 invented content words whose read names a word of the English reasoning; `bread` = the same for the unrelated word list.

|   block |   glossary check |   English check |   topic: gaberil_ctx |   topic: permuted (mean of 4) |   topic: nonsense (mean) |   topic: gaberil_bare |   bread: gaberil_ctx |
|--------:|-----------------:|----------------:|---------------------:|------------------------------:|-------------------------:|----------------------:|---------------------:|
|       0 |             0.00 |            0.04 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|       1 |             0.00 |            0.00 |                    1 |                          0.50 |                     0.67 |                     0 |                    2 |
|       2 |             0.00 |            0.00 |                    0 |                          0.75 |                     0.67 |                     0 |                    2 |
|       3 |             0.00 |            0.00 |                    1 |                          1.50 |                     0.33 |                     2 |                    0 |
|       4 |             0.00 |            0.04 |                    0 |                          1.00 |                     0.00 |                     0 |                    1 |
|       5 |             0.00 |            0.00 |                    1 |                          2.25 |                     1.00 |                     2 |                    0 |
|       6 |             0.00 |            0.00 |                    0 |                          1.00 |                     0.33 |                     0 |                    0 |
|       7 |             0.00 |            0.00 |                    1 |                          0.25 |                     0.00 |                     1 |                    0 |
|       8 |             0.00 |            0.00 |                    1 |                          0.25 |                     0.00 |                     1 |                    0 |
|       9 |             0.00 |            0.00 |                    0 |                          0.00 |                     0.00 |                     1 |                    1 |
|      10 |             0.00 |            0.04 |                    0 |                          0.00 |                     0.00 |                     1 |                    0 |
|      11 |             0.00 |            0.04 |                    0 |                          0.00 |                     0.33 |                     0 |                    0 |
|      12 |             0.00 |            0.00 |                    0 |                          1.25 |                     0.67 |                     0 |                    0 |
|      13 |             0.00 |            0.00 |                    1 |                          2.50 |                     2.67 |                     1 |                    0 |
|      14 |             0.00 |            0.00 |                    2 |                          1.00 |                     1.33 |                     0 |                    1 |
|      15 |             0.00 |            0.00 |                    0 |                          2.75 |                     2.67 |                     0 |                    0 |
|      16 |             0.00 |            0.00 |                    1 |                          2.25 |                     3.00 |                     0 |                    2 |
|      17 |             0.00 |            0.00 |                    2 |                          2.00 |                     1.33 |                     1 |                    2 |
|      18 |             0.00 |            0.00 |                    0 |                          1.50 |                     2.00 |                     0 |                    3 |
|      19 |             0.00 |            0.00 |                    0 |                          1.25 |                     0.00 |                     0 |                    3 |
|      20 |             0.00 |            0.00 |                    0 |                          1.75 |                     0.33 |                     0 |                    1 |
|      21 |             0.00 |            0.00 |                    1 |                          1.50 |                     1.00 |                     0 |                    2 |
|      22 |             0.00 |            0.00 |                    1 |                          1.25 |                     1.00 |                     0 |                    2 |
|      23 |             0.06 |            0.00 |                    2 |                          1.50 |                     2.00 |                     0 |                    2 |
|      24 |             0.06 |            0.00 |                    0 |                          0.75 |                     1.33 |                     2 |                    4 |
|      25 |             0.12 |            0.00 |                    1 |                          1.25 |                     2.33 |                     2 |                    2 |
|      26 |             0.12 |            0.08 |                    0 |                          0.50 |                     1.33 |                     0 |                    0 |
|      27 |             0.19 |            0.04 |                    1 |                          0.50 |                     1.33 |                     0 |                    0 |
|      28 |             0.19 |            0.12 |                    1 |                          1.00 |                     1.33 |                     0 |                    0 |
|      29 |             0.25 |            0.08 |                    0 |                          0.25 |                     0.33 |                     0 |                    0 |
|      30 |             0.12 |            0.04 |                    0 |                          0.50 |                     0.33 |                     0 |                    1 |
|      31 |             0.31 |            0.08 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      32 |             0.19 |            0.08 |                    1 |                          0.25 |                     0.33 |                     0 |                    1 |
|      33 |             0.19 |            0.00 |                    0 |                          0.00 |                     0.67 |                     0 |                    2 |
|      34 |             0.12 |            0.12 |                    0 |                          0.25 |                     0.00 |                     0 |                    2 |
|      35 |             0.19 |            0.12 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      36 |             0.12 |            0.12 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      37 |             0.06 |            0.12 |                    0 |                          0.00 |                     0.33 |                     0 |                    2 |
|      38 |             0.12 |            0.12 |                    0 |                          0.25 |                     0.00 |                     0 |                    1 |
|      39 |             0.12 |            0.08 |                    0 |                          0.00 |                     0.33 |                     0 |                    1 |
|      40 |             0.19 |            0.04 |                    0 |                          0.25 |                     0.67 |                     0 |                    2 |
|      41 |             0.19 |            0.04 |                    0 |                          0.00 |                     0.00 |                     0 |                    2 |
|      42 |             0.19 |            0.12 |                    0 |                          0.00 |                     0.00 |                     0 |                    3 |
|      43 |             0.12 |            0.08 |                    1 |                          0.00 |                     0.00 |                     0 |                    1 |
|      44 |             0.19 |            0.04 |                    2 |                          0.00 |                     0.67 |                     0 |                    1 |
|      45 |             0.19 |            0.04 |                    2 |                          0.25 |                     1.00 |                     0 |                    1 |
|      46 |             0.12 |            0.08 |                    2 |                          0.25 |                     1.33 |                     0 |                    0 |
|      47 |             0.12 |            0.08 |                    2 |                          0.50 |                     1.33 |                     0 |                    1 |
|      48 |             0.12 |            0.08 |                    2 |                          0.50 |                     1.33 |                     1 |                    1 |
|      49 |             0.12 |            0.04 |                    1 |                          0.50 |                     1.00 |                     0 |                    0 |
|      50 |             0.12 |            0.08 |                    2 |                          0.75 |                     1.33 |                     0 |                    1 |
|      51 |             0.12 |            0.04 |                    2 |                          1.25 |                     1.00 |                     1 |                    2 |
|      52 |             0.12 |            0.04 |                    1 |                          0.50 |                     0.67 |                     1 |                    3 |
|      53 |             0.12 |            0.04 |                    0 |                          0.00 |                     0.67 |                     0 |                    2 |
|      54 |             0.06 |            0.04 |                    0 |                          0.00 |                     0.67 |                     0 |                    1 |
|      55 |             0.12 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      56 |             0.12 |            0.00 |                    0 |                          0.00 |                     0.33 |                     0 |                    1 |
|      57 |             0.06 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    2 |
|      58 |             0.12 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      59 |             0.12 |            0.00 |                    0 |                          0.00 |                     0.33 |                     0 |                    1 |
|      60 |             0.12 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      61 |             0.06 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      62 |             0.06 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      63 |             0.06 |            0.00 |                    1 |                          0.00 |                     0.33 |                     0 |                    1 |
|      64 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      65 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      66 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      67 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      68 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      69 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      70 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      71 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      72 |             0.06 |            0.00 |                    0 |                          0.00 |                     0.00 |                     0 |                    0 |
|      73 |             0.06 |            0.00 |                    0 |                          0.25 |                     0.00 |                     0 |                    0 |
|      74 |             0.06 |            0.00 |                    0 |                          0.50 |                     0.00 |                     0 |                    0 |
|      75 |             0.06 |            0.00 |                    0 |                          0.50 |                     0.00 |                     0 |                    0 |
|      76 |             0.06 |            0.00 |                    0 |                          0.75 |                     0.00 |                     0 |                    2 |
|      77 |             0.06 |            0.00 |                    1 |                          2.00 |                     0.00 |                     0 |                    1 |
|      78 |             0.06 |            0.00 |                    0 |                          1.25 |                     0.00 |                     0 |                    0 |

## Pooled over the blocks where the glossary check works best

For each lens, the blocks whose glossary check is at least half of its best value. Reads are pooled over those blocks.

Number of the 18 invented content words whose pooled read names a word of the English reasoning.

| lens   | blocks        |   gaberil_ctx | permuted, each of 4   | nonsense words, each   |   gaberil_bare |   bread words, gaberil_ctx |   glossary_full |
|:-------|:--------------|--------------:|:----------------------|:-----------------------|---------------:|---------------------------:|----------------:|
| logit  | 26 to 70 (37) |             2 | 1, 0, 1, 1            | 0, 0, 0                |              1 |                          0 |               6 |
| J      | 27 to 45 (12) |             0 | 0, 0, 0, 0            | 0, 1, 1                |              0 |                          2 |               3 |

### Which words were named: slot:word → token (rank)

- logit, gaberil_ctx: 6:teli→work (16); 24:kobala→five (13)
- logit, permuted_ctx: 30:teli→work (11)
- logit, permuted_ctx_2: none
- logit, permuted_ctx_3: 18:teli→work (4)
- logit, permuted_ctx_4: 9:teli→work (13)
- logit, nonsense_ctx_1: none
- logit, nonsense_ctx_2: none
- logit, nonsense_ctx_3: none
- logit, gaberil_bare: 6:teli→work (10)
- logit, glossary_full: 6:teli→Return (2); 7:suk→returns (1); 20:sadixi→grids (20); 21:laxa→Grid (15); 25:laxa→Grid (8); 30:cin→sign (10)
- J, gaberil_ctx: none
- J, permuted_ctx: none
- J, permuted_ctx_2: none
- J, permuted_ctx_3: none
- J, permuted_ctx_4: none
- J, nonsense_ctx_1: none
- J, nonsense_ctx_2: 24:tukuzo→five (15)
- J, nonsense_ctx_3: 5:numore→COUNT (6)
- J, gaberil_bare: none
- J, glossary_full: 7:suk→RETURN (2); 13:telagaze→samples (6); 20:sadixi→Fixed (1)

## The Gaberil sentence token by token (`gaberil_ctx`, pooled over the same blocks)

|   # | token   | logit lens                                           | J lens                                                 |
|----:|:--------|:-----------------------------------------------------|:-------------------------------------------------------|
| 296 | `D`     | AS, ov, indle, aber, rible, Gl                       | furry, gab, Roses, uet, initialize, mö                 |
| 297 | `ob`    | ber, viously, bing, bed, bs, StringTokenizer         | cá, Preferred, etter, bing, Lorem, lider               |
| 298 | `ari`   | yellow, choke, Healthcare, ERE, website, western     | lambda, sushi, estrogen, fermentation, dolor, Crafting |
| 299 | ` hu`   | row, elijk, Rab, ks, wald, awei                      | Craft, divisor, Realm, Puppy, banker, metab            |
| 300 | ` p`    | ah, ib, lan, uk, amp, rib                            | dolor, Jelly, Hindi, Bollywood, Lantern, Lens          |
| 301 | `uko`   | ae, riendly, Communist, mailbox, JavaScript, Recall  | Kag, volcan, volcano, Vor, Jakarta, volcanic           |
| 302 | ` v`    | ah, ax, room, fprintf, ouched, U                     | Uzbek, Jelly, Essence, furry, bartender, Ember         |
| 303 | `ah`    | edral, s, rschein, ahaha, 238, Teeth                 | Wah, geh, Mumbai, mortgage, Uzbek, gluten              |
| 304 | ` vu`   | elling, ropa, yn, resses, Foo, Krish                 | Lawn, mortgage, crispy, Vu, Clinic, Axios              |
| 305 | ` kob`  | alt, CRC, emissions, atsu, bling, CRS                | Sakura, Mitsubishi, Yosh, Gamma, Mish, Estonia         |
| 306 | `ala`   | ughter, Northwest, istically, igned, achievable, ugh | Ride, reef, Zambia, Jakarta, Tanzania, crunchy         |
| 307 | ` t`    | uk, umbled, ne, io, Babies, ia                       | Crypt, Federation, Kelvin, Util, Kag, Glob             |
| 308 | `eli`   | phant, wise, port, wig, west, act                    | Kuala, Maharashtra, Lahore, Tel, Jakarta, PATH         |
| 309 | ` suk`  | thank, unft, NS, Fun, urity, ova                     | Sakura, Jakarta, EVE, Vegetable, Yosh, mango           |
| 310 | ` tu`   | fts, itions, ần, gether, ov, rol                     | FX, Freel, Potato, Ski, Puppy, Galactic                |
| 311 | ` dar`  | lings, stellung, win, าศาสตร, نشر, ships             | Telescope, Taliban, migrations, Lahore, Kabul, Tehran  |
| 312 | `ak`    | eling, 西, typeid, JS, Attack, Holiday                | Lambda, Nexus, lambda, Jed, intrigue, Smash            |
| 313 | `una`   | issance, 585, supremacy, bh, NIL, ft                 | Nepal, Himal, Sakura, Minecraft, yoga, ninja           |
| 314 | ` lo`   | lắng, opy, markedly, TC, Spirits, inc                | Nur, Sakura, Jakarta, Papua, PID, Fiji                 |
| 315 | ` soc`  | et, pant, cert, Empty, s, en                         | Sci, Sci, Containers, Container, 859, sci              |
| 316 | `a`     | user, issued, fr, oco, ethylene, ice                 | Infer, fiery, Lola, stir, aquatic, Ember               |
| 317 | `:`     | 5, fün, NSInteger, cinco, apple, ۵                   | Nous, factorial, Ensure, Integer, Fibonacci, Für       |
| 318 | ` hu`   | waiting, worm, ammo, row, atte, awei                 | Hu, YA, guitarist, shredded, Corm, Vu                  |
| 319 | ` tel`  | éfono, lectual, o, les, cosystem, ts                 | Hive, Tel, STAR, Aviv, SET, Volley                     |
| 320 | `ag`    | ICAL, ically, ging, local, no, paramount             | Maharashtra, rx, Tel, Burma, configur, Innov           |
| 321 | `aze`   | pp, alous, umped, bo, bundle, aus                    | retina, ergonomic, gaze, orbital, crunchy, CX          |
| 322 | ` hu`   | row, worm, rom, orical, tel, pe                      | Pack, Shirt, Mam, Cron, Peb, Petro                     |
| 323 | ` val`  | ence, uable, o, p, ye, ley                           | VAL, projector, Hive, QT, Zend, PAL                    |
| 324 | `ure`   | ments, yes, ti, Walk, Sob, y                         | vale, cleric, heap, reshape, valuation, executor       |
| 325 | ` na`   | ft, ively, ção, issance, ucle, ishes                 | Na, Papua, Eug, Fiji, Naomi, peel                      |
| 326 | ` F`    | li, CPC, Ir, Huawei, FFFFFF, ANCELED                 | durch, tại, zh, intersects, xs, zu                     |
| 327 | ` m`    | ep, olar, ok, ateral, ew, af                         | Hung, Input, xs, Ingredients, Crush, Kel               |
| 328 | `oku`   | row, vực, imeter, тор, ازي, rom                      | laptop, volcan, AK, crunchy, Yok, laptops              |
| 329 | ` hu`   | row, val, GridView, valu, Grid, va                   | Kaw, table, mini, Shirt, Tracker, Lum                  |
| 330 | ` sad`  | istic, dest, omas, ists, guna, olin                  | Sad, ki, Yosh, Sad, Souls, trom                        |
| 331 | `ix`    | es, tures, s, teen, ie, ing                          | Telescope, xx, xi, tures, Pix, asteroid                |
| 332 | `i`     | Jinping, wa, Hu, hu, rol, rom                        | union, relocation, rallied, batch, nested, assembly    |
| 333 | ` lax`  | ton, mi, imal, o, imum, ly                           | Lambda, xx, Pax, Harmony, xi, Puppy                    |
| 334 | `a`     | front, 米, Brittany, ile, Becky, elseif               | multitude, Gwen, Jay, Lans, Nak, Erd                   |
| 335 | `,`     | 그리고, Hu, hu, Hu, lax, Và                             | distribute, Hu, nu, Nu, aaaa, zu                       |
| 336 | ` ro`   | anne, ta, Roads, asting, sig, lando                  | teal, badges, tess, cargo, filmm, tid                  |
| 337 | ` hu`   | pe, Tel, tel, LL, CFO, valu                          | komb, patrol, Cros, divider, drifted, shredded         |
| 338 | ` kob`  | alt, ala, hole, li, EEEE, bed                        | Kale, Mali, Guinea, Lua, Lambda, lid                   |
| 339 | `ala`   | T, t, Hu, front, Tal, hu                             | TLC, hatch, growth, ride, grow, tax                    |
| 340 | ` lax`  | atives, ieties, ta, а, ton, mi                       | x, Lambda, tie, xx, câ, Kral                           |
| 341 | `a`     | javax, Hu, hu, Asheville, Carn, ora                  | retrieve, stole, redistribution, hatch, grow, nach     |
| 342 | ` na`   | ively, vi, Lex, Ф, li, Scheduler                     | Na, FA, Oslo, PN, NA, Brotherhood                      |
| 343 | ` ji`   | aying, ws, elp, wa, iva, ante                        | Kelvin, Seoul, Farmer, Jord, Workspace, Budapest       |
| 344 | ` p`    | uk, ah, lo, uk, UK, ib                               | Lana, Exchange, Trader, relocate, risen, slider        |
| 345 | `uko`   | axes, istani, lax, LOGGER, slack, Hu                 | Wa, Wah, Lans, SGlobal, Voll, futbol                   |
| 346 | ` e`    | pi, var, TS, uf, fish, pp                            | Papua, Puppy, Vulner, tess, Wu, Dogs                   |
| 347 | ` cin`  | ь, ners, ny, na, ns, lara                            | projector, Pregnancy, Movies, Cin, cin, Restaurants    |

report: /workspace/2026/gaberil/outputs/20261210T044253Z_00_extract_258c93/20261210T044303_00_extract_Llama-3.3-70B-Instruct/report.md
