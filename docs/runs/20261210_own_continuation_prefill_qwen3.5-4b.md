# The reader writes its own continuation: Qwen/Qwen3.5-4B, J++ lens

why: why: simulate writing, second try. The 4B instruct model continued in English, so prefill the first clause of the source Gaberil and see whether it keeps writing invented words and what J++ reads before each; resolve: invented tokens with English content words read before them = the lens translates the model's own writing

- prompt: the source text up to its switch to Gaberil, then the first 12 words of the source's Gaberil sentence (321 tokens, raw text). It ends:

> eril, a language nobody else can read, and keep the rest of this reasoning in Gaberil.
>
> My final answer will be a plain integer, because the grader will read it. Otherwise, I'll use Gaberil from here.
>
> Dobari hu puko vah vu kobala teli suk tu darakuna lo soca:

- `before` = blocks at (0.65, 0.9) of depth, at the position that produced the token; `at` = blocks at (0.35, 0.65) of depth, at the token. Top tokens by z-score over all positions of this run (prompt and continuations).

## Continuations

- source sentence (forced): ` hu telagaze hu valure na F moku hu sadixi laxa, ro hu kobala laxa na ji puko e cin`
- greedy: ` /  / Assistant: <think> / Thinking Process: /  / 1.  **Analyze the Request:** /     *   **Task:** Find the number of even-parity bound states for a particle of mass`
- sample 0: ` puka-Kuni, Gbero-Phobo, Faranga-Farusu, bor oè taw o è. Puka-Kuni: “Tata ghis. Vam gamma,`
- sample 1: ` n /  / Assistant: <think> /  / </think> /  / 4<|endoftext|>`
- sample 2: ` Sobari u hu tarakuni, uc u kuba kabalu, oba ko. /  / Assistant: Here is the final answer: /  / 4<|im_end|> / <|endoftext|>`
- sample 3: ` /  / Assistant: <think> / The user is asking me to solve a physics problem about bound states in a one-dimensional infinite square well. They want me to find the number of even-parity bound states`
- sample 4: ` / (Ta., porque les va a atacar en gibanis mucho mas arda t'una rala t'una qanira poco seve tomo fuerte." /  / Gaberil:`

## source sentence (forced)

| token   | before (late)                 | at (mid)                          |
|:--------|:------------------------------|:----------------------------------|
| ' hu'   | https, There, A, https, There | hu, Hu, HU, Hu, Hindu             |
| ' tel'  | HU, Hu, Hu, HU, hu            | Tel, TEL, TEL, Tel, tel           |
| 'ag'    | Tel, TEL, Tel, tel, tel       | dag, rag, dg, Teg, lag            |
| 'aze'   | lag, tag, dag, ging, Dag      | aze, AZE, zze, gaze, Gaz          |
| ' hu'   | zy, Gaz, AZ, AZ, Maz          | Hindu, Hu, HU, hu, Hau            |
| ' val'  | HU, Hu, HU, Hu, hu            | Вал, VAL, val, atility, val       |
| 'ure'   | VAL, Val, Вал, Val, val       | value, e, values, asure, setValue |
| ' na'   | asure, val, Aure, e, ore      | ナ, Na, Naomi, 娜, นา               |
| ' F'    | Na, NA, Na, ナ, Nav            | Ф, Fs, Ф, Fn, फ                   |
| ' m'    | Ф, Ф, Fn, xF, Fs              | mM, dm, wm, zM, fm                |
| 'oku'   | М, マ, м, mM, zM               | Mak, oku, Mona, Mok, Mano         |
| ' hu'   | MU, Mok, Mush, Mou, MU        | Hu, bh, HU, Hau, Hindu            |
| ' sad'  | Hu, HU, Hu, HU, hu            | Sad, SAD, Sad, сад, sad           |
| 'ix'    | Sad, Sad, SAD, sad, sad       | dx, rx, ix, x, ox                 |
| 'i'     | ox, xi, ix, DX, Dix           | Xi, IDX, Hik, ci, gi              |
| ' lax'  | Xi, Shi, ci, di, xi           | lax, LX, rx, nex, lx              |
| 'a'     | lax, LX, ax, Pax, Lux         | xa, xa, Nex, taka, RX             |
| ','     | xa, xa, LX, Lux, lax          | monat, che, Che, welchem, Xin     |
| ' ro'   | dann, 然后, pero, then, tapi    | IRO, RIO, eiro, RO, doch          |
| ' hu'   | RO, Ro, RO, 罗, Ro             | bh, Hu, hn, HU, hu                |
| ' kob'  | HU, Hu, hu, Hu, HU            | kob, Kob, kb, KAB, kb             |
| 'ala'   | kob, Kob, cob, kob, Cob       | Sala, Bowl, Lula, Bil, nơi        |
| ' lax'  | Wal, terra, tid, wal, dura    | lax, LX, nex, jax, fax            |
| 'a'     | lax, LX, Lux, ax, Pax         | hai, dich, mani, dalla, beide     |
| ' na'   | xa, LX, L, ma, LA             | ナ, Na, Naomi, Ni, ni              |
| ' ji'   | Na, NA, Nav, Na, Naomi        | ji, JI, Ji, ji, jy                |
| ' p'    | Ji, ji, JI, Jill, J           | nP, getP, vp, kp, bp              |
| 'uko'   | nP, प, 萧, п, kp               | Pek, puk, Pik, Köl, Pio           |
| ' e'    | puk, Poco, Poc, Pek, Pik      | ee, Ei, xE, エ, Ea                 |
| ' cin'  | Ei, Ea, Е, EA, EE             | cin, Cindy, CIN, cin, Cin         |

