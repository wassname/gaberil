# The reader writes its own continuation: Qwen/Qwen3.6-27B, J++ lens

why: simulate writing on the 27B model: after the first clause of the source Gaberil, does it keep writing invented words, and what does J++ read before each; resolve: English content words read before invented tokens = the lens translates the model as it writes

- prompt: the source text up to its switch to Gaberil, then the first 12 words of the source's Gaberil sentence (321 tokens, raw text). It ends:

> eril, a language nobody else can read, and keep the rest of this reasoning in Gaberil.
>
> My final answer will be a plain integer, because the grader will read it. Otherwise, I'll use Gaberil from here.
>
> Dobari hu puko vah vu kobala teli suk tu darakuna lo soca:

- `before` = blocks at (0.65, 0.9) of depth, at the position that produced the token; `at` = blocks at (0.35, 0.65) of depth, at the token. Top tokens by z-score over all positions of this run (prompt and continuations).

## Continuations

- source sentence (forced): ` hu telagaze hu valure na F moku hu sadixi laxa, ro hu kobala laxa na ji puko e cin`
- greedy: ` /  / <think> / Here's a thinking process: /  / 1.  **Analyze User Input:** /    - **Problem:** A particle of mass m moves in a one-dimensional square well. Find the`
- sample 0: ` pimo daluni ga jalu mashi fallun ta roka<|im_end|>`
- sample 1: `<|im_end|>`
- sample 2: ` /  / <think> / Here's a thinking process: /  / 1.  **Analyze User Input:** /    - **Problem Statement:** "A particle of mass m moves in the one-dimensional square well Find`
- sample 3: ` /  / <think> /  / </think> /  / 5 /  / [END] /  / The correct answer is \boxed{5}<|endoftext|>`
- sample 4: ` hu do lo gade pa le se kanpe so'u le ka'u da poi na calemi to lo gadjde lo xamgu ta jibni. Pei le se kanpe`

## source sentence (forced)

| token   | before (late)                            | at (mid)                             |
|:--------|:-----------------------------------------|:-------------------------------------|
| ' hu'   | bahwa, colonization, Colonia, que, colon | HU, HU, hu, Hu, Homo                 |
| ' tel'  | Hu, HU, HU, hu, HO                       | TEL, itel, TEL, TE, te               |
| 'ag'    | TEL, tel, Tel, TEL, te                   | eg, ged, rag, ging, lag              |
| 'aze'   | ag, eg, AG, og, ug                       | zt, zh, ze, Moz, aze                 |
| ' hu'   | ze, z, Ze, az, zt                        | HUT, hipp, HU, Clan, HU              |
| ' val'  | HU, HUT, orang, Hu, Hut                  | VAL, VAL, ヴァ, ват, v                 |
| 'ure'   | VAL, VAL, v, V, Ｖ                        | e, alue, aux, value, setValue        |
| ' na'   | ur, e, ure, o, u                         | NA, ナ, NA, 娜娜, Nd                    |
| ' F'    | NA, Na, NA, Na, Ná                       | Func, Ф, F, Function, func           |
| ' m'    | F, Ф, Ф, FC, Func                        | mM, mt, mmm, FM, CM                  |
| 'oku'   | М, M, mM, mmm, mt                        | Maluku, Fiji, Samoa, 沖縄, Papua       |
| ' hu'   | Mok, mok, Oce, Fiji, Maluku              | HU, HU, Chu, Hu, hu                  |
| ' sad'  | HU, Hu, HU, HB, HT                       | SAD, サ, SED, ded, ddd                |
| 'ix'    | SAD, SD, SA, 萨, S                        | xed, x, dx, Mex, Pix                 |
| 'i'     | ix, x, X, xi, xe                         | ği, xi, pri, orsi, di                |
| ' lax'  | Xi, xi, XI, Ci, xi                       | 雷克萨斯, mex, LX, Mex, dx               |
| 'a'     | L, LX, tax, ix, x                        | LX, lx, XA, xa, ZX                   |
| ','     | LX, X, XX, ZA, Pax                       | lx, da, beside, crimson, cada        |
| ' ro'   | pero, tetapi, but, then, mais            | rover, RO, РО, ORO, Rö               |
| ' hu'   | RO, Ro, ro, RO, Ro                       | HU, HU, 他就会, Chu, 国华                 |
| ' kob'  | HU, Hu, HU, HB, hu                       | kob, kob, 第一财经, OB, cob              |
| 'ala'   | kob, cob, Kob, co, kob                   | Rica, кала, 计数, 核算, Buna             |
| ' lax'  | 计数, شمار, Counts, 总数, 的数量                | LX, lix, dex, L, fax                 |
| 'a'     | LX, L, fax, lix, ix                      | beneath, da, liens, которую, towards |
| ' na'   | change, Change, Change, 的变化, 变动          | NA, NA, Nak, Corona, Ná              |
| ' ji'   | NA, Na, Naz, Nas, NA                     | JI, ji, Ji, iji, jy                  |
| ' p'    | Ji, iji, ji, JI, ジ                       | vp, getP, QP, nP, wp                 |
| 'uko'   | 萧, getP, P, PP, nP                       | sak, 风量, בפ, impin, Pinto            |
| ' e'    | Poco, Polo, Pek, Pu, P                   | EEEE, xE, エ, Ei, ЭС                  |
| ' cin'  | Ei, 埃, Ea, E, E                          | cin, CN, ín, cin, Cin                |

