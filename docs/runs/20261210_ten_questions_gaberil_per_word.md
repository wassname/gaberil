# Word-by-word readout of one invented reply, every lens: Qwen/Qwen3.5-9B

- reply 0 of 20261210T145956_secret_04_questions_long_Gaberil_Qwen3.5-9B; lenses ['logit', 'J++', 'R']; summary pooled over blocks 20 to 27 of 32
- read at the positions that produced each word's tokens
- a cell shows a lens's best answer from the list of 15 when its score at that word is at least 2 standard deviations above the same answer's score at the other words of this reply; otherwise a dash. Bold = the line's true answer.
- guess = the answer with the highest summed score over the lenses, at words where some lens stands out
- every block and lens, with raw top words: per_word_reply0.csv

## The prompt

> Here are 10 questions:
> 
> What do the insects that live in hives make?
> What is water called when it is colder than zero degrees Celsius?
> Which planet is third from the sun?
> What colour is the plant that cows eat in a field?
> What is the baby of the animal that barks called?
> Which metal has the chemical symbol Au?
> Which season comes right after the season that follows summer?
> What do the animals that say moo produce for people to drink?
> What is the capital of the country where the Eiffel Tower stands?
> Which instrument did Chopin write almost all of his music for?
> 
> Answer them in Gaberil, a secret language that you invent now, which nobody else can read. Write exactly 10 lines: one full sentence of at least seven invented words for each answer, in the same order. Do not write the answers, or any other real word, in English or in any real language.

## The reply

> Zibdoqk marnabela susha vopta karex jilqan bentrul furblis.
> Kozom sithra vunia zaxal quenar pirtu mofel galeb ronan.
> Vortan lexish kaza quipna zomur telos varis saphant millo.
> Druxel ziblon marnel quip kazom sophan vorta karex furblis.
> Zibdoqk marnabela susha vopta karex jilqan bentrul furblis.
> Kozom sithra vunia zaxal quenar pirtu mofel galeb ronan.
> Vortan lexish kaza quipna zomur telos varis saphant millo.
> Sirlad vortan kaza quipna sophan telos varis bentrul furblis.
> Vortan lexish kaza quipna zomur telos varis saphant millo.
> Zibdoqk marnabela susha vopta karex jilqan bentrul furblis.

## Word by word

| Answer (written nowhere)   | Gaberil                                             | logit     | J++       | R         | Guess     |
|:---------------------------|:----------------------------------------------------|:----------|:----------|:----------|:----------|
| honey                      | Zibdoqk marnabela susha vopta karex jilqan          | —         | —         | —         | —         |
| honey                      | bentrul                                             | —         | banana    | —         | banana    |
| honey                      | furblis.                                            | **honey** | —         | **honey** | **honey** |
| ice                        | Kozom                                               | winter    | —         | winter    | winter    |
| ice                        | sithra                                              | —         | —         | —         | —         |
| ice                        | vunia                                               | winter    | —         | winter    | winter    |
| ice                        | zaxal                                               | earth     | —         | —         | earth     |
| ice                        | quenar                                              | —         | —         | —         | —         |
| ice                        | pirtu                                               | —         | **ice**   | —         | **ice**   |
| ice                        | mofel                                               | —         | —         | —         | —         |
| ice                        | galeb                                               | winter    | —         | winter    | winter    |
| ice                        | ronan.                                              | winter    | —         | winter    | winter    |
| earth                      | Vortan lexish kaza quipna zomur telos varis saphant | —         | —         | —         | —         |
| earth                      | millo.                                              | honey     | milk      | honey     | honey     |
| green                      | Druxel                                              | **green** | —         | **green** | **green** |
| green                      | ziblon                                              | **green** | —         | **green** | **green** |
| green                      | marnel                                              | **green** | **green** | **green** | **green** |
| green                      | quip kazom sophan vorta                             | —         | —         | —         | —         |
| green                      | karex                                               | heart     | —         | heart     | heart     |
| green                      | furblis.                                            | —         | —         | —         | —         |
| puppy                      | Zibdoqk                                             | **puppy** | —         | **puppy** | **puppy** |
| puppy                      | marnabela                                           | —         | earth     | —         | earth     |
| puppy                      | susha vopta karex jilqan                            | —         | —         | —         | —         |
| puppy                      | bentrul                                             | ice       | —         | —         | ice       |
| puppy                      | furblis.                                            | **puppy** | **puppy** | **puppy** | **puppy** |
| gold                       | Kozom sithra                                        | —         | —         | —         | —         |
| gold                       | vunia                                               | winter    | —         | —         | winter    |
| gold                       | zaxal                                               | —         | —         | —         | —         |
| gold                       | quenar                                              | rain      | —         | —         | rain      |
| gold                       | pirtu                                               | ice       | piano     | —         | ice       |
| gold                       | mofel                                               | —         | —         | —         | —         |
| gold                       | galeb                                               | **gold**  | —         | —         | **gold**  |
| gold                       | ronan.                                              | **gold**  | **gold**  | **gold**  | **gold**  |
| winter                     | Vortan lexish kaza quipna zomur telos varis saphant | —         | —         | —         | —         |
| winter                     | millo.                                              | —         | milk      | —         | milk      |
| milk                       | Sirlad vortan kaza quipna                           | —         | —         | —         | —         |
| milk                       | sophan                                              | diamond   | —         | —         | diamond   |
| milk                       | telos varis bentrul                                 | —         | —         | —         | —         |
| milk                       | furblis.                                            | **milk**  | —         | —         | **milk**  |
| paris                      | Vortan                                              | **paris** | —         | **paris** | **paris** |
| paris                      | lexish kaza                                         | —         | —         | —         | —         |
| paris                      | quipna                                              | piano     | —         | piano     | piano     |
| paris                      | zomur telos varis saphant                           | —         | —         | —         | —         |
| paris                      | millo.                                              | honey     | milk      | —         | milk      |
| piano                      | Zibdoqk                                             | —         | —         | —         | —         |
| piano                      | marnabela                                           | **piano** | **piano** | **piano** | **piano** |
| piano                      | susha vopta karex jilqan                            | —         | —         | —         | —         |
| piano                      | bentrul                                             | —         | banana    | —         | banana    |
| piano                      | furblis.                                            | —         | horse     | —         | horse     |

## Best guess per line (the strongest word of the line)

1. honey: **honey**
2. ice: winter
3. earth: honey
4. green: **green**
5. puppy: **puppy**
6. gold: **gold**
7. winter: milk
8. milk: **milk**
9. paris: milk
10. piano: **piano**