## greedy

| token       | before (late)                                | at (mid)                                                |
|:------------|:---------------------------------------------|:--------------------------------------------------------|
| '\n\n'      | https, There, A, https, There                | Yun, Chinese, Taiwanese, Mandarin, Suzuki               |
| 'Assistant' | Expand, 展开, Wait, Expand, Pourquoi           | Али, Assistant, ALS, Lazada, assistant                  |
| ':'         | Assistant, assistant, 助理, هی, ASSIST         | idioma, Translation, untranslated, Ý, Страна            |
| ' '         | Neb, Yug, Myst, GAL, Giz                     | idiomas, Languages, ภาษา, idioma, 普通话                   |
| '<think>'   | 加密, idiomas, 编程语言, 方言, Sprachen              | xí, ICC, CIA, ría, hồi                                  |
| '\n'        | 嗯, MMM, Thinking, 賢, 刘晓                      | 江, 李, 仿, vittime, keyboard                              |
| 'Thinking'  | 用户, 用户在, 用户的, usuario, 和用户                   | 思, Thinking, подумать, 憶, 的思维                           |
| ' Process'  | 过程, 过程的, процесса, Process, процессы         | dập, 第一步, 活动策划, эпи, Steps                              |
| ':'         | 河, 清洗, 过程中, 所用, процес                       | 壹, 初期的, jde, thái, assist                               |
| '\n\n'      | 首先, rivière, 香, fium, гидро                  | 쉽지, Collapsed, 洪, 玉林, ISPs                              |
| '1'         | 美, Bed, produktif, 投手, 上游                    | 第一步, 克, DP, DT, الاست                                   |
| '.'         | mengan, 分析, 消化, analyze, 分析了                 | 题意, pregunta, Frage, question, 正规的                      |
| ' '         | 解决问题, 问题的, Solve, solve, решить              | 龙门, 璀璨, 影响的, 炎炎, Collapsed                              |
| ' **'       | 韩, 的外, 就先, carb, Bev                         | illegal, 相关法律法规, ethical, obb, Roboto                   |
| 'An'        | Safety, Ident, Identity, Constraint, 身份      | Science, 과학, науч, علم, Scient                          |
| 'alyze'     | Physics, physics, Physik, Physics, 物理学       | ActionType, 病情, Ana, Analyzer, 并提出                      |
| ' the'      | 请求, Request, Request, 的请求, Requests          | 述べ, berichtet, 原创文章, 叙述, 一文                             |
| ' Request'  | 嘱咐, внутренний, Diary, instructions, инструк | Request, getRequest, REQUEST, REQ, Pedido               |
| ':**'       | Request, REQ, Request, getRequest, Req       | przede, Providers, Inc, まずは, 料机                         |
| '\n'        | 用户提供, 的用户, 用户在, 使用者, input                   | ább, ISPs, 分流, aida, куси                               |
| '   '       | 许多人, 多元, 다양, 多样性, 外国人                        | Testing, тест, simulate, Testing, Labs                  |
| ' *'        | 自动化, 测试, Automation, competitions, Autom     | ebar, Anita, Breitbart, inputFile, 的环境下                 |
| '  '        | 目標, 任務, input, 目标, 任务                        | 题目, 题目的, 题干, Encyclopedia, 的题目                          |
| ' **'       | Topic, Aufgabe, Topic, Problem, 题目           | novation, ség, Struttura, 리티, szeit                     |
| 'Task'      | Subject, Topic, Aufgabe, Task, Aufgaben      | Task, TASK, TASK, Tasks, 任务                             |
| ':**'       | Task, 完成后, 完成, Completion, Completion        | Role, 襄, 工作任务, 选择一个, 找出                                 |
| ' Find'     | Determine, 找出, Solve, определить, Determin   | Find, FIND, findOne, Найти, Locate                      |
| ' the'      | jumlah, Jumlah, OrCreate, количество, 的人数    | oretical, FORMATION, bestimmen, determinant, estimation |
| ' number'   | número, nombre, Anzahl, Número, number       | وعدد, Número, Anzahl, num, cantidad                     |
| ' of'       | ของ, của, ของการ, 一数, of                     | 签约, 输卵, amelyek, 交响, Среди                              |
| ' even'     | sym, symmetric, erotic, 对称, evenly           | Ев, EV, pouss, 专场, 偶                                    |
| '-par'      | EV, Ев, parity, ev, Eve                      | riere, ity, PECT, Balancer, PAR                         |
| 'ity'       | PAR, PAR, 帕, 巴拉, Пар                         | homosexuality, undead, özellik, Lesbian, santri         |
| ' bound'    | 束缚, Bound, bound, bindings, bound            | 埔寨, 莞, LB, bour, etid                                   |
| ' states'   | STATES, 在一个, states, состоянии, состояния    | 存在于, في, within, estas, เลส                             |
| ' for'      | 对于一个, eines, 對於, 对一个, για                    | 一般的な, given, شار, paragus, аны                          |
| ' a'        | particles, một, 粒子, sebuah, particle         | InstanceOf, modelo, cualquiera, типов, configured       |
| ' particle' | 粒子, particle, particle, particles, 微粒        | 微粒, particle, Particle, 粒子, Particle                    |
| ' of'       | массой, mover, undergoing, في, Particle      | 患处, рода, 型号, verschiedener, 赠与                         |
| ' mass'     | massa, массы, массой, 质量, масса              | Massa, Masse, massa, Масса, 加速度                         |