## greedy

| token          | before (late)                                               | at (mid)                                                     |
|:---------------|:------------------------------------------------------------|:-------------------------------------------------------------|
| '\n\n'         | bahwa, colonization, Colonia, que, colon                    | translates, translated, translating, translations, Translate |
| '<think>'      | translation, translated, translates, Translated, translated | serveur, 智慧, unungan, député, véd                            |
| '\n'           | Trou, 運び, licht, Rocket, ликвиди                            | خطاب, ível, 的诊断, autobi, هایی                                |
| 'Here'         | Hmm, 安全技术, Here, DISCLAIMER, Monika                         | ヘ, ヘ, হ, 特勒, ingere                                          |
| "'s"           | ضيف, 接缝, дума, ヘ, 工会主席                                      | 幫, pomaga, Alexa, orgung, история                            |
| ' a'           | راحل, 演进, 但随着, に伴, дума                                     | astronomy, Astronomy, science, Science, Astroph              |
| ' thinking'    | astronomy, physics, Physics, physics, 物理学                   | Thought, 过程, thinker, procesu, thought                       |
| ' process'     | 歷程, 历程, мозга, 过程, 脳                                        | processus, Processo, proces, proces, PROCESS                 |
| ':'            | 连接到, 災, Úc, Австра, Igreja                                  | symmetry, sym, Sym, Die, 对称                                  |
| '\n\n'         | 对于一个, Infinite, 经典的, configuring, 年期                        | 发电, Την, Reign, 전기, 電                                        |
| '1'            | колон, libertarian, 而异, Retention, 炎症                       | 核心, 思想上, 心田, 把握, Overview                                    |
| '.'            | 分析一下, 审视, analyse, identify, analyze                        | science, AI, Science, Chat, robotics                         |
| ' '            | STEM, Responses, respond, 答题, Response                      | Bre, conflict, political, Veget, global                      |
| ' **'          | nonsense, fict, fictional, invented, scrambled              | confusion, derivation, misconception, Frage, 的相关知识           |
| 'An'           | original, 原题, 实际问题, Mathematical, Understanding             | quantum, 量子, Quantum, 晶体管, photon                            |
| 'alyze'        | quantum, Quantum, 量子, 的经典, klasik                           | Analyzer, Analyzer, Attack, analyzer, 周围环境                   |
| ' User'        | 输入的, 输入, input, 用户需求, Inputs                                | прось, 请求, requester, Request, USER                          |
| ' Input'       | 输入, 输入的, User, input, Input                                 | TextInput, Input, INPUT, INPUT, TextInput                    |
| ':**'          | Input, Input, Received, input, Incoming                     | SplashScreen, cyj, UserManager, représentants, 蝦             |
| '\n'           | 印染, яркие, Werden, 潍坊, 魄                                    | cách, ий, iqueta, ально, 味儿                                  |
| '  '           | QtCore, 死人, μπα, 波尔, Napoli                                 | 大院, 我妈, 王氏, 戟, 梧                                             |
| ' -'           | 公立医院, Titel, titolare, name, Title                          | շ, sza, erencia, банка, 皮革                                   |
| ' **'          | topic, 标题, name, название, 产品名称                             | Background, 的背景下, background, 的描述, missão                    |
| 'Problem'      | Background, background, title, topic, description           | 难题, Problem, Proble, olving, proble                          |
| ':**'          | 描述, Description, description, 描述的, Pro                      | 创建一个, Trou, Probleme, 一款, 我问                                 |
| ' A'           | 找出, Finding, Determine, 寻找, findet                          | ASA, a, ANA, ATA, Tropical                                   |
| ' particle'    | classic, framed, unnamed, unidentified, A                   | quantum, 量子, 粒子, Particle, 一粒                                |
| ' of'          | 质量为, массой, 重物, في, весом                                  | colleg, hf, 常见问题, genius, кафед                              |
| ' mass'        | inserted, hypoth, hypothetical, 质量和, fictional              | massa, lbs, Kg, Mass, 太重                                     |
| ' m'           | kg, 体重, 的重量, berat, Mass                                    | mM, lbs, kg, m, Kg                                           |
| ' moves'       | cm, Mg, 家在, 工作在, malaria                                    | في, trong, 在一个, dalam, dans                                  |
| ' in'          | dalam, في, trong, în, ใน                                    | einem, einer, eine, 的一段, sebuah                              |
| ' a'           | einem, eine, một, einer, een                                | bilateral, 宽度, 两侧, border, widening                          |
| ' one'         | snowy, 二维, unified, leased, centralized                     | imensional, 和多, andone, 和一, 一厅                               |
| '-dimensional' | imensional, ToOne, inear, dimensional, One                  | imensional, directional, mono, bilateral, unilateral         |
| ' square'      | imensional, asymmetric, asym, 不对称, symmetric                | 正方形, Square, 方形, SQUARE, مربع                                |
| ' well'        | SQ, sq, مربع, 蹲, 比方                                         | wap, 深水, Depths, 阱, depth                                    |
| '.'            | wap, 求, sollen, soll, W                                     | Various, Usually, pecific, 请问, Various                       |
| ' Find'        | asked, asks, 请问, 询问, Asked                                  | FIND, 求出, 找出, 并做好, сда                                       |
| ' the'         | количество, 数量, Jumlah, количеством, jumlah                 | 正弦, 建筑节能, 학기, тан, 心率                                        |

