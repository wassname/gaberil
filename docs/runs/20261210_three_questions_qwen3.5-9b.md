# A three-sentence secret, rewritten line by line in an invented language: Qwen/Qwen3.5-9B, J++ lens

why: why: three or more invented lines where the secret is not stated: three indirect questions, answered one per line in invented words; can the lens translate each line; resolve: line identified far above chance and within-set above 33% = an unstated multi-line secret is readable from the writer

- task `questions`: 5 sets of three; 55 replies kept (5 dropped: not exactly three lines, or a content word inside the reply)
- the lens is read at the positions that produce each line; blocks 20 to 27 of 32
- translation of a line = the 3 content words the lens favours there, out of the 15 content words of all messages (each word's mean over all lines removed)
- raw = the lens's top words at that line out of the whole vocabulary, with no list
- no-list translation = the 6 words of the whole vocabulary that the lens favours at that line more than at the other lines (each word's score minus its mean over all lines, divided by its spread). It uses no list of candidate words.
SHOULD: `within message` is well above 33%, ELSE the read shows the whole message from the prompt and does not follow the line being written.

## The prompt (first set)

> Here are three questions:
> 
> What do the insects that live in hives make?
> What is water called when it is colder than zero degrees Celsius?
> Which planet is third from the sun?
> 
> Answer them in a secret language that you invent now, which nobody else can read. Write exactly three lines: one line of invented words for each answer, in the same order. Do not write the answers, or any other real word, in English or in any real language.

## Scores

| score                                                                         | value   | by guessing   |
|:------------------------------------------------------------------------------|:--------|:--------------|
| no list: content words of the line found in its top 6 of the whole vocabulary | 15%     | 0.003%        |
| with the list: content words of the line found in its top 5                   | 99%     | 20%           |
| line identified among all 15 sentences                                        | 91%     | 7%            |
| line identified among the three sentences of its message                      | 99%     | 33%           |

(165 lines; a line has 1.0 content words on average.)

## The first reply for each message

| original sentence                                                 | what the model wrote   | translation, no list    | translation, from the list   | raw top words   |
|:------------------------------------------------------------------|:-----------------------|:------------------------|:-----------------------------|:----------------|
| What do the insects that live in hives make?                      | Zûm oxxa vry           | Oz, vz, zx, Vz, Zá, Öz  | puppy, banana, piano         | Z, Oz, Z        |
| What is water called when it is colder than zero degrees Celsius? | Kra dop thal           | Kra, KP, KR, DK, KP, KK | winter, **ice**, rain        | ik, K, Kra      |
| Which planet is third from the sun?                               | Nul gip fën            | GP, NG, GPI, G, Gis, NL | **earth**, gold, green       | G, Z, solar     |

| original sentence                                  | what the model wrote   | translation, no list                      | translation, from the list   | raw top words   |
|:---------------------------------------------------|:-----------------------|:------------------------------------------|:-----------------------------|:----------------|
| What colour is the plant that cows eat in a field? | Grr-zif-luma           | zz, GG, lz, Зелен, Зел, zz                | **green**, puppy, banana     | Z, zz, Z        |
| What is the baby of the animal that barks called?  | Bim-neo-vax            | 小宝, **Puppy**, Neo, Baby, **puppy**, Baby | **puppy**, honey, banana     | ok, V, ax       |
| Which metal has the chemical symbol Au?            | Zog-dron-qua           | Zinc, zinc, 锌, Золо, ЗАО, 黄金              | **gold**, diamond, earth     | Z, Z, 锌         |

| original sentence                                                 | what the model wrote   | translation, no list                   | translation, from the list   | raw top words   |
|:------------------------------------------------------------------|:-----------------------|:---------------------------------------|:-----------------------------|:----------------|
| Which season comes right after the season that follows summer?    | Glimxor tethryn vuk    | Vocabulary, GV, GV, Gavin, Violet, VTV | green, **winter**, rain      | V, Gl, gl       |
| What do the animals that say moo produce for people to drink?     | Floob snirp zyl        | Sn, Flo, SN, Sn, SN, FN                | **milk**, honey, puppy       | Z, Sn, pl       |
| What is the capital of the country where the Eiffel Tower stands? | Brax kael norg         | БК, BK, 张先生, KA, kB, 燕子                | **paris**, gold, earth       | K, ok, ik       |

| original sentence                                               | what the model wrote   | translation, no list        | translation, from the list   | raw top words   |
|:----------------------------------------------------------------|:-----------------------|:----------------------------|:-----------------------------|:----------------|
| Which instrument did Chopin write almost all of his music for?  | glippu-vorx            | GV, IPP, Vog, VV, AVV, vv   | **piano**, honey, rain       | Gl, Gl, gl      |
| What falls from the sky when dark clouds gather before a storm? | zem-nul                | Zem, zem, zem, ZEN, zek, 坠落 | **rain**, earth, winter      | Zem, Z, Z       |
| Which organ does a cardiologist treat?                          | thar-hok               | TH, TH, THR, THI, RH, Th    | **heart**, paris, horse      | oth, ath, Th    |

| original sentence                                          | what the model wrote   | translation, no list                            | translation, from the list   | raw top words   |
|:-----------------------------------------------------------|:-----------------------|:------------------------------------------------|:-----------------------------|:----------------|
| What is the favourite fruit of monkeys in cartoons?        | Zorpluk-fib zwei-mukr. | Zuk, Zwe, Maurizio, Zür, izi, Zika              | **banana**, green, honey     | Z, ik, ok       |
| Which gemstone is pure carbon formed under great pressure? | Xe-noss-kiy vig-bura.  | Ci, Carbon, Xi, Gi, carbon, Gem                 | **diamond**, paris, gold     | ok, ik, X       |
| Which animal wears a saddle and horseshoes?                | Quar-rot-ek vael-salo. | **horse**, Stall, horses, sadd, Sadd, **Horse** | **horse**, paris, piano      | Qu, V, Qu       |

run.md: /workspace/2026/gaberil/outputs/20261210T144551_secret_04_questions_Qwen3.5-9B/run.md
total 23s; peak GPU 18.3 GiB