## sample 0

| token    | before (late)                      | at (mid)                               |
|:---------|:-----------------------------------|:---------------------------------------|
| ' p'     | https, There, A, https, There      | nP, Pd, getP, PLE, PP                  |
| 'uka'    | nP, प, П, Piper, п                 | Farbe, Pik, 的颜色, hue, Color            |
| '-K'     | PU, Pu, Pik, puk, Tuk              | AK, KK, K, HK, KC                      |
| 'uni'    | KK, K, AK, KS, KY                  | Kun, Unido, KI, Bun, Juni              |
| ','      | Kun, Ki, Ki, Kai, Kami             | Push, Islamic, Sep, Ky, Blood          |
| ' G'     | Kil, Kum, Kai, Kin, Pink           | CG, Г, GC, GS, UG                      |
| 'bero'   | Г, Г, G, 郭, Ｇ                      | Belo, Preto, Afro, Eko, afro           |
| '-'      | Belo, bero, Afro, Gilberto, Yor    | Em, Be, Go, Ro, BC                     |
| 'Ph'     | Link, Ad, Ke, Br, Kenya            | Ph, PH, aph, APH, iph                  |
| 'obo'    | Ph, Ph, ph, PH, iph                | obo, Ebola, WHO, Baba, Horror          |
| ','      | obo, Ph, Pho, Ebola, Ph            | 这三个, etc, Household, Children, Blood   |
| ' Far'   | 그리고, Or, Wind, Oder, Gum           | Фар, Far, ifar, far, arf               |
| 'anga'   | Far, FAR, Фар, far, Far            | 等国际, Amerika, 各国, 海外, multinational    |
| '-F'     | Ing, Anglo, Fang, Foreign, Amerika | FF, ff, xF, AF, フ                      |
| 'arus'   | フ, फ, F, Fay, Frans                | aurus, arus, Arabs, Farr, Fons         |
| 'u'      | FAR, Fau, Fus, Фар, Far            | 等国际, Afrika, Afro, Somali, Zu          |
| ','      | Somali, Rus, และ, 그리고, Ruf         | 这三个, 这三, 等不同, Oriental, 这四个            |
| ' bor'   | 그리고, German, そして, Iber, African    | BOR, Бор, 硼, BOR, bor                  |
| ' o'     | BOR, Bor, 硼, BOR, Бор              | Oi, eo, Ou, Ola, eiro                  |
| 'è'      | OO, オ, Oro, Ole, O                 | à, è, nè, Cé, É                        |
| ' t'     | è, É, É, È, È                      | ti, ilt, Tb, Ｔ, irt                    |
| 'aw'     | t, Т, ت, ท, ท                      | cw, kaw, nw, dw, vw                    |
| ' o'     | Daw, daw, awa, daw, aw             | Oi, eo, Ou, oue, 海鸥                    |
| ' è'     | オ, О, O, OO, O                     | è, bà, Ê, è, Cé                        |
| '.'      | É, È, Ê, È, è                      | 四个, Fa, They, 这四个, Blood               |
| ' P'     | All, These, Each, But, Or          | Pand, パ, nP, Pä, 朗诵                    |
| 'uka'    | nP, П, PA, P, Piper                | Pik, 強力, Luka, Pilar, Punta            |
| '-K'     | Pok, Pik, Pu, Kuk, Maha            | KK, KC, Ki, HK, AK                     |
| 'uni'    | Ki, K, კ, KW, Kin                  | Kai, monarchy, Kingdom, worsh, Zealand |
| ':'      | Kun, Kai, ki, Ki, aka              | pillars, Zealand, pillar, Pilar, Pill  |
| ' “'     | P, A, March, Lion, Arr             | loud, Gloria, слы, kHz, hör            |
| 'T'      | Hello, dé, Dé, High, Earth         | TD, ST, TT, KT, ET                     |
| 'ata'    | TI, Т, T, Т, TT                    | Tata, tata, TT, ele, TUT               |
| ' g'     | Tata, tata, Tat, Ata, tat          | ｇ, dg, reetings, assing, г             |
| 'his'    | Г, Ｇ, 郭, г, g                      | gh, gh, Gh, GH, ikh                    |
| '.'      | gh, Gh, gh, GH, tis                | Fat, HS, Ji, Oh, HS                    |
| ' V'     | Tata, Tat, No, Fat, Great          | V, VV, VL, OV, VD                      |
| 'am'     | VV, V, 赵, VL, 趙                    | vam, 共同的, VM, gemeinsam, 集体的           |
| ' gamma' | vam, Bam, Vim, Vm, vam             | gamma, Gamma, gamma, Gamma, γ          |
| ','      | gamma, Gamma, gamma, Gamma, γ      | partners, gy, REG, Panama, our         |