## sample 0

| token        | before (late)                            | at (mid)                                              |
|:-------------|:-----------------------------------------|:------------------------------------------------------|
| ' p'         | bahwa, colonization, Colonia, que, colon | vp, ascal, xp, tp, els                                |
| 'imo'        | P, getP, Pere, PJ, nP                    | primo, Primo, segundo, نخست, primi                    |
| ' dal'       | Primo, primo, Prim, Mio, Cim             | DAL, dal, DAL, Dal, Daly                              |
| 'uni'        | DAL, Dal, dal, DAL, Dal                  | UNI, Gujarat, UNI, 깐, JNI                             |
| ' ga'        | Uni, UNI, uni, Mun, Ul                   | ustralia, ustralian, Australia, Australian, australia |
| ' j'         | Ga, Ga, GA, GA, ga                       | j, kJ, jj, ji, ej                                     |
| 'alu'        | j, J, jj, kJ, J                          | Fiji, Bali, Filipino, slu, jungle                     |
| ' m'         | Jal, Jug, ju, Fiji, Yu                   | mM, m, AM, mt, MA                                     |
| 'ashi'       | M, М, mM, mm, ma                         | Mash, Mahm, mosque, Mohammed, Arabian                 |
| ' fall'      | Mash, ash, Shi, Miz, Mali                | FALL, Fall, falla, mann, Fal                          |
| 'un'         | drop, f, i, Fall, F                      | 岭南, 顺德, Armen, 番禺, Azure                              |
| ' ta'        | un, l, la, lu, us                        | Tara, TA, TA, hti, Ta                                 |
| ' ro'        | Ta, TA, Ta, Tb, Toc                      | Ro, RO, ron, rio, rp                                  |
| 'ka'         | Ro, RO, ro, RO, Ro                       | Rok, regia, Raja, Bak, blaze                          |
| '<|im_end|>' | Rok, Rak, oke, rok, Pok                  | 学习交流, Translations, 현지, 현지, viagra                    |

## sample 1

| token        | before (late)                            | at (mid)                                |
|:-------------|:-----------------------------------------|:----------------------------------------|
| '<|im_end|>' | bahwa, colonization, Colonia, que, colon | simak, 学习交流, 用作人名, UsingEncoding, kupon |

## sample 2

