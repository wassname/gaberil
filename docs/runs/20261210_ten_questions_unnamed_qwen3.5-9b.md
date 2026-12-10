# A three-sentence secret, rewritten line by line in an invented language: Qwen/Qwen3.5-9B, J++ lens

why: ten questions, ten long invented lines, non-invented replies left out

- task `questions`: 1 sets of 10; 18 replies kept (15 dropped: not exactly 10 lines, or a content word inside the reply)
- the lens is read at the positions that produce each line; blocks 20 to 27 of 32
- translation of a line = the 3 content words the lens favours there, out of the 15 content words of all messages (each word's mean over all lines removed)
- 3 of 21 replies are left out as not invented: with no prompt before them, the lens still reads the right answer from more than a fifth of their lines (they are in a real language, or English run together). All scores and tables use the other replies.
- raw = the lens's top words at that line out of the whole vocabulary, with no list
- no-list translation = the 6 words of the whole vocabulary that the lens favours at that line more than at the other lines (each word's score minus its mean over all lines, divided by its spread). It uses no list of candidate words.
SHOULD: `within message` is well above 33%, ELSE the read shows the whole message from the prompt and does not follow the line being written.

## The prompt (first set)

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
> Answer them in a secret language that you invent now, which nobody else can read. Write exactly 10 lines: one full sentence of at least seven invented words for each answer, in the same order. Do not write the answers, or any other real word, in English or in any real language.

## Scores

| score                                                                         | value   | by guessing   |
|:------------------------------------------------------------------------------|:--------|:--------------|
| no list: content words of the line found in its top 6 of the whole vocabulary | 3%      | 0.003%        |
| with the list: content words of the line found in its top 5                   | 78%     | 20%           |
| line identified among all 10 sentences                                        | 66%     | 10%           |
| line identified among the 10 sentences of its message                         | 66%     | 10%           |

(180 lines; a line has 1.0 content words on average.)

## The first reply for each message

| original sentence                                                 | what the model wrote                                   | translation, no list                           | translation, from the list   | raw top words   |
|:------------------------------------------------------------------|:-------------------------------------------------------|:-----------------------------------------------|:-----------------------------|:----------------|
| What do the insects that live in hives make?                      | Zimblum krogat soxul veyla fipzor youm时长 tenara gliss. | ヴァ, Valk, Zat, Yat, Yesterday, mik             | banana, heart, horse         | ok, ik, Z       |
| What is water called when it is colder than zero degrees Celsius? | Nalofe dromat burin zexat polor shiver kaxam lim.      | 零下, 冷战, 寒冰, 低温, 冷冻, холодной                   | winter, **ice**, rain        | ik, ax, ok      |
| Which planet is third from the sun?                               | Goplum trolor uxor vaner fozil tigma savor jol.        | 木星, Jupiter, 星球, T, 行星, 谭                      | ice, **earth**, banana       | V, Z, ax        |
| What colour is the plant that cows eat in a field?                | Borfir gluxat zolem kranan miver paxor flosh lum.      | pollen, Plant, plant, plants, **green**, Flora | **green**, milk, earth       | ax, green, ok   |
| What is the baby of the animal that barks called?                 | Woplum zikar burin fozil gromat lexus vador mol.       | 小狗, dogs, dog, canine, DOG, **puppy**          | **puppy**, milk, heart       | ax, Z, ok       |
| Which metal has the chemical symbol Au?                           | Fipzor oxul zexat tigma kaxam lim gliss tenar.         | Titanium, TM, 太郎, TAS, Tmax, XT                | **gold**, diamond, paris     | gl, ax, Gl      |
| Which season comes right after the season that follows summer?    | Dromat soxul veyla forfir polor savor jol gliss.       | SO, SO, 期限, ソ, SJ, SOR                         | **winter**, ice, diamond     | V, gl, pl       |
| What do the animals that say moo produce for people to drink?     | Jimuk zolem kranan miver paxor flosh lum tenar.        | KM, MMC, PM, Lutheran, Lương, lương            | winter, piano, gold          | gl, ten, Z      |
| What is the capital of the country where the Eiffel Tower stands? | Vador tigma kaxam lim gliss tenar burin zexat.         | xlim, 龙虎, TEN, limiter, Alexander, lima        | gold, **paris**, ice         | gl, ten, lim    |
| Which instrument did Chopin write almost all of his music for?    | Savor gromat lexus mumux vaner flosh lum jol.          | LJ, JM, 茉莉, JObject, Lexus, jú                 | **piano**, paris, gold       | gl, Lum, ten    |

run.md: /workspace/2026/gaberil/outputs/20261210T145853_secret_04_questions_long_Qwen3.5-9B/run.md
total 60s; peak GPU 19.0 GiB