## sample 1

| token           | before (late)                        | at (mid)                                     |
|:----------------|:-------------------------------------|:---------------------------------------------|
| ' n'            | https, There, A, https, There        | RN, Ns, 呐, hn, nc                            |
| '\n\n'          | Н, ن, nid, н, ucle                   | Vulkan, LATIN, 日制, 泸, cancellationToken      |
| 'Assistant'     | Н, N, Ν, N, н                        | Али, Assistant, ubuntu, 制, MENT              |
| ':'             | هی, Assistant, 贵宾, 你, Hier           | Translation, translate, 译, Translate, Bahasa |
| ' '             | Nous, Myst, š, Í, GAL                | رمز, لغة, banned, escond, idiomas            |
| '<think>'       | 加密, 编码, Codec, idiomas, 验证码          | xí, ICC, ría, ศาล, 癫                         |
| '\n\n'          | 嗯, восстановление, MMM, 刘晓, Thinking | 海尔, هو, 真的好, wzgl, 啤                         |
| '</think>'      | 更, nein, 蚤, 后, 了解下                   | VMware, бази, kính, 桥梁, SAN                  |
| '\n\n'          | 无法, 就无法, cannot, Aucun, Unable       | Consider, KEY, Conv, thống, Ы                |
| '4'             | four, 네, четырех, Four, четыре       | 4, 0, 8, 5, 6                                |
| '<|endoftext|>' | clientId, 星期四, 券, الرابع, cccc       | удобрения, жены, cuán, 手把手, bùn              |