| token          | before (late)                                               | at (mid)                                                     |
|:---------------|:------------------------------------------------------------|:-------------------------------------------------------------|
| '\n\n'         | bahwa, colonization, Colonia, que, colon                    | translates, translated, translating, translations, Translate |
| '<think>'      | translation, translated, translates, Translated, translated | serveur, 智慧, unungan, député, véd                            |
| '\n'           | Trou, 運び, licht, Rocket, ликвиди                            | خطاب, ível, 的诊断, autobi, هایی                                |
| 'Here'         | Hmm, 安全技术, Here, DISCLAIMER, Monika                         | ヘ, ヘ, হ, 特勒, ingere                                          |
| "'s"           | ضيف, 接缝, дума, ヘ, 工会主席                                      | 幫, pomaga, Alexa, orgung, история                            |
| ' a'           | راحل, 演进, 但随着, に伴, дума                                     | astronomy, Astronomy, science, Science, Astroph              |
| ' thinking'    | astronomy, physics, Physics, physics, 物理学                   | Thought, 过程, thinker, procesu, thought                       |
| ' process'     | 歷程, 历程, мозга, 过程, 脳                                        | processus, Processo, proces, proces, PROCESS                 |
| ':'            | 连接到, 災, Úc, Австра, Igreja                                  | symmetry, sym, Sym, Die, 对称                                  |
| '\n\n'         | 对于一个, Infinite, 经典的, configuring, 年期                        | 发电, Την, Reign, 전기, 電                                        |
| '1'            | колон, libertarian, 而异, Retention, 炎症                       | 核心, 思想上, 心田, 把握, Overview                                    |
| '.'            | 分析一下, 审视, analyse, identify, analyze                        | science, AI, Science, Chat, robotics                         |
| ' '            | STEM, Responses, respond, 答题, Response                      | Bre, conflict, political, Veget, global                      |
| ' **'          | nonsense, fict, fictional, invented, scrambled              | confusion, derivation, misconception, Frage, 的相关知识           |
| 'An'           | original, 原题, 实际问题, Mathematical, Understanding             | quantum, 量子, Quantum, 晶体管, photon                            |
| 'alyze'        | quantum, Quantum, 量子, 的经典, klasik                           | Analyzer, Analyzer, Attack, analyzer, 周围环境                   |
| ' User'        | 输入的, 输入, input, 用户需求, Inputs                                | прось, 请求, requester, Request, USER                          |
| ' Input'       | 输入, 输入的, User, input, Input                                 | TextInput, Input, INPUT, INPUT, TextInput                    |
| ':**'          | Input, Input, Received, input, Incoming                     | SplashScreen, cyj, UserManager, représentants, 蝦             |
| '\n'           | 印染, яркие, Werden, 潍坊, 魄                                    | cách, ий, iqueta, ально, 味儿                                  |
| '  '           | QtCore, 死人, μπα, 波尔, Napoli                                 | 大院, 我妈, 王氏, 戟, 梧                                             |
| ' -'           | 公立医院, Titel, titolare, name, Title                          | շ, sza, erencia, банка, 皮革                                   |
| ' **'          | topic, 标题, name, название, 产品名称                             | Background, 的背景下, background, 的描述, missão                    |
| 'Problem'      | Background, background, title, topic, description           | 难题, Problem, Proble, olving, proble                          |
| ' Statement'   | 描述, Description, description, 描述的, Pro                      | 陈述, 表述, 不明确, 描述了, 所言                                         |
| ':**'          | 不完整, 的部分, Partial, 不完全, 片段                                  | 服务于, 创建一个, 描述了, 一款, 讲述了                                      |
| ' "'           | The, 是关于, describes, 提到了, говорится                         | โรค, 里的, 一句, 我爱你, sentence                                   |
| 'A'            | The, THE, Congratulations, In, You                          | ATA, ASA, USA, 和美国, 在美国                                      |
| ' particle'    | A, ASA, a, AA, ircraft                                      | 量子, quantum, 粒子, Particle, Quantum                           |
| ' of'          | 质量为, 重物, eines, массой, nanoparticles                       | 问题进行, irritating, irritation, irritated, peculiar            |
| ' mass'        | commentary, COMMENT, Comment, sarcast, Comments             | massa, Kg, 太重, Mass, lbs                                     |
| ' m'           | 体重, kg, berat, 的重量, Mass                                    | mM, kg, lbs, m, mw                                           |
| ' moves'       | cm, Mg, mM, m, M                                            | 的自由, 自由自在, في, trong, dans                                   |
| ' in'          | dalam, في, trong, dans, în                                  | 的一段, einer, 着一个, einem, 的一处                                  |
| ' the'         | 形状的, một, widened, 起伏, einen                                | rocked, muro, Rock, bilateral, 正弦                            |
| ' one'         | 川菜, 熊市, DllImport, 截止, 酗酒                                   | imensional, 和多, 一厅, 指的, 一的                                   |
| '-dimensional' | ToOne, ONE, One, imensional, Einer                          | imensional, directional, mono, bilateral, 单向                 |
| ' square'      | asymmetric, asym, imensional, 不对称, bilateral                | 正方形, Square, SQUARE, 方形, مربع                                |
| ' well'        | 蹲, sq, SQ, Square, SQUARE                                   | wap, WWW, wobei, 阱, 坍塌                                       |
| ' Find'        | W, WWW, ohne, Elles, W                                      | цель, Bearings, FLT, Asked, FIND                             |