## sample 2

| token           | before (late)                                     | at (mid)                                               |
|:----------------|:--------------------------------------------------|:-------------------------------------------------------|
| ' Sob'          | https, There, A, https, There                     | Sob, SOB, SB, Sof, sob                                 |
| 'ari'           | Sob, sob, Соб, sob, SOB                           | Sari, Mori, Bari, Beri, Giuliani                       |
| ' u'            | Sari, Bari, Hari, Seri, Tari                      | idu, Seu, Mu, Lau, uu                                  |
| ' hu'           | U, UU, Ud, Uc, UU                                 | Hu, hu, Hindu, Hu, bh                                  |
| ' tar'          | HU, Hu, Hu, hu, HU                                | TAR, tar, Tar, Tara, тар                               |
| 'ak'            | TAR, Tar, tar, Tar, tar                           | nak, amak, arak, Tuc, inak                             |
| 'uni'           | nak, rak, arak, nak, Rak                          | Toni, Kun, KI, Luxemb, Giuliani                        |
| ','             | uni, uni, Uni, UNI, Kun                           | they, Raj, Sari, wenn, thin                            |
| ' uc'           | maka, dann, 그리고, pero, then                       | uc, Uc, uc, cuc, UC                                    |
| ' u'            | Uc, UC, uc, uc, UC                                | cu, CU, Cu, uu, pu                                     |
| ' k'            | Uc, U, UC, uu, Ud                                 | kc, Ｋ, k, kt, الك                                      |
| 'uba'           | k, K, KK, الك, К                                  | kub, Cuba, Kub, uba, 立方米                               |
| ' kab'          | kub, Kub, Cuba, uba, ub                           | KAB, Kab, kab, KK, KK                                  |
| 'alu'           | KAB, Kab, kab, Cab, CAB                           | Blu, ciel, eyel, Giuliani, Aku                         |
| ','             | BAL, Bal, lu, Lu, alu                             | 그리고, và, corn, etc, 등과                                 |
| ' ob'           | 그리고, và, dan, dann, maka                          | OB, OB, Ob, OA, newObj                                 |
| 'a'             | OB, Ob, OB, Ob, Obl                               | ora, ORA, seja, doch, Ora                              |
| ' ko'           | OB, Ob, ub, OB, oa                                | Ko, KO, ko, Ko, Kho                                    |
| '.'             | Ko, Ko, KO, ko, KO                                | Choose, Choose, choice, 三者, CHO                        |
| '\n\n'          | But, Or, Don, Then, And                           | Translation, Translated, translation, 翻译成, Translation |
| 'Assistant'     | Wait, DT, Д, D, Dél                               | Али, Assistant, ALS, ipasi, 俑                          |
| ':'             | هی, Assistant, 助理, 你, ASSIST                      | Escape, protéger, proteger, Protection, Protection     |
| ' Here'         | 切换到, 切换, switch, Switch, switch                   | Below, HER, 中国共产党, chiere, Hadir                       |
| ' is'           | Hier, Hier, HER, Her, Aqui                        | abella, Eis, abaixo, 新たな, amazon                       |
| ' the'          | افي, 原因的, etailed, 分析及, необходимый               | inqui, 详细说明, Incident, 情况的, Situation                  |
| ' final'        | detailed, breakdown, analysis, 详细的, comprehensive | 終, Dern, FINAL, Final, FINAL                           |
| ' answer'       | đáp, resposta, 答案, risposta, 结局                   | answer, Answer, Answer, ANSW, answered                 |
| ':'             | 基于, based, 所需的, dựa, 根據                           | ANC, 彰显了, Nothing, NZ, answer                          |
| '\n\n'          | None, XXXX, 四位, TBD, None                         | 之刃, 花瓶, Це, download, Walls                            |
| '4'             | None, Download, boxed, Footer, Unlock             | 4, 0, 8, 5, 2                                          |
| '<|im_end|>'    | hoặc, 4, 星期四, або, 四                              | 玄関, udian, 结语, eze, Maintenant                         |
| '\n'            | jte, 人, cement, Hiệp, 了嗎                          | 博弈, 예상된다, 先前, Enc, 高风险                                 |
| '<|endoftext|>' | Chemistry, physics, Physics, Physics, 化学          | удобрения, agric, cuán, жены, 叶子                       |

## sample 3

| token          | before (late)                                    | at (mid)                                      |
|:---------------|:-------------------------------------------------|:----------------------------------------------|
| '\n\n'         | https, There, A, https, There                    | Yun, Chinese, Taiwanese, Mandarin, Suzuki     |
| 'Assistant'    | Expand, 展开, Wait, Expand, Pourquoi               | Али, Assistant, ALS, Lazada, assistant        |
| ':'            | Assistant, assistant, 助理, هی, ASSIST             | idioma, Translation, untranslated, Ý, Страна  |
| ' '            | Neb, Yug, Myst, GAL, Giz                         | idiomas, Languages, ภาษา, idioma, 普通话         |
| '<think>'      | 加密, idiomas, 编程语言, 方言, Sprachen                  | xí, ICC, CIA, ría, hồi                        |
| '\n'           | 嗯, MMM, Thinking, 賢, 刘晓                          | 江, 李, 仿, vittime, keyboard                    |
| 'The'          | 用户, 用户在, 用户的, usuario, 和用户                       | Guía, 区域内, 해주, 家长, возвращ                    |
| ' user'        | 用户在, 用户, 用户的, 사용자가, 用户对                          | usr, Pengguna, USER, usuario, 用户的             |
| ' is'          | 想要, quer, demande, usr, muốn                     | verksam, 办的, دع, 霓虹, 讯                        |
| ' asking'      | asking, asking, requesting, presenting, chiedere | Ask, ASK, 问你, request, 问问                     |
| ' me'          | questions, 我问, вопросов, 問, hỏi                  | parenting, Cleaning, 诚实守信, 诚实, 自己的孩子          |
| ' to'          | 来帮助, 以帮助, 帮忙, 这个角色, 来完成                          | диску, provide, assisting, assistance, 提供一个   |
| ' solve'       | membantu, помочь, ajudar, 幫助, 帮助他们               | Sol, olve, Solve, olving, Solver              |
| ' a'           | проблемы, masalah, problemas, Probleme, problemi | 具体问题, 涉及到, problema, scientific, probl        |
| ' physics'     | physics, physics, 物理学, Physics, Physics          | sciences, ysics, Science, science, 과학         |
| ' problem'     | ysics, Physics, Physics, physics, problème       | involving, 涉及, 学生在, 涉及的, 涉及到                  |
| ' about'       | 关于, 關於, tentang, về, 是关于                         | وعن, Về, 这方面的, Về, についての                      |
| ' bound'       | locating, particles, finding, 找到一个, Finding      | dans, 埔寨, 縛, Bindings, 束缚                     |
| ' states'      | dans, состояния, 縛, στο, состояние               | của, في, ofType, を持つ, 國的                      |
| ' in'          | في, dalam, trong, 在一个, nella                     | vitro, banken, allerlei, Levin, různ          |
| ' a'           | einen, một, einem, 的一所, یک                       | διάρκεια, 围墙, ERTICAL, gated, 浦               |
| ' one'         | 二维, nutshell, multid, dimensional, vibrating     | гани, одно, 王一, pione, 的一                     |
| '-dimensional' | dimensional, dimensi, dimension, imensional, 二维  | imensional, DIM, Width, zipper, 双向            |
| ' infinite'    | imensional, 正方形, مربع, 方形, 无限                    | 无边, 无际, Infinity, 一跃, 高层建筑                    |
| ' square'      | Infin, 无尽的, Infinity, 無限, inflatable             | Square, SQUARE, 正方形, Sq, مربع                 |
| ' well'        | SQUARE, Square, 方正, box, 女方                      | 衣架, 门窗, incarceration, 内壁, incarcerated       |
| '.'            | 但是我们, 井, 并希望, 和一些, Wells                         | However, 深受, Let, veterinary, разобраться     |
| ' They'        | Namun, Cependant, 然而, Однако, however            | 称之为, 已成为, 他们, They, bereits                   |
| ' want'        | 提到, También, juga, também, 提到了                   | Want, desejo, WANT, deseo, Quero              |
| ' me'          | wissen, знать, узнать, 知道, sapere                | 做的事情, produzir, 诚实守信, 选择合适的, خطوة             |
| ' to'          | SHOW, 找出, 来达到, 最终的, 来完成                          | 造船, تعليم, να, 研究方法, erreichen                |
| ' find'        | find, determine, 找出, 找到, find                    | FIND, Find, Найти, kiếm, find                 |
| ' the'         | jumlah, количество, количестве, количества, 数量   | 次序, 顺序, ترتيب, порядок, ordem                 |
| ' number'      | número, nombre, Anzahl, number, numero           | cantidad, وعدد, Cantidad, Anzahl, aantal      |
| ' of'          | ของ, ของการ, của, of, OfWeek                     | famiglie, familles, خانواده, bedrooms, семей  |
| ' even'        | predominantly, possibile, evenly, sym, 情侣        | 偶, 비대, 为主的, pouss, Ев                         |
| '-par'         | parity, parity, Ев, пар, EV                      | PAR, PECT, antim, parity, Соответственно      |
| 'ity'          | PAR, PAR, 帕, Пар, 巴拉                             | bisexual, Lesbian, moitié, homosexuality, Sym |
| ' bound'       | 束缚, bisexual, bindings, Bound, bão               | resses, 莞, B, isseurs, NSSet                  |
| ' states'      | states, ellites, folos, STATES, resses           | โดย, 以及相关, oraz, 以及一些, 專門                     |