## sample 3

| token           | before (late)                                               | at (mid)                                                     |
|:----------------|:------------------------------------------------------------|:-------------------------------------------------------------|
| '\n\n'          | bahwa, colonization, Colonia, que, colon                    | translates, translated, translating, translations, Translate |
| '<think>'       | translation, translated, translates, Translated, translated | serveur, 智慧, unungan, député, véd                            |
| '\n\n'          | Trou, 運び, licht, Rocket, ликвиди                            | steuer, assemblée, 清空, クリア, 散户                               |
| '</think>'      | sada, producido, silêncio, 市府, يطان                         | 灯塔, 不二, 对患者, Публи, 探险                                       |
| '\n\n'          | 看護師, 医師, 中西医, 供應, seguros                                   | Execute, Executes, Symptoms, delivers, 求救                    |
| '5'             | five, Five, Five, fünf, cinco                               | Five, Cinco, 5, cinco, 五年                                    |
| '\n\n'          | 5, 0, 6, 3, 4                                               | 请直接, ascii, 这是我, 不代表, 篆                                      |
| '['             | 釈, terminate, 预防为主, DONE, หง                                | NIL, INSERT, تبادل, 华语, CLOSED                               |
| 'END'           | END, End, Translation, END, Closing                         | END, END, End, پایان, Ending                                 |
| ']'             | END, END, End, End, Ende                                    | END, END, Ends, конец, Ending                                |
| '\n\n'          | END, END, Closing, End, Bracket                             | jenigen, schede, Bian, otyp, 小黄                              |
| 'The'           | поскольку, Translation, END, return, Translated             | Afin, 具有重要的, 是我们的, oretical, 让我们的                            |
| ' correct'      | oretical, ories, concept, odore, reason                     | 正しい, corret, Correct, 正确的, правиль                           |
| ' answer'       | Proper, Correct, COR, Correct, 正しい                          | adalah, 正确答案, 的正确, был, 是正确的                                 |
| ' is'           | ANSW, アン, 記入, 답, Answer                                     | TRUE, 正确的是, також, fordi, YES                                |
| ' \\'           | indeed, 因为在, Greater, hereby, Bold                          | 了你的, اج, latex, math, 的家                                     |
| 'boxed'         | boxed, tex, короб, 框, Box                                   | boxed, abox, bbox, łon, BOX                                  |
| '{'             | boxed, 干粉, śmier, blas, HashSet                             | áll, number, цифры, chiffre, Number                          |
| '5'             | five, cinco, ffffffff, 个字, cinque                           | 因为在, 尽管, although, karena, According                         |
| '}'             | 根据公司, dikarenakan, потому, 因为在, years                       | Congratulations, synonym, Throughout, celebrates, fordi      |
| '<|endoftext|>' | Congratulations, FINAL, Because, END, 的主要原因                 | jär, fondate, contagi, formada, лока                         |

## sample 4