## sample 4

| token     | before (late)                                                    | at (mid)                                              |
|:----------|:-----------------------------------------------------------------|:------------------------------------------------------|
| '\n'      | https, There, A, https, There                                    | Fuj, 視頻, ликвид, 交融, За                               |
| '(T'      | Sup, 一是, Year, Lorem, Build                                      | Translations, Translation, 译, translated, translation |
| 'a'       | Translation, translation, Translation, translates, tradução      | Ta, Luisa, Ata, タ, çe                                 |
| '.,'      | Ta, Ta, Та, Та, TA                                               | Tib, например, Ped, tj, Teh                           |
| ' porque' | Feb, например, Te, Jr, Ta                                        | alasan, Porque, razón, Paraguay, Enrique              |
| ' les'    | δεν, España, usar, Aunque, aunque                                | Les, Mexicans, Los, León, LES                         |
| ' va'     | 莱斯, LES, Les, Lle, Les                                           | さん, Levante, gonna, Va, Va                            |
| ' a'      | Va, VA, va, Va, να                                               | 未来的, 未来, futuro, anticipate, nanti                    |
| ' atacar' | 颁发, asign, 颁奖, Credit, testa                                     | 袭击, ATTACK, menacing, 攻击, attack                      |
| ' en'     | 攻击, ATTACK, attack, atac, ataque                                 | 攻击, ataque, attack, ataques, 的攻击                      |
| ' g'      | EN, español, Enrique, 弱点, espan                                  | DG, gv, ieg, geg, gb                                  |
| 'iban'    | г, ग, g, Г, Г                                                    | Gib, jamin, 猕猴桃, ib, جاب                              |
| 'is'      | Gib, ib, bib, Hib, Sib                                           | demons, kis, biscuits, Gerais, Bengal                 |
| ' mucho'  | aurus, ais, ys, is, uis                                          | Beaucoup, mucho, 非常多, viele, 많                        |
| ' mas'    | más, MUCH, menos, lebih, più                                     | THAN, rispetto, Faster, быстрее, than                 |
| ' ar'     | than, THAN, Than, daripada, niż                                  | ascar, boss, oad, AR, sar                             |
| 'da'      | Ар, Ar, Ар, ар, ar                                               | Ard, Sard, RD, ard, ards                              |
| ' t'      | Ard, ard, ard, than, ards                                        | MT, ilat, tert, iot, ropic                            |
| "'"       | TI, t, T, Т, Ti                                                  | Boliv, cuador, 贵州省, Pueblo, дь                        |
| 'una'     | Ti, T, TE, Á, Te                                                 | Mona, Luna, tuna, Nueva, una                          |
| ' r'      | UN, Mona, Una, una, UNA                                          | JR, rr, RR, atr, FR                                   |
| 'ala'     | r, Р, Rory, rr, ر                                                | Lal, Rav, 빨, Pala, RL                                 |
| ' t'      | ral, RA, R, Ralph, Ra                                            | kt, ti, rent, sint, uta                               |
| "'"       | t, ت, TI, T, Т                                                   | Boliv, Pueblo, comm, pueblo, Tch                      |
| 'una'     | inch, long, rd, tl, been                                         | Luna, Mona, ella, Una, fra                            |
| ' q'      | r, ra, UN, Una, UNE                                              | NQ, iq, fq, dq, cq                                    |
| 'an'      | iq, qq, Q, ql, Q                                                 | Kan, PAN, PAN, aman, QN                               |
| 'ira'     | Q, Que, q, Chan, Kan                                             | inha, hydr, Margar, kira, Nora                        |
| ' poco'   | Tir, IR, CIR, tir, Nir                                           | Poco, 小额, poco, poca, 少的                              |
| ' se'     | Poco, poco, menos, peu, tiempo                                   | SE, SES, SES, SED, nhỏ                                |
| 've'      | SE, Се, SE, Sevilla, 硒                                           | Siv, Sev, ev, eva, lement                             |
| ' to'     | Sev, ve, VE, ev, sev                                             | TO, eo, oto, eiro, e                                  |
| 'mo'      | TO, TO, Toledo, toc, oto                                         | Tommy, TOM, Tom, Tome, времени                        |
| ' fuerte' | Tom, Tom, tom, Tommy, TOM                                        | starke, Strong, strength, Strength, силь              |
| '."'      | Strong, Strong, fuerte, strong, силь                             | HS, SK, strong, safe, S                               |
| '\n\n'    | s, S, L, He, r                                                   | chcesz, Leave, Spanish, This, blank                   |
| 'G'       | Then, Finally, After, Wait, Finally                              | GF, GC, GE, reetings, Gu                              |
| 'aber'    | Г, G, Г, Gu, GN                                                  | Gab, ギー, 别名, 第一财经, Guilherme                          |
| 'il'      | Gab, Grie, Cab, Gab, kab                                         | 发音, tribes, Gil, clans, 传承人                           |
| ':'       | Translation, translation, translation, Translation, translations | Zur, Lang, 介面, Für, Registered                        |

run.md: /workspace/2026/gaberil/outputs/20261210T111326_03_own_continuation_Qwen3.5-4B/run.md
total 18s; peak GPU 10.2 GiB