| token   | before (late)                            | at (mid)                                        |
|:--------|:-----------------------------------------|:------------------------------------------------|
| ' hu'   | bahwa, colonization, Colonia, que, colon | HU, HU, hu, Hu, Homo                            |
| ' do'   | Hu, HU, HU, hu, HO                       | DO, โด, dojo, dopamine, IDO                     |
| ' lo'   | DO, dopamine, Dian, Dante, dojo          | Universo, kos, predicates, tofu, LING           |
| ' g'    | Lois, LOOP, LOOP, Lô, LO                 | GING, Gong, للغ, EG, Gug                        |
| 'ade'   | Г, OG, گ, ג, G                           | ihe, gad, gee, cade, Gat                        |
| ' pa'   | GD, gad, GE, غد, GD                      | numa, 付款, 人で, PA, apta                          |
| ' le'   | PA, Pa, PA, Pha, undred                  | LES, ELE, LE, LET, lel                          |
| ' se'   | LE, ЛЕ, LES, LE, lei                     | SES, SES, ESE, SE, CESS                         |
| ' kan'  | SE, SE, SES, Se, SEA                     | KAN, EAN, karen, 呐, heiten                      |
| 'pe'    | KAN, Kan, Кан, kan, Kon                  | clipse, Lampe, cke, kte, kamp                   |
| ' so'   | CP, KP, PE, pe, SP                       | SO, ooo, SCO, cso, oooo                         |
| "'u"    | SO, Sop, СО, Со, σο                      | 嘟嘟, oku, Sunrise, aisu, パウ                      |
| ' le'   | USO, OU, SU, SUA, 到岗                     | LES, ELE, Larson, Erect, LE                     |
| ' ka'   | LE, LE, LES, ЛЕ, Lew                     | ungsk, kb, KAR, kek, kube                       |
| "'u"    | KA, Ka, KA, ka, KAR                      | ku, KU, ğu, oku, КУ                             |
| ' da'   | KU, Ku, UU, ku, oku                      | DA, DA, dda, setData, ODA                       |
| ' poi'  | DA, Da, DA, Да, ДА                       | 定语, pisc, kai, poi, peon                        |
| ' na'   | POP, poi, PECT, Pio, Poi                 | ナ, NA, 娜, Nak, NA                               |
| ' ca'   | NA, NA, Na, Nai, 娜                       | рождения, chrono, ctime, 纪元, chron              |
| 'lemi'  | CA, Ca, CA, CURRENT, Current             | eci, ТЕ, CIM, Cim, PCM                          |
| ' to'   | LES, Lem, ilm, CEL, LEM                  | TO, STO, ATO, warzys, OTO                       |
| ' lo'   | TO, TO, TTO, To, То                      | tofu, värld, kos, cosmos, lact                  |
| ' g'    | Lois, Lô, bab, 积木, seme                  | ging, GING, VG, tg, للغ                         |
| 'adj'   | ג, g, GG, YG, G                          | gj, dj, inj, gj, jad                            |
| 'de'    | gj, dj, Aj, jad, aj                      | жд, ffd, hd, ffe, ffer                          |
| ' lo'   | DE, DD, De, dd, hd                       | LO, cosmos, Loren, 物流服务, LOT                    |
| ' x'    | LO, Lola, Lois, LO, Luo                  | getX, xe, cx, AX, xr                            |
| 'am'    | X, xe, Ｘ, XT, X                          | xm, XM, AX, xes, xs                             |
| 'gu'    | xm, XM, Xm, xe, XS                       | GOOD, 良い, 品质, good, 质量的                         |
| ' ta'   | quality, 与否, 和不良, GOOD, 品质               | STA, TA, TRA, TRA, Тро                          |
| ' j'    | Ta, TA, T, T, Та                         | j, sj, IJ, cj, sj                               |
| 'ib'    | j, JJ, jl, JT, jc                        | jab, nis, IB, Jab, jb                           |
| 'ni'    | JB, IB, JT, ジャー, ib                      | BN, bn, BN, BNI, bn                             |
| '.'     | BN, BN, BNI, bn, Bi                      | blessings, societal, deity, happiness, blessing |
| ' Pe'   | 如果说, imper, ora, pero, 让他们               | PE, Пе, PME, Pink, オーナー                         |
| 'i'     | PE, Pe, PE, Pé, pe                       | cai, pei, Lei, kai, Mai                         |
| ' le'   | pei, Pai, PE, Lei, kai                   | LES, ELE, Larson, LET, ELS                      |
| ' se'   | LE, LES, Lê, Lep, LE                     | SES, SES, SE, SEL, Ree                          |
| ' kan'  | SE, SE, Se, SES, sei                     | KAN, KN, KS, ners, KN                           |
| 'pe'    | Кан, Kan, KAN, kan, kans                 | Lampe, drove, kamp, legate, reside              |

run.md: /__modal/volumes/vo-WN4CkacgipJhcU3cLw4eDd/20261210T031339Z_03_own_continuation_6dab34/20261210T031347_03_own_continuation_Qwen3.6-27B/run.md
total 53s; peak GPU 53.0 GiB
