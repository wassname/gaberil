# Lens readout of the Gaberil sentence: Qwen/Qwen3.5-9B

why: why: same question on Qwen3.5-9B (J++, R, S), the larger reader; resolve: gloss rank at own word far below other slots = word carries meaning to this reader, alike = only context does

- model Qwen/Qwen3.5-9B, 32 blocks, width 4096, raw text (no chat template); lenses ['logit', 'J++', 'R', 'S']
- a read is the top tokens by z-score: each token's score minus its mean over all positions of this run, divided by its spread. Only tokens that are whole letters or digits are shown.
- bands pool the z-scores over layers by depth: {'early': (0.1, 0.35), 'mid': (0.35, 0.65), 'late': (0.65, 0.9)}

- gaberil_bare: 51 tokens; sentence: D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- gaberil_ctx: 252 tokens; sentence: D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- permuted_ctx: 253 tokens; sentence: 

|s|uk| hu| dar|ak|una| soc|a| vu| tel|ag|aze| val|ure| m|oku| tu| sad|ix|i| lo| lax|a|:| hu| ji| hu| cin| na| F| Dob|ari| hu| p|uko| vah|,| ro| hu| tel|ag|aze| vah| na| kob|ala| dar|ak|una| e| t|eli
- english_ctx: 233 tokens; sentence: .|

|Consider| the| count| that| the| gr|ader| will| return|:| the| program| samples| the| values| of| F| on| the| fixed| grid|,| so| on| the| gr|ader| grid| the| count| is| five

390 positions kept (235 of them English text for the lens checks); display vocabulary 217519 tokens; 7s

## Check: do the lenses work on English text here?

SHOULD: at mid depth the J, J++ and R lenses agree with the model's own next token more often than the logit lens, and all rise toward 100% at the last blocks. ELSE the maps are read at the wrong block.
SHOULD: the S lens names the current input token at the first blocks (top-1 well above 50%), falling with depth. ELSE the S read is wired wrong.

Forward lenses: share of English positions where the lens's top token is the model's own next-token choice.

|   block |   logit |   J++ |   R |
|--------:|--------:|------:|----:|
|       0 |      3% |    1% |  3% |
|       1 |      4% |    2% |  6% |
|       2 |      4% |    0% |  7% |
|       3 |      4% |    0% |  6% |
|       7 |      6% |    6% | 10% |
|      11 |      6% |    8% |  8% |
|      15 |      8% |    6% | 12% |
|      19 |     11% |    7% | 26% |
|      23 |     22% |   13% | 31% |
|      27 |     42% |   22% | 45% |
|      30 |     62% |   50% | 62% |

Forward lenses: KL(model's next-token distribution ‖ lens), nats, lower is closer.

|   block |   logit |   J++ |    R |
|--------:|--------:|------:|-----:|
|       0 |    6.27 | 12.02 | 5.81 |
|       1 |    6.21 | 10.53 | 5.29 |
|       2 |    6.33 |  9.04 | 4.92 |
|       3 |    5.99 | 10.20 | 5.05 |
|       7 |    5.89 |  5.26 | 4.11 |
|      11 |    5.77 |  4.92 | 3.86 |
|      15 |    5.66 |  4.97 | 3.60 |
|      19 |    4.94 |  4.80 | 2.59 |
|      23 |    3.92 |  5.43 | 2.17 |
|      27 |    2.98 |  5.02 | 2.25 |
|      30 |    0.97 |  2.00 | 0.97 |

S lens: share of English positions where the current input token is its top-1 / in its top-10 (whole vocabulary, raw scores).

|   block |   top-1 |   top-10 |
|--------:|--------:|---------:|
|       0 |     60% |      69% |
|       1 |     55% |      64% |
|       2 |     63% |      70% |
|       3 |     30% |      52% |
|       7 |     28% |      47% |
|      11 |     10% |      27% |
|      15 |     10% |      25% |
|      19 |     40% |      64% |
|      23 |     40% |      64% |
|      27 |     27% |      53% |
|      30 |     22% |      43% |

## Reads at the last token of each word


### gaberil_bare, logit lens

| word     | early                                                      | mid                                                        | late                                             |
|:---------|:-----------------------------------------------------------|:-----------------------------------------------------------|:-------------------------------------------------|
| Dobari   | 註冊, сіб, میان, techno, mittler, minHeight                  | Claudia, INN, rayon, poo, alignSelf, souls                 | Luck, hue, exempl, قضاء, hábitos, čiai           |
| hu       | وع, ança, aged, valg, DivElement, intents                  | valg, Excellent, Tat, HEALTH, bad, sentiments              | îtres, 憶, hábitos, apai, sentiments, essentielle |
| puko     | aumento, bicara, árboles, ехала, 寐以求, 만원을                  | calab, emeld, aumento, делиться, 苷, RAFT                   | ceph, vent, jnë, therapy, Nd, ړ                  |
| vah      | 형을, preju, สาย, inery, adoop, шему                         | 위한, 위한, ould, cmc, you, 近距离                                | lg, rschein, 荣光, hh, rb, 一的                      |
| vu       | pou, طلاع, 泻, یره, ports, sevent                           | tận, 雰, Edge, 鏈, ahnya, Oc                                 | Card, шками, illaume, 期的, шкой, ρων              |
| kobala   | dismiss, 死不, 中心医院, financiación, ำนวยการ, Handy            | kekerasan, reçu, ൻ, ateral, cứng, Swansea                  | ştır, marine, frican, 洲, mt, 당                   |
| teli     | บโต, 孔雀, 白斑, aware, usura, vascular                        | Assurance, 山东, ずれ, water, まつ, 琛                            | éfono, èvre, Mumbai, 福尼亚, ensis, 文案              |
| suk      | 을, berry, مند, eau, 北区, passenden                          | PLEMENT, amore, ayah, مند, 夜晚, panjang                     | ursal, рал, rose, роза, thank, CEED              |
| tu       | 발생한, disciplined, ARGET, smoking, debounce, 本案             | Martino, ht, assem, Profile, PPER, Coal                    | 车上, NEL, jours, ลาคม, шению, шения               |
| darakuna | 謀, 盐城市, 的通, 発達, tib, 開発                                    | BackStack, merzen, aVar, Seattle, 発達, Seattle              | Amazon, ächst, Peru, AWS, Amazon, Perú           |
| lo       | Татья, že, っそ, οποίο, 不饱和, 狂犬                              | Pg, leur, 来の, قم, Christmas, tür                           | lắng, oped, siento, CALL, oser, UIS              |
| soca     | теплой, ÜR, 由国家, 子孙, 广泛用于, íz                              | ollen, Austral, AMIENTO, entarios, ebol, Zan               | lettes, ElapsedTime, ventional, 牟尼, untry, Rica  |
| hu       | قة, 岡山, 确定, 確定, Vergleich, InputElement                    | 泽民, anmoins, také, IGHLIGHT, 제품, inkle                     | ਪ, 珀, п, IGHL, ପ, パ                              |
| telagaze | etar, ellschaft, ettings, urope, performance, icznym       | ellschaft, etar, curity, volmente, 트워크, ключение           | ppelin, urope, ぇ, 이션, ע, vous                    |
| hu       | باش, chóng, 世锦赛, 昨夜, také, naud                            | Ｄ, lland, 客邦, brids, istoires, Zentrum                     | ỳnh, ricane, 职守, awei, pital, ésped              |
| valure   | Value, Values, 싼, 价值的, вать, ценностей                     | cherish, pisode, asure, Sq, 싼, รถ                          | auc, ttes, 이션, tta, cence, ns                    |
| na       | 外伤, webu, propre, پرد, вовсе, Mystic                       | propre, own, 延伸至, propio, Quick, propios                   | utilus, țional, terenie, ivation, сти, ţional    |
| F        | emblem, 쓴, ведено, gebracht, milit, EMALE                  | iator, eil, emblem, BUS, timer, timer                      | DR, IG, Hoff, Drive, idelity, ocal               |
| moku     | revered, HttpServletRequest, empfohlen, いっぱい, desired, فوظ | HttpServletRequest, Timber, revered, ersistence, emo, veau | ambique, weather, veau, afka, XXL, рый           |
| hu       | Kay, Kay, référ, ộc, ind, 르몬                               | eriksa, speaker, 르몬, référ, eguei, bitos                   | ỳnh, 职守, pital, 技术有限公司, 价格也, 자본                  |
| sadixi   | patiently, ляр, outu, yan, yen, ulang                      | tour, emi, анием, ên, amaged, الطرفين                      | שראל, тная, èmes, ège, emens, Lanka              |
| laxa     | traction, contents, CLUSIVE, INGLE, ίνεται, ทย             | 利尿, itation, દ, ATIVA, الطرفين, ミー                         | posure, frican, quate, قتصاد, resolver, 牟尼       |
| ro       | 出厂, Carabinieri, gesetzliche, dish, Basel, 大地              | 点钟, entanto, 这些都, ваясь, ràng, 穹                           | ràng, yaume, 嗦, 莽, rỉ, غن                        |
| hu       | 短裙, undred, 르몬, Kal, ast, 宗教信仰                             | регионального, eriksa, 르몬, undred, postcode, aramente      | 点滴, 价格也, ancock, 腌制, ésped, ỳnh                  |
| kobala   | 頂き, repas, tossing, ENARIO, dax, أرسل                      | ateral, 资源化, 至今仍, 天台, attrezzature, 逃走                     | t, ત, 天台, ת, ਤ, të                               |
| laxa     | ニング, 走路, 自用, тна, 没有了, farine                              | Angola, 快, demais, уре, 但要, 包容                             | və, และความ, riques, ENCY, eva, และการ           |
| na       | osiasi, impacting, 溪县, ظر, 抵触, ighbour                     | osiasi, podstawie, 방침, 阿姆斯特, сегодняшний, 륨                | początku, utilus, ZIONALE, 感じです, формирование, 륨 |
| ji       | ourney, upiter, 多吃一些, ambul, panda, 陵区                     | štění, ң, 硕士学位论文, igsaw, oking, actic                      | annes, ourney, štění, väskylä, uxt, ennifer      |
| puko     | limpiar, tería, cean, LoginPage, quoi, мети                | алиментов, 활성화, OUNTRY, všetky, GUILayout, ouncil          | engaruh, vaginal, LOGY, lavorazione, amore, OLOR |
| e        | постро, legant, ehan, ection, velopment, leanor            | quire, galement, Những, ureka, ßer, klä                    | стествен, ureka, leanor, ileen, views, uchar     |
| cin      | 呐, Festival, Basket, locking, arra, iaire                  | 呐, rail, วรรษ, ucle, ngặt, ainty                           | ayet, herited, ning, ocular, 的祝福, ematic         |

### gaberil_bare, J++ lens

| word     | early                                     | mid                                       | late                                |
|:---------|:------------------------------------------|:------------------------------------------|:------------------------------------|
| Dobari   | Bari, Cari, Hari, Bair, Pari, baiki       | 善, Bari, Comuni, Ham, الخير, 狗狗           | Bari, hari, ći, Bad, bai, bani      |
| hu       | Muh, Hu, Muhamm, Abu, HU, bu              | 握手, 伊斯兰, Muslim, Muhamm, guter, gute      | HU, Hu, Muhamm, Худо, Hum, H        |
| puko     | unico, fuga, lento, mio, Italiano, Faro   | Porno, cko, lento, Primo, mio, goto       | Uk, Porno, eko, Mojo, uko, Primo    |
| vah      | vah, vah, pah, yah, Yah, wah              | vah, vah, vih, pah, yah, yah              | vah, vah, V, Veh, vih, wah          |
| vu       | vu, Vuex, Vu, Vu, vu, Vue                 | Vuex, Vu, Vu, vu, vu, Vue                 | Vuex, Vue, Vu, Vue, Vu, vn          |
| kobala   | Cala, Mala, 牙齒, mala, kala, rosa          | Cala, Garda, Mala, 袭击, BAL, 西双版纳          | Cala, BAL, Bali, Bla, Kal, ALA      |
| teli     | oli, Tali, sedi, 油的, ائي, sei             | ائي, oli, Gujarat, petrol, spiaggia, Tela | Tali, eli, eli, oli, Eli, Tela      |
| suk      | Suk, duk, UKM, suk, SMK, 蔗糖               | Suk, SU, 蔗糖, duk, Sultan, Су              | Suk, sukker, suk, 蔗糖, cuk, Suc      |
| tu       | TU, トゥ, TT, LLU, TUT, atu                 | Tu, TU, トゥ, Ту, TT, TU                    | Ту, Tou, Tu, Tu, トゥ, TU             |
| darakuna | 秘鲁, Perú, peru, Bolivia, 乌拉, 矿山           | 秘鲁, Perú, peru, Peru, 亚马逊, Bolivia        | UN, UNA, UNS, UNA, Una, UN          |
| lo       | LO, LO, arlo, relo, Lola, LOG             | LO, Ло, Lou, Lo, Lol, LO                  | LO, Lo, Lo, Ло, LO, 洛               |
| soca     | ocoa, Cocoa, cocoa, coa, coca, 入社         | cocoa, ocoa, mozilla, Cocoa, coa, coca    | ocoa, cocoa, oca, Cocoa, coa, Rica  |
| hu       | HU, HU, Hu, hu, uhu, avu                  | HU, Hu, Hu, HU, avu, hu                   | Hu, HU, Hu, HU, hu, Hua             |
| telagaze | zze, eze, AZE, ază, aze, Zoe              | zze, AZE, eze, azeera, aze, Gaza          | aze, AZE, gaz, Ze, ze, zze          |
| hu       | HU, HU, Hu, uhu, HH, hu                   | HS, HU, Hul, Hu, Hud, HU                  | HU, Hu, Huawei, Hu, hu, HU          |
| valure   | Valerie, werte, asure, 价值观, valuer, Value | 가치, 价值的, 价值观, Value, ценностей, cence     | Aure, ure, URE, dure, UR, 尿素        |
| na       | kana, Nai, 娜娜, vana, ナ, Naomi             | 娜娜, ナ, Nh, นา, Nai, NS                    | NA, Na, Na, Να, NA, Naomi           |
| F        | Fs, FF, VF, ফ, NF, FP                     | NF, FS, FF, FD, Fs, FA                    | F, F, FAM, Ф, F, FUT                |
| moku     | qt, Mvc, Mok, MQ, mok, roku               | وم, MQ, Mvc, Mok, gour, Mou               | Mok, 沐, MO, Mou, MK, mok            |
| hu       | HU, HU, Hu, hud, hu, uhu                  | Hum, Hu, Hud, Hul, hud, HS                | Huawei, Hu, Hu, HU, Huang, hu       |
| sadixi   | xi, Xi, Xi, Ani, XI, aci                  | Xi, Xi, xi, XI, ği, XI                    | Xi, Xi, XI, xi, XI, xi              |
| laxa     | XA, Rasa, Astra, Xia, xa, 税法              | Rasa, Christina, XA, Zara, Ela, Kha       | XA, xa, xa, Xia, Christina, stra    |
| ro       | RO, RO, IRO, iro, thro, RIO               | RO, Ro, 罗那, stro, Ρ, РО                   | Ro, Ro, ro, RO, ro, RO              |
| hu       | HU, HU, HH, Hu, hu, uhu                   | Hum, HU, HS, Hen, Hu, Hrvat               | Huawei, HU, Hu, Hu, hu, Hü          |
| kobala   | Cala, Mala, kala, rasa, pala, 牙齒          | Cala, kyl, kala, Bella, CSL, Mala         | Bella, Cala, tra, Mala, Bla, Bela   |
| laxa     | Rasa, lenta, anda, atta, Lea, maja        | Rasa, koja, and, Lena, wich, Lisa         | rsa, Lisa, ma, Lena, Lama, JA       |
| na       | Nai, vana, kana, 娜娜, NN, NN               | Nai, 娜娜, Nen, НА, ナル, Na                  | NA, Na, Να, Na, NA, Naomi           |
| ji       | Ji, ji, ジ, JI, alti, pli                  | Ji, ji, ジ, JI, jie, jis                   | Ji, ji, ジ, J, JJ, JI                |
| puko     | cacao, unico, Preto, Paso, Pompeo, Piero  | Piero, Preto, Porno, cacao, Pinto, PKK    | Poke, Paleo, Piero, Preto, Pok, Pio |
| e        | エ, AE, AE, Ei, ae, Eug                    | エ, Ea, 埃, Ei, AE, Eug                     | E, Е, Eug, EE, Ea, Ε                |
| cin      | Cin, cin, cin, CIN, cinemas, jin          | cin, Cin, cin, cinemas, ЦИ, 彩电            | Cin, CIN, cin, cin, Cine, cin       |

### gaberil_bare, R lens

| word     | early                                                   | mid                                             | late                                          |
|:---------|:--------------------------------------------------------|:------------------------------------------------|:----------------------------------------------|
| Dobari   | labelText, 善, siz, zufolge, OGO, خوبی                   | OGO, Claudia, película, 善, cultiv, ladr         | Luck, čiai, deeds, Люди, ludzie, Vib          |
| hu       | intents, tạng, CHARACTER, آ, Backbone, ONG              | Excellent, adari, 握手, バ, บา, عبدالعزيز          | îtres, apai, ighbours, manžel, 提携, échange    |
| puko     | 만원을, Irlanda, ziek, рении, Verfahrens, Refs             | mio, calab, labour, ehme, RAFT, kilometres      | therapy, Nd, Kenya, ړ, jnë, ceph              |
| vah      | schulen, 위한, elocity, BH, prowad, أمريكي                | schriften, spl, elocity, 위한, pai, пенсион       | rschein, lg, hh, rb, scheinlich, Bernhard     |
| vu       | 海东, 声が, tận, stránky, Bắc, Attempts                     | lec, vn, alco, coloque, tận, 不良                 | ฒ, illaume, antage, 巴黎, pv, OLUME             |
| kobala   | 手足, atatype, 리스트, siv, 营养素, Inlining                    | frican, 手足, kekerasan, agung, pinang, Inlining  | frican, mt, 洲, 屿, marine, ishop               |
| teli     | 山东, 网上, 带动作用, Sonnen, yec, owod                         | 山东, Gujarat, Water, WOOD, 潮汕, água              | éfono, Mumbai, 福尼亚, èvre, enség, ensis        |
| suk      | ผง, ariah, Padding, ariş, maschinen, vắng               | ผง, ariş, 面料, ariah, panjang, aight             | роза, ursal, CEED, rose, рал, cession         |
| tu       | 分析及, ابع, حية, IPLE, Simmons, 和你的                       | IPLE, Какой, Martino, ابع, éraire, 和你的          | шению, NEL, jours, ลาคม, шения, шении         |
| darakuna | Chile, Yak, 喷雾, 秘鲁, BYU, Jú                             | 秘鲁, Chile, Papua, peru, 喷雾, Yak                 | Perú, 秘鲁, Peru, Amazon, peru, 亚马逊             |
| lo       | mega, eing, vation, LM, mismo, ئه                       | vation, всей, zzi, speaker, ฆษ, uksi            | lắng, oped, vable, oser, alement, zano        |
| soca     | γγ, írit, 林志, ElapsedTime, clave, 延長                    | γγ, Zan, ırı, リング, írit, ircles                 | ElapsedTime, lettes, untry, Rica, ła, etano   |
| hu       | ahah, ahaha, 대체, cerv, 预告片, gede                        | WEST, 昊天, EAST, ekom, Satz, 제품                  | ਪ, 珀, п, ପ, প, پ                              |
| telagaze | conomie, zze, ppelin, urope, ulement, bundet            | urope, ellschaft, conomie, ppelin, 이션, lesai    | ppelin, urope, ぇ, 이션, ellschaft, volmente     |
| hu       | ahah, ahaha, Macy, wt, HH, 选择性                          | нитар, Также, ricane, основная, الطيران, انيت   | ricane, ỳnh, awei, ésped, ropsych, ROTO       |
| valure   | вать, 千金, вание, вым, ценности, вых                     | ценности, 价值的, вым, Val, ценностей, asure       | cence, auc, вым, 이션, нные, ttes               |
| na       | utilus, بلکه, pewno, сегодняшний, протяжении, clipboard | propio, propia, 有空, utilus, issan, propre       | utilus, țional, сти, ţional, terenie, ZIONALE |
| F        | UTURE, landers, EMALE, uchsia, ergus, IF                | FS, Fighters, Mortgage, Nations, ergus, BC      | NF, DR, UE, ocal, Hoff, landers               |
| moku     | pine, revered, aqu, فوظ, ارنة, river                    | dried, andise, winter, ไว, بيق, pine            | ambique, afka, افحة, andise, 哒, рый           |
| hu       | 跌落, 但这, ahaha, ahah, vester, ományos                    | АВ, THU, Также, etem, ذا, trução                | ỳnh, Qing, verlen, awei, ricane, 륭            |
| sadixi   | forbindelse, Subtitle, ゅう, umumkan, Nó, ingatkan        | forbindelse, ゅう, provare, レーション, افته, נג       | тная, שראל, emens, тной, ゅう, ATION            |
| laxa     | كبيرا, ίνεται, olja, ATIVA, チック, ordneten               | كبيرا, ίνεται, ATIVA, formen, AMIENTO, получила | كبيرا, ło, posure, ğı, frican, quate          |
| ro       | phthalm, RR, RM, RB, oth, xy                            | ràng, entanto, phthalm, 病房, ktor, eft           | yaume, ràng, 万象, ابط, 嗦, rỉ                   |
| hu       | itelji, ρή, apesh, ändler, erschaft, vester             | انيت, Percy, ományos, рению, rafos, タミン         | 点滴, ésped, 价格也, 腌制, ancock, انيت              |
| kobala   | 리스트, drums, oncini, 手足, 任何时候, atatype                   | Thành, 리스트, 资源化, perdida, frican, drums         | t, tör, turquoise, ت, të, teal                |
| laxa     | كبيرا, 很少有, チック, 对你, ברה, orta                          | Both, Both, 这两, anf, уре, wife                  | və, таре, และ, และความ, нди, 音乐会              |
| na       | początku, utilus, بلکه, 百川, osiasi, وله                 | osiasi, 륨, 熟的, coronary, 有空, 방침                 | utilus, țional, 륨, ZIONALE, początku, 感じで     |
| ji       | igsaw, Определение, ackson, ennifer, MIG, upiter        | ackson, 硕士学位论文, štění, ён, صدار, igsaw          | štění, väskylä, annes, abetes, ourney, avax   |
| puko     | raspberry, issão, vincial, ubernetes, reator, фессиона  | reator, issão, ologne, ړ, фици, ğan             | amore, lijke, engaruh, edom, اتب, Wah         |
| e        | ureka, lixir, стествен, valuator, Cart, leanor          | ureka, стествен, leanor, orge, legant, manuel   | стествен, leanor, ureka, ileen, ști, indhoven |
| cin      | 呐, チ, herited, Directed, frared, بغي                    | 呐, ucle, utupan, TEGR, チ, Doctor                | ning, herited, ematic, KPK, ners, etics       |

### gaberil_bare, S lens

| word     | early                                              | mid                                             | late                                      |
|:---------|:---------------------------------------------------|:------------------------------------------------|:------------------------------------------|
| Dobari   | abbigli, ストラリア, aduais, деревь, fetiš, ประเภทอาหาร | imoni, بار, 綺麗な, whereIn, Achie, ValuePair      | بار, Mari, Bari, Adriano, adni, avior     |
| hu       | 第二步, 복지, ekkür, 工艺品, 屏蔽, 主持人                       | gute, が良い, wünsche, 演出, Hausti, огромный        | 부드럽, 흉, 휴, buồng, 휴, humble               |
| puko     | нками, innehål, сполни, poke, 我的看法, употребле      | рга, 上个, نقوم, وقعت, pengen, 我去                 | пуска, béco, 上个, føring, 効果を, 痛哭          |
| vah      | vah, yah, şah, вышли, enhances, قام                | vah, Cah, صاح, 领衔, şah, 멈                       | vah, Veh, Wah, Nah, Cah, гаст             |
| vu       | vu, VV, Vu, vu, весьма, 举措                         | vu, VV, Vu, Vu, Avr, 환자                         | vu, Vu, Vu, VV, vu, vn                    |
| kobala   | ELLA, Mala, wała, aval, ala, кала                  | Mala, 珠子, aramel, Calabria, bella, 海盗           | aramel, Mala, ELLA, oba, gradable, pala   |
| teli     | eli, elit, tel, iffany, LI, metall                 | tel, subTitle, elit, metall, eli, tabel         | tel, 电信, eli, teles, stell, tele          |
| suk      | suk, LIK, Suk, lek, suç, sui                       | suk, を使い, cyc, Лук, suç, aseg                   | suk, sleek, sık, سك, cyc, سود             |
| tu       | 街头, tu, 这小子, Ту, поту, تو                          | 街头, титу, ultra, تو, butt, τε                   | تو, 투, トゥ, сту, 투, поту                   |
| darakuna | una, UNA, penuh, etan, guna, Autónoma              | alarını, سانية, turma, 미나, chenken, ancestors   | alarını, una, uno, Autónoma, unan, ército |
| lo       | lo, LO, LO, Lo, lo, Lo                             | lo, Lo, Тро, Lo, LO, lø                         | Lo, Lo, lo, LO, LO, lo                    |
| soca     | cbc, ce, centa, c, så, oce                         | centa, cór, oad, cbc, cca, så                   | oca, eca, osat, 小城, cór, cca              |
| hu       | hu, hm, menek, proudly, hn, encu                   | 香火, phu, 魁, 阿联酋, encu, หอม                      | Hu, Hu, 南湖, Ха, ха, หน                    |
| telagaze | aze, statuses, Бизнес, داده, iste, каза            | aze, IZED, veget, gate, gesch, isée             | aze, azes, gate, Gazette, anzeige, aute   |
| hu       | Hu, hu, Hu, 蛔, ohon, HO                            | Hudson, 南湖, huynh, 飞船, 가을, huấn                 | Hu, Hu, hu, hover, humidity, Hou          |
| valure   | ценности, VALUE, valore, value, قيمة, 价值           | ценности, underscore, قيمة, ворю, valore, VALUE | ures, URE, URRE, ure, uré, urer           |
| na       | na, ナ, NA, النا, Na, ナ                             | ナ, นา, nossa, na, nausea, neigh                 | ナ, NA, ナ, NA, 娜, Anna                     |
| F        | F, F, F, Ф, Ｆ, Ф                                   | Ф, F, F, F, Ｆ, Фор                              | F, F, Ф, Ｆ, Ф, F                          |
| moku     | oku, Goku, Roku, مواق, 悟空, Mora                    | Goku, 木制, Mongo, Mora, Roku, Сочи               | mek, Goku, Попу, Okt, oku, Mike           |
| hu       | Hu, Hu, hu, широкий, 华为, 蛔                         | 南湖, 美丽乡村, 护发, hutan, جو, 가을                     | Hu, ха, hutan, 护发, Hu, руке               |
| sadixi   | i, Xi, Xi, ellit, imi, し                           | Xi, imi, i, ية, zi, xi                          | Xi, XI, иси, zit, Xi, i                   |
| laxa     | a, x, ja, ა, а, ra                                 | slap, ensa, esta, kraft, ças, ança              | esta, CHA, ğa, IZA, ľa, isha              |
| ro       | ro, Ro, ロ, Ro, ro, RO                              | ロ, ro, RO, رو, rou, ro                          | ロ, رو, Ro, ro, Ro, ro                     |
| hu       | Hut, 的组织, 纾, 耳机, 是人类, Hu                           | 耳机, 雇主, 八月, 是人类, 眼底, 与维护                        | énorme, unhealthy, 在华, 豪華, Hu, руке       |
| kobala   | ala, Pala, owała, ELLA, Mala, alas                 | ELLA, šla, scalability, 杀戮, collar, oka         | šla, ELLA, buah, pala, ala, Mala          |
| laxa     | ا, а, esta, a, lla, raja                           | ña, 纸张, esta, 了就, âge, ları                     | ña, ində, esta, يمة, onga, 反差             |
| na       | na, Na, Na, na, نہ, نا                             | na, Jeans, baño, Na, Na, vann                   | န, naan, Na, ナ, ナ, na                     |
| ji       | ji, Ji, ji, jl, физи, jr                           | физи, Ji, ji, pageIndex, jl, jt                 | Ji, jl, ji, ji, uji, jf                   |
| puko     | uko, iedo, 互换, Kündigung, pickle, usco             | iculture, vélo, pickle, usul, ardon, Kündigung  | ikom, uko, stuk, icao, ispo, ppo          |
| e        | e, E, E, Ｅ, Е, E                                   | E, e, ene, エ, Е, е                              | Е, E, e, エ, エ, е                          |
| cin      | Cin, cin, cin, din, Tin, CIN                       | Cin, cin, CIN, chin, Civil, 电影院                 | Cin, cin, CIN, سین, cin, chin             |

### gaberil_ctx, logit lens

| word     | early                                                    | mid                                               | late                                             |
|:---------|:---------------------------------------------------------|:--------------------------------------------------|:-------------------------------------------------|
| Dobari   | nau, termék, classici, sah, lucht, Doug                  | 曾经说过, 网讯, fieldName, 本科毕业生, parm, الشكل           | ズム, 文的, ack, án, language, ų                     |
| hu       | 公开发行股票, изоля, adrat, cúc, ilding, IGHLIGHT              | ertz, 你还是, ikut, BERT, ساعت, 技术有限公司               | ésped, 随着时间的推移, érit, 技术有限公司, OPER, BERT         |
| puko     | LEAR, rappresentare, adastrar, логии, зрения, jnë        | сию, itiva, itivo, QRSTUVWXYZ, 션, ENTIAL          | ání, GRAPH, LEAR, opf, alani, therapy            |
| vah      | ын, Path, ORE, lexical, الذكية, ات                       | carbonate, spl, う, olidays, EFI, 必要があります          | lg, rschein, OOSE, ydro, olics, mi               |
| vu       | anted, ทางการ, طلاع, 之后, fragen, 泻                       | 妈, anted, allem, čer, Fore, wor                   | GAR, ฒ, Deque, шками, 求是, antage                 |
| kobala   | perdida, fuente, wstring, Colombian, liga, attice        | 며, uluh, گران, classname, ңыз, IENT               | loon, frican, годар, ştır, 洲, ikum               |
| teli     | Avatar, enthalten, стру, water, الصد, IGENCE             | hydro, inclusa, rakyat, qual, まつ, IGENCE          | èvre, ścio, 了, èvres, enség, acqua               |
| suk      | berry, 을, مند, hụt, finnes, Lieferzeit                   | long, enjoyment, PLEMENT, amoto, تابعة, ătoare    | ursal, ors, tes, CEED, thank, rose               |
| tu       | 本案, vựng, disciplined, caret, GGLE, 未然                   | ennen, ebbe, cks, массо, vựng, MB                 | ลาคม, NEL, 车上, vựng, entes, ITIONS               |
| darakuna | develop, 的通, 開発, tib, 謀, CRT                             | Boliv, Accomp, 発達, 石门, сообщили, kuat             | façon, ellular, iversity, ირ, ächst, resolver    |
| lo       | οποίο, 팬, Татья, midst, 顯得, 绑定                           | midst, vided, οποίο, 인한, 新興, 팬                    | lắng, siento, eliness, oped, zano, vable         |
| soca     | imento, commod, usted, قيقي, المدني, RIX                 | entst, المدني, 建设项目, lesi, illons, imento         | lettes, lectic, брь, ircuit, enen, щихся         |
| hu       | sent, μαστε, commencer, 者为, лож, blessed                 | СУ, inkle, altern, IGHLIGHT, 있어야, семян           | 职守, ấn, ésped, érc, 珀, 雀跃                        |
| telagaze | volmente, urope, aucoup, ellschaft, imbabwe, дравствуйте | ellschaft, UILD, vous, volmente, 끔, 않은            | ppelin, urope, ע, vous, ぇ, ephy                  |
| hu       | sent, Sent, μαστε, UT, Mich, اعر                         | 必答, central, self, 中矩, ulsion, Ell                | 职守, awei, 东坡, тор, ricane, ỳnh                   |
| valure   | Values, Value, вать, 싼, 的值, pisode                       | oft, る, pisode, cker, grab, 不胜数                   | ns, auc, podob, ngine, ază, xp                   |
| na       | imp, 外伤, 去处, omencl, 整个, 婆婆                              | cruel, 婆婆, ht, nil, ional, 为空                     | utilus, țional, сти, խ, terenie, ürlich          |
| F        | 诚勿扰, razier, Haar, EMALE, ункци, 演义                      | тамо, 诚勿扰, uransi, 会随着, babys, Guardians          | ункци, ahrenheit, uchsia, landers, تسجيل, curl   |
| moku     | فوظ, くちゃ, 涌, 大切, revered, freshman                       | くちゃ, рая, ellement, فوظ, duro, 多岁                 | 危险品, ambique, weather, olver, χ, igneur          |
| hu       | close, ományos, 再造, ickey, Mich, Б                       | lif, Chapter, normal, 中通, tax, NORMAL             | 职守, ftar, indsight, elsing, awei, 贬值             |
| sadixi   | ulang, ляр, outu, yen, 什么叫, ethyl                        | が増, Sue, ON, 百草, ordem, 它们在                       | ном, שראל, ersion, ège, ゅう, დან                  |
| laxa     | 雰囲, Affiliate, 新一代, afi, wszy, events                    | itektur, wszy, ON, 了一道, quate, civile             | egis, frican, resolver, clave, юще, ortic        |
| ro       | ansom, اية, ặc, ishi, pecially, beacon                   | ansom, هلاك, ondon, orts, entanto, 一緒             | ràng, 嗦, 筐, 莽, yaume, rỉ                         |
| hu       | 接着, ften, undred, ifty, ESPN, Ut                         | aramente, четов, découvrir, другую, 咧, соединений | 种植面积, 总产值, 手机站, انيت, 裂缝, 惨叫                     |
| kobala   | gaussian, Introduction, oncini, 尽く, perdida, 把手          | ensation, рске, dito, 形状的, Galleria, sudd         | τ, Tokyo, ત, ת, tissue, 天津                       |
| laxa     | anf, исти, 背面, thetic, BUG, тна                          | 爆裂, стики, 狼狈, Nordrhein, Zambia, 锋利              | きに, 徒步, 礼物, 而变化, Nairobi, стики                  |
| na       | uitable, ighbour, Côte, 抵触, 十全, 岩棉                       | 为标准, 阿姆斯特, competit, ioned, สน, ighbour           | utilus, ught, ucz, ZIONALE, początku, zugeben    |
| ji       | ourney, ambul, upiter, Определение, idity, panda         | idity, szych, 何度, szej, ennifer, новение          | ourney, ockey, acobian, oints, ungle, abetes     |
| puko     | 년대, cean, Киев, identité, ناس, 滋事                        | aliment, Hardy, 행을, 년대, Corporate, lékař          | lijke, lavorazione, Valentine, Vue, Tehran, LOGY |
| e        | leanor, legant, постро, Roche, ifiz, lixir               | ßer, leanor, ited, psilon, cause, 名的              | ureka, leanor, стествен, clip, legant, levation  |
| cin      | 呐, Basket, darkness, 博物院, Festival, ordinate             | 呐, ucle, rail, Detta, adle, Fang                  | ocular, ning, herited, ematic, ny, ayet          |

### gaberil_ctx, J++ lens

| word     | early                                          | mid                                          | late                                 |
|:---------|:-----------------------------------------------|:---------------------------------------------|:-------------------------------------|
| Dobari   | Cari, Hari, Bari, Dai, Pari, hari              | Bari, Sari, ć, Pari, 巴厘, Bali                | Bari, hari, bai, BAR, Sari, Bar      |
| hu       | magyar, Hu, hu, HU, uhu, hu                    | magyar, 匈牙利, Magyar, Hungary, Hungarian, hu  | Hu, HU, HU, Hou, Hu, Huawei          |
| puko     | culo, unico, Pueblo, volcano, eruption, blanco | culo, Pueblo, Preto, Oto, Mojo, palo         | Pok, Poke, puk, Mojo, Uk, poko       |
| vah      | vah, vah, Veh, pah, veh, adah                  | vah, Veh, vah, yah, veh, vih                 | vah, vah, Veh, V, bah, VH            |
| vu       | vu, Vuex, Vu, Vu, vu, VV                       | vu, Vuex, Vu, Vu, vu, vn                     | Vuex, Vu, Vu, Vue, Vulcan, vn        |
| kobala   | Cala, Mala, pala, mala, xBA, kala              | Cala, Bá, Mala, Pala, calab, Bil             | Bla, BAL, Bella, Cala, Bola, Balk    |
| teli     | oli, sedi, Tali, Water, beri, olie             | oli, ائي, 水利, 水性, Tik, sedi                  | eli, Eli, eli, Tali, oli, oli        |
| suk      | Suk, duk, SMK, suk, UKM, ariah                 | Suk, SU, サク, нику, 苏丹, SMK                   | Suk, suk, sukker, 蔗糖, Sik, cuk       |
| tu       | TU, Tu, トゥ, tu, Tu, uu                         | Tu, Ту, Tu, TU, トゥ, TU                       | Ту, Tu, TU, Tu, Tou, TU              |
| darakuna | Bolivia, 秘鲁, 乌拉, 矿山, 雅安, boliv                 | Bolivia, 秘鲁, boliv, Boliv, Peru, 雅安          | UN, UNA, UNA, UNS, Una, UN           |
| lo       | LO, LO, Lola, relo, arlo, allo                 | LO, Ло, Lod, Lola, Lo, Lol                   | Lo, Lo, LO, Ло, 洛, Loot              |
| soca     | coa, ocoa, ACA, OCA, cea, Rica                 | Cra, cea, Sara, coa, Cola, ocoa              | oca, CA, Cocoa, cocoa, ocoa, Ca      |
| hu       | HU, HU, Hu, hu, uhu, Chu                       | HU, HU, Hu, hu, fru, Hu                      | Hu, HU, HU, Hu, hu, Hü               |
| telagaze | zze, AZE, eze, Reze, וז, ază                   | zze, AZE, eze, azeera, Zoe, ζ                | Ze, AZE, aze, ZE, ze, zze            |
| hu       | HU, HH, Hu, uhu, hu, HU                        | Hu, Hul, HU, HH, HU, Hou                     | HU, Hu, Huawei, Hu, HU, hu           |
| valure   | asure, werte, Valerie, valuer, Aure, vale      | Aure, maxValue, Value, Cher, GetValue, asure | Aure, ure, URE, dure, aure, 尿素       |
| na       | kana, ナ, 娜娜, Nai, vana, nai                    | ナ, الني, นา, 娜娜, 娜, Nai                      | NA, Na, Na, Να, NA, Naomi            |
| F        | F, Fs, FS, FF, FP, FF                          | F, FF, xF, F, Fs, Fé                         | Ф, Fs, Fos, F, F, F                  |
| moku     | MO, ску, poku, Mvc, mok, roku                  | poku, MQ, Mou, Mori, وم, Roku                | Mok, Mou, 沐, Molly, mok, MO          |
| hu       | HU, HU, Chu, hu, Hu, Hul                       | Hul, Hum, Hu, Hr, Huawei, HU                 | Huawei, Hu, HU, Huang, Hu, Hul       |
| sadixi   | xi, Xi, Xi, ği, XI, Isi                        | Xi, xi, Xi, XI, XI, ði                       | Xi, xi, Xi, XI, XI, xi               |
| laxa     | XA, Astra, xa, Rasa, Xia, lenta                | xa, XA, Astra, xa, Xia, Zara                 | XA, xa, xa, Xia, XX, X               |
| ro       | RO, IRO, iro, RO, RIO, thro                    | RO, Ro, ORO, RIO, RIO, 罗那                    | Ro, Ro, RO, ro, Roo, RO              |
| hu       | HU, hu, Hu, HU, Hul, hn                        | Hum, Hu, HU, هی, Hul, hu                     | HDC, Hust, Hue, Huawei, HU, Hur      |
| kobala   | Cala, pala, Mala, kala, rasa, ala              | Cala, Bowl, kala, pala, Bella, Bil           | Cala, tasa, Bella, BA, tra, Bil      |
| laxa     | Rasa, anda, lenta, atta, xa, Muda              | 這兩, ambas, sa, Lena, wich, 这两                | Lena, rsa, ha, la, da, qua           |
| na       | ナ, kana, vana, Nai, NN, 娜娜                     | Né, Να, Nai, Nash, НА, Nas                   | NA, Να, Na, Na, Naomi, NA            |
| ji       | Ji, ji, ジ, JI, alti, pli                       | Ji, JI, ji, ジ, jij, jie                      | Ji, JI, ji, J, ジ, jis                |
| puko     | unico, cacao, део, Preto, Pinto, culo          | Piero, Pinto, Preto, Pek, Pueblo, Paulo      | Poke, Paleo, Preto, Piero, poke, Pok |
| e        | エ, AE, AE, Ei, Eug, Ea                         | Ea, エ, Ei, ae, Ев, AE                        | E, EE, Ea, Ei, Е, Ε                  |
| cin      | cin, Cin, cin, CIN, igin, jin                  | cin, Cin, cin, CIN, ЦИ, 彩电                   | Cin, cin, CIN, cin, cin, Cine        |

### gaberil_ctx, R lens

| word     | early                                             | mid                                                        | late                                            |
|:---------|:--------------------------------------------------|:-----------------------------------------------------------|:------------------------------------------------|
| Dobari   | jclass, Singh, Golden, 美股, 学院, 蓝天                 | kamu, 曾经说过, omega, Singh, 生态文明建设, zeggen                   | ズム, ack, Bar, ème, ć, 文的                        |
| hu       | bang, ilding, 渣, ện, BRE, linh                    | magyar, 亚, 십니까, translations, concord, ساعت                | ésped, OPER, érit, 随着时间的推移, ropsych, BERT       |
| puko     | 만원을, ubernetes, DUCT, Irlanda, LEAR, SERVICE      | URED, culo, LEAR, Mö, 了一支, Mojo                            | ání, LEAR, therapy, 된, ść, GRAPH                |
| vah      | spl, schulen, hh, ydro, sence, gil                | spl, Frem, schriften, ళ, ы, Vy                             | rschein, lg, OOSE, indert, ydro, istorical      |
| vu       | vn, tận, 牺, 皆, lombok, 声が                         | 妈, жением, anted, گذ, allem, gjør                          | ฒ, antage, 求是, pug, слу, шками                  |
| kobala   | usterity, 리스트, しくて, atatype, siv, Firenze         | 며, loon, ست, Firenze, 四季度, vedere                          | loon, frican, 洲, Lumpur, hutan, ikum            |
| teli     | freshwater, Water, WOOD, yec, Water, 带动作用         | Water, aqu, óra, 水性, Water, waterproof                     | èvre, acqua, ścio, 로, Mumbai, 福尼亚               |
| suk      | ariah, Padding, ător, berry, vắng, 部门联合           | berry, ariah, IMARY, ariş, 经审理查明, Padding                  | ursal, CEED, роза, ترح, rose, thank             |
| tu       | حية, ابع, GGLE, 不二, Simmons, 后腿                   | 不二, vựng, 国家发展改革委, ennen, IPLE, ológico                    | ลาคม, vựng, NEL, Tu, ITIONS, elage              |
| darakuna | Chile, Yak, BYU, Boliv, 喷雾, Colorado              | 秘鲁, Bolivia, Chile, Boliv, Cord, GLUT                      | iversity, pueblo, Bali, cord, ğı, straße        |
| lo       | eing, uksi, 天宫, mismo, mega, arbe                 | midst, 팬, تح, gend, 인한, Featured                           | lắng, zano, oper, vable, alement, eb            |
| soca     | γγ, été, engg, írit, Пред, リング                    | 而动, щихся, 建设项目, ircuit, clave, evoli                      | ircuit, lectic, lettes, ğı, evoli, Rica         |
| hu       | ahah, ahaha, gede, azel, blessed, elloworld       | gede, 点击右上角, elloworld, ahah, 昊天, СУ                       | ésped, 职守, érc, awei, 珀, ấn                     |
| telagaze | conomie, ppelin, zze, urope, imbabwe, 끔           | urope, ppelin, volmente, ellschaft, 끔, ぇ                   | ppelin, urope, volmente, vous, ellschaft, ע     |
| hu       | HH, ahah, Macy, ahaha, vester, 责任                 | interopRequireDefault, 必答, 自身, ئت, StandardItem, traveling | awei, ésped, ricane, 东坡, ỳnh, 洗涤剂               |
| valure   | вать, вание, 千金, مكن, вым, bbe                    | oft, вать, of, cimal, asure, less                          | cence, auc, ngine, ν, ază, e                    |
| na       | utilus, 可贵, pewno, początku, clipboard, 百川        | ori, utilus, con, clipboard, สน, ď                         | utilus, țional, сти, ţional, ZIONALE, ив        |
| F        | UTURE, erguson, landers, ahrenheit, razier, ergus | Prosec, 要及时, Иванов, тамо, Astra, 要做到                      | ahrenheit, ункци, landers, uchsia, NULL, ergus  |
| moku     | 在马, فوظ, 深层, высшего, 彤, применению               | فوظ, بيق, dại, supper, рая, edBy                           | ambique, بيق, 危险品, افحة, ベーション, igneur          |
| hu       | vester, ományos, elsing, ahah, ickey, 再造          | Percy, ományos, точного, temporal, ahah, зиден             | ftar, awei, 职守, 륭, Cheng, 가치를                   |
| sadixi   | umumkan, forbindelse, Nó, ết, Subtitle, ingatkan  | ゅう, 好多, 了一個, افته, 两旁, umumkan                             | ゅう, ği, emens, ولوج, ación, დან                 |
| laxa     | كبيرا, チック, ebut, リング, ίνεται, ordnete            | 了一道, 了一個, стики, チック, wid, quate                           | egis, endment, كبيرا, frican, 每平方米, clave       |
| ro       | oth, xy, Ρ, aned, phthalm, ktor                   | oth, eah, ev, hat, Ρ, ving                                 | yaume, 万象, ràng, 嗦, oster, xy                   |
| hu       | ományos, الفعال, ρή, vester, NORMAL, elsing       | 从那, четов, Percy, 咧, ARP, とっても                             | انيت, 惨叫, percentage, 电信下载, 种植面积, sinal         |
| kobala   | oncini, Introduction, 리스트, UTION, しくて, 手足         | frican, arikan, ensation, dimension, 统战部, Juda             | tissue, Tanzania, 税务, ત, ت, τ                   |
| laxa     | anf, チック, 很少有, كبيرا, Betrie, 毋庸置疑                | стики, Both, 两者, Both, 这两, iss                             | きに, стики, 土壤中, sign, ialah, рес                |
| na       | początku, 百川, utilus, osiasi, بلکه, ظر            | สน, 为标准, osiasi, Hag, 路上, Brussels                         | utilus, ZIONALE, ught, ucz, Frederick, świet    |
| ji       | igsaw, Определение, Уровень, ฬ, ennifer, ackson   | Определение, igsaw, ฬ, RARY, ennifer, ких                  | ourney, abetes, uxtap, acobian, avax, venile    |
| puko     | raspberry, Floyd, reator, ubernetes, 敬业精神, ترول   | Floyd, alap, фици, ologne, водитель, ترول                  | lijke, vital, Valentine, VERRIDE, 회원, Vue       |
| e        | ureka, стествен, lixir, valuator, legant, leanor  | ureka, leanor, psilon, orge, legant, стествен              | ureka, leanor, стествен, levation, legant, clip |
| cin      | 呐, チ, ucle, frared, deut, بغي                     | 呐, ucle, チ, ější, 活力的, adle                                | ning, herited, ocular, ematic, ny, ners         |

### gaberil_ctx, S lens

| word     | early                                 | mid                                             | late                                  |
|:---------|:--------------------------------------|:------------------------------------------------|:--------------------------------------|
| Dobari   | ari, шня, Vari, atoria, 同士, Bari      | Decrypt, Atari, Achie, 바로가기, đen, Bari          | ARIO, بار, Bari, ari, Mari, Mari      |
| hu       | Hu, hu, HU, Hu, Huawei, Hua           | Hu, HU, Huawei, κυ, Buchanan, трудового         | Hu, HU, Hua, hu, Hu, Wu               |
| puko     | uko, ubo, ukupu, poke, uxt, cancro    | uko, ubo, icao, ukupu, Ukra, κλο                | uko, icao, poke, ubo, пуска, 파괴       |
| vah      | vah, Veh, Cah, Kah, vah, Jah          | vah, Cah, Veh, صاح, 避让, vah                     | vah, Veh, Wah, vah, Nah, Bah          |
| vu       | vu, Vu, Vu, vu, vínc, 举措              | vu, Vu, vu, Vu, ув, seguido                     | vu, Vu, vu, Vu, vn, VV                |
| kobala   | ala, ALA, kala, كا, ola, oba          | ala, Mala, ALA, Galaxy, oba, alar               | ála, ala, ELLA, Kapital, pala, alar   |
| teli     | eli, tel, 티, tiết, Cerita, li         | eli, 铁皮, 特尔, teil, tiết, teoría                 | eli, teil, Tinggi, stell, 桃李, нали    |
| suk      | suk, Suk, συγκ, LIK, suç, sui         | suk, Suk, cyc, Kül, suitcase, исключ            | suk, Suk, Tuk, nauk, cyc, adecu       |
| tu       | tu, Tu, Tu, tu, 街头, ту                | 街头, tu, tuition, сту, Tu, Wyatt                 | トゥ, 투, TU, 투, Tu, tu                  |
| darakuna | una, UNA, unas, penuh, JUN, bundle    | yczną, ountains, bureaux, imiento, tenda, enang | unas, uno, unan, una, yczną, uns      |
| lo       | lo, Lo, Lo, LO, lo, LO                | lo, nello, слово, 洛, Lo, lø                     | lo, Lo, Lo, LO, LO, lø                |
| soca     | orre, oce, scha, centa, ça, så        | 小城, centa, eca, oad, ove, oca                   | eca, oca, osat, 小城, scena, ocene      |
| hu       | hu, Hu, Hu, hm, HU, HO                | Chu, HU, phu, 沮, hu, Hu                         | Hu, Hu, ха, HU, Ха, hu                |
| telagaze | aze, каза, iste, statuses, AZE, داده  | aze, isée, gesch, गए, izzate, IZED              | aze, enze, zen, izzate, isée, AZE     |
| hu       | Hu, Hu, hu, HO, 蛔, HU                 | Hut, hu, patria, Hyd, Hu, Hu                    | Hu, Hu, hu, HU, ха, Huawei            |
| valure   | VALUE, ure, ures, قيمة, valeur, value | ures, urence, валю, VALUE, valore, uré          | ures, URE, ure, urence, utre, валю    |
| na       | na, Na, Na, نا, ナ, na                 | ナ, Na, นา, نا, ナ, na                            | ナ, ナ, NA, 纳, Na, NA                   |
| F        | Ｆ, F, F, F, Ф, f                      | Ｆ, 富民, TensorFlow, Fizz, Festa, ФЕ              | Ｆ, ฟ, ফ, F, Ф, формат                 |
| moku     | oku, Goku, 斯卡, Roku, ODB, poku        | oku, będziemy, poku, تمر, Goku, Memo            | mek, oku, 믹, Goku, トム, Попу           |
| hu       | Hu, hu, Hu, HO, جو, Harris            | جو, ха, Hu, hu, 欧姆, Harmony                     | Hu, Hu, ха, инду, hu, جو              |
| sadixi   | i, Xi, Xi, ị, isi, ivi                | Xi, isti, i, ị, imi, zi                         | Xi, Xi, XI, ši, i, isti               |
| laxa     | a, x, а, ja, yra, ა                   | а, за, AZE, ra, ja, ende                        | xa, ФА, şa, еста, ľa, а               |
| ro       | ro, RO, ロ, Ro, Ro, RO                 | РО, RO, ro, resolutions, ロ, ро                  | 榮, ロ, ro, رو, RO, Ro                  |
| hu       | Hut, Hu, HD, MH, Hu, 的组织              | хи, Où, Harmony, جو, Hut, वह                    | Hip, Hu, FHA, Hu, Hub, 欧姆             |
| kobala   | ala, abad, Pala, ola, ALA, كا         | ilə, ELLA, abilité, ala, Elegant, ABILITY       | buah, бата, ala, illas, ELLA, wali    |
| laxa     | ი, ا, а, ssa, a, aya                  | 纸张, ña, лада, лы, cks, ları                     | mma, ля, refin, erne, azzo, anya      |
| na       | na, Na, Na, na, نا, न                 | na, nam, na, Na, Na, ナ                          | Na, ナ, nam, န, na, naan               |
| ji       | Ji, ji, ji, физи, jl, JI              | Ji, физи, ji, jl, JI, jt                        | Ji, jl, ji, ji, zi, jt                |
| puko     | uko, Kündigung, pickle, uo, iedo, 蠕动  | Kündigung, ucked, ipto, pickle, pton, ardon     | ispo, icao, uko, Kündigung, palo, ppo |
| e        | E, e, Е, е, E, Е                      | E, Е, e, е, エ, Е                                | E, Е, e, エ, E, ENE                    |
| cin      | cin, Cin, cin, din, cin, sin          | cin, Cin, CIN, sin, 찬, Tin                      | cin, Cin, CIN, cin, سین, cin          |

### permuted_ctx, logit lens

| word     | early                                             | mid                                                | late                                                  |
|:---------|:--------------------------------------------------|:---------------------------------------------------|:------------------------------------------------------|
| suk      | 总股本, opérations, rpm, yön, 老师和, qed               | 일이, Daily, täglich, 是個, Peso, 抱抱                   | aggiud, 神社, aku, nhị, жете, роза                      |
| hu       | 璟, 如果觉得, lợi, kim, 体験, abstract                   | hled, 조정, Orth, création, artil, Oc                | awei, wei, Mei, 日の, メイ, ân                            |
| darakuna | 溪县, allocations, 裆, bah, vicepresidente, تزال     | โยบาย, 社會, 销售业绩, messungen, nucleo, يسة            | façon, Gtk, ÁRIO, Bolivia, banana, piedra             |
| soca     | pensando, pensado, piensa, 想到了, قيب, träg         | pensando, 委员, entertained, Muitas, futuristic, Pvt | щихся, enen, letes, を立て, engang, Boliv                |
| vu       | ностью, antic, tận, anted, directories, directory | thern, anted, Fore, غة, conti, Schmidt             | illaume, GAR, vẻ, ฒ, CALE, عد                         |
| telagaze | ellschaft, agle, ilfe, ーション, pués, дова           | vende, 이션, biet, rilievo, junge, ellschaft         | 이션, ppelin, eeee, ephy, urope, 료를                     |
| valure   | Values, Value, 百度知道, werte, 값, 民办                 | iros, Value, change, CALLBACK, peek, karten        | iros, ttes, 이션, pisode, mittlung, ngine               |
| moku     | definit, ッション, revered, LOT, высшего, Tauf        | revered, เต, linux, 西安, ать, saada                 | convent, chocolates, 哒, Brésil, 建议选择, χ               |
| tu       | silent, этими, thousand, этих, 哪位, Cases          | 哪个, Find, 掷, 非金属, 问我, vựng                         | NEL, ần, łac, ỳ, ลาคม, ším                            |
| sadixi   | ulang, yan, yellow, ungkapkan, gelt, Circular     | girlfriend, ately, abetes, pta, anship, bore       | aphrag, yan, ếp, ゅう, ennale, agonal                   |
| lo       | Texans, дание, vary, Radeon, Gob, امية            | Texas, Samsung, Texas, Hyderabad, Galaxy, 乡镇       | lắng, Samsung, Dallas, ïc, Austin, Phone              |
| laxa     | INGLE, 财经大学, ότε, amientos, erder, 为用户提供          | ترین, 易懂, ICON, 无比的, IBILITY, γωγ                  | înement, 合肥, Hyderabad, ющим, брь, Dallas             |
| hu       | 职守, mismo, قة, beings, μαστε, лож                 | inkle, СУ, embora, 泽民, exper, 张三                   | 职守, 도시, derabad, ấn, 개인의, Dampf                       |
| ji       | ourney, Определение, 课余时间, Swimming, panda, पर    | новение, 何度, पर, unes, 數, annis                    | ourney, štění, ennifer, thiệu, żeli, umbled           |
| hu       | でない, 自己在, essian, шения, self, 洛                  | 自身, でない, 恃, 詐欺, 自身的, шения                         | でない, 八一, emann, 개인의, 救, ccione                        |
| cin      | 呐, fant, 博物院, Basket, arra, チ                     | 呐, ucle, チ, дивиду, uous, 附表                       | ocular, ning, 呐, barras, oidal, duda                  |
| na       | ņem, ظر, podstawie, omencl, ürnberg, 锣鼓           | ann, podstawie, ional, 치, ht, ņem                  | utilus, țional, 粹, ught, podstawie, ظر                |
| F        | ункци, 诚勿扰, EMALE, rances, воздей, pulling        | тамо, Guardians, 诚勿扰, യ, tướng, musuh              | 函数的, 값, ункци, 값을, 신문, ku                             |
| Dobari   | ضا, همت, Provision, Lần, 再一次, momen               | 了一遍, همت, 上次, 几次, 次数, 上一次                          | hin, ya, amente, 次的, Austin, الحال                    |
| hu       | escol, ományos, ancement, ickey, cerca, 열         | Michigan, 财产的, adrat, Michigan, French, Minnesota  | Jain, ricane, ỳnh, Cincinnati, jitter, 职守             |
| puko     | ся, Кита, nowledge, графии, cean, vious           | Kabul, ся, scious, 년대, itiva, ajari                | ceph, ministero, ğlu, LOUR, ventional, lijke          |
| vah      | some, s, ить, 了, m, ы                             | s, う, spl, nuit, ын, id                            | lg, rschein, Bernhard, rb, sul, Johnston              |
| ro       | ansom, личие, ràng, اية, EF, doubt                | entanto, ansom, 点钟, هلاك, then, سيما               | ràng, rỉ, 嗦, oster, yaume, 莽                          |
| hu       | 接着, Ut, ifty, ften, Doing, ományos                | aramente, 孙, 件的, DOI, atii, découvrir              | ricane, érc, Jain, essian, 镜检查, aptic                 |
| telagaze | eta, conomics, zze, etzen, дравствуйте, ada       | zze, defaultValue, geber, 何不, queira, 和情感          | valuation, valuate, Washington, Val, urope, valuation |
| vah      | rou, s, ить, Documents, 有事, Sự                    | う, 鱼肉, لاء, nost, spiritual, 物和                    | sul, olics, edral, ybrid, lg, Churchill               |
| na       | сти, osiasi, anjem, erings, Zealand, 슐            | Show, 被别人, ighbour, Reflect, competit, ught        | utilus, ught, ZIONALE, początku, ighbours, ظر         |
| kobala   | perdida, 五指, usterity, iseerd, 了一股, attice        | 矩, 며, resolver, wider, igheid, ateral              | loon, frican, irement, ateral, 昌吉, futuristic         |
| darakuna | Valentino, 储藏, oniques, ahme, atural, ITE         | Principe, 湿气, этими, reddit, schaft, 措手不及          | ச, Social, соц, 社交, 土壤, sociaux                       |
| e        | Cath, leanor, legant, постро, şi, plist           | leanor, legant, bracht, ited, host, vert           | ureka, legant, leanor, lixir, xp, levation            |
| teli     | γγ, entious, Avatar, الصد, Hungarian, Leg         | множ, 七, तरह, ateral, ander, Devon                 | 甘, age, 了, γ, èvre, AGE                               |

### permuted_ctx, J++ lens

| word     | early                                   | mid                                                   | late                              |
|:---------|:----------------------------------------|:------------------------------------------------------|:----------------------------------|
| suk      | Suk, suk, muk, mik, juk, duk            | Suk, SU, Sek, Tak, SK, juk                            | Suk, sukker, asuk, UK, suk, Suku  |
| hu       | Zhu, китай, Xu, Hong, Guang, Huang      | Hong, hk, hong, Hong, HK, китай                       | hong, Hong, Hong, HK, Huang, hk   |
| darakuna | mina, basa, kuna, UNA, kun, Saya        | Bolivia, 乌拉, mina, KCN, kuna, Kun                     | UNA, UNA, kun, Kun, Una, UN       |
| soca     | Rica, ACA, mentale, pca, ocoa, UCA      | Rica, Silvia, mentale, oj, Sj, 骆                      | oca, Rica, coca, uca, ima, inca   |
| vu       | Vu, vu, Vu, Vuex, vu, vn                | Vu, Vu, vu, Vuex, VN, vu                              | Vu, Vu, Vuex, VN, Vue, vn         |
| telagaze | AZE, zze, aze, etze, eze, ază           | AZE, eze, etze, zze, aze, Ez                          | AZ, Ze, ZE, Z, ZE, ze             |
| valure   | asure, werte, Valerie, valuer, dure, 正极 | maxValue, Value, valueType, setValue, Werte, GetValue | Aure, ure, URE, dure, ture, Cher  |
| moku     | MO, mok, Mok, Moon, MK, MQ              | MQ, 袋鼠, Мо, Mato, Moh, mok                            | Mok, mok, 沐, Muk, mok, MOQ        |
| tu       | TU, Tu, tu, Ту, ТУ, Tua                 | Ту, Tu, Tu, TU, TU, トゥ                                | Ту, Tu, Tup, TU, TU, Tu           |
| sadixi   | Xi, xi, ği, Xi, yi, Siri                | Xi, xi, Xi, yi, Adi, Devi                             | Xi, xi, Xi, Yi, yi, xi            |
| lo       | LO, LO, 安徽, Texans, Rio, テキ             | 安徽, 安徽省, texas, Texas, 皖, 巢湖                          | LO, Lo, Lo, LO, Ло, Loot          |
| laxa     | XA, xa, Rasa, Xia, maja, Astra          | xa, Xia, XA, Lea, caja, LX                            | XA, xa, stra, eya, Xia, xa        |
| hu       | HU, HU, Hu, uhu, hu, HH                 | HU, HU, Hust, Hu, Hul, H                              | H, HU, HU, Hu, Hu, hu             |
| ji       | ji, Ji, ジ, JI, pli, jij                 | Ji, ji, JI, ジ, jij, Juz                               | Ji, ji, JJ, 济, J, JI              |
| hu       | HU, HH, Hu, HU, uhu, hu                 | HU, Hu, Hul, hu, HU, Hen                              | HU, ju, Juan, HS, HH, HU          |
| cin      | Cin, cin, cin, CIN, jin, igin           | cin, Cin, cin, Chin, Cina, CIN                        | Cin, CIN, cin, cin, Cine, cin     |
| na       | NN, 娜娜, NN, Nai, nai, onna              | 娜娜, ナ, นา, Nai, Na, 娜                                 | NA, Na, Na, NA, Naomi, นา         |
| F        | F, FP, PF, FF, Fs, FF                   | FF, F, Fs, xF, Фер, Fem                               | Ф, Fs, F, FF, F, FS               |
| Dobari   | Cari, Bari, Hindi, Bai, Nikki, Sari     | 重复, Restaur, повтор, opnieuw, 恢复, 重新                  | Bari, Nikki, Bri, Devi, Bai, Cari |
| hu       | hu, Hu, HU, Hul, Chu, HU                | Hu, Hul, hu, هی, HU, Hust                             | HU, Hust, Huawei, Hu, HU, HS      |
| puko     | culo, unico, Preto, vk, Pompeo, Piero   | Podesta, Undo, Undo, Piero, culo, Pk                  | Poke, Pinto, Pok, Polo, PK, Paulo |
| vah      | vah, vah, pah, yah, Jahrh, Veh          | vah, vah, Veh, yah, veh, pah                          | vah, vah, Veh, VH, vh, V          |
| ro       | RO, iro, IRO, RO, RIO, thro             | RO, ORO, iro, Ro, RIO, Рос                            | Ro, Ro, RO, ro, rospy, RO         |
| hu       | HU, hu, Hu, Hul, HU, Hust               | Hu, HU, Hul, Hust, hu, Hen                            | HS, Hamas, Juan, Hust, HU, HH     |
| telagaze | AZE, zze, aze, ază, άζ, Perez           | zze, AZE, Zaragoza, Perez, Ż, azeera                  | AZ, Ze, Blaze, Zidane, ZE, Zam    |
| vah      | vah, pah, pah, Vaughan, V, vah          | vah, V, Veh, Vä, VH, Vaughan                          | vah, VH, vah, vh, Veh, Vaughan    |
| na       | Nai, 娜娜, vana, NN, NN, ナ                | Nash, Nou, Nai, НА, Na, 娜娜                            | NA, Na, Nash, Na, Naomi, Να       |
| kobala   | Cala, Mala, pala, BAL, kala, xBA        | Cala, Bil, Bella, pala, Bá, Pala                      | Cala, Bella, ALA, Bla, sala, Bil  |
| darakuna | mina, kuna, UNA, kun, masa, UNA         | Kun, ウン, mina, kun, Kans, UNA                         | UNS, UN, UNA, UNA, Un, Luna       |
| e        | AE, エ, AE, Ei, Ea, EI                   | Ea, Ei, エ, ae, Ellie, AE                              | E, Ea, Ei, EE, Ez, Е              |
| teli     | sedi, oli, Tali, Tari, 전기, Eli          | oli, Eli, Tali, sedi, Elli, Tik                       | Tali, Eli, eli, eli, oli, cli     |

### permuted_ctx, R lens

| word     | early                                             | mid                                                        | late                                                     |
|:---------|:--------------------------------------------------|:-----------------------------------------------------------|:---------------------------------------------------------|
| suk      | Sm, macher, Bridge, adventurer, Israël, Random    | Israël, たま, lambda, inker, SF, Пожал                       | nhị, 神社, роза, Сма, aku, kesejaht                        |
| hu       | Taiwan, Ying, Tang, Cheng, Yang, Ling             | 马来西亚, 조정, Taiwan, 深港, 李, Asia                              | awei, wei, hong, Zhu, Mei, Wei                           |
| darakuna | Kak, straße, heter, utzung, simul, ächst          | Bolivia, ictionaries, 視覺, السود, Kak, Blanca               | Bolivia, Ethiopian, ður, erlo, façon, etzung             |
| soca     | mentale, pensando, γγ, 神経, 无虑, الدماغ             | pensando, mentale, dreaming, thinker, cerveau, entertained | Bolivia, Tibetan, ircuit, щихся, 绵阳, Boliv               |
| vu       | tận, allem, anted, Scar, 借条, conti                | anted, tabindex, новь, allem, 建设, conti                    | illaume, ฒ, antage, lưng, 持卡, quez                       |
| telagaze | conomie, ppelin, urope, imbabwe, zze, borah       | Hyderabad, conomie, 이션, Haare, imbabwe, voli               | 이션, ppelin, urope, imbabwe, eeee, volmente               |
| valure   | вать, вание, bagai, مكن, вым, psilon              | asing, 小时, oft, cimal, eri, of                             | ngine, iros, mittlung, 이션, usement, 를                    |
| moku     | высшего, 九江, tự, rice, HttpServletRequest, rantai | texas, 安徽省, QT, saada, India, высшего                      | шно, valueType, 哒, convent, ivated, ไว                   |
| tu       | 你的, ابع, 不二, 你那, Какой, łac                       | vựng, 不二, 你的, Jawab, Какой, ickest                         | NEL, ần, ลาคม, ỳ, ším, ẦN                                |
| sadixi   | forbindelse, ungkapkan, Nó, ết, umumkan, ingatkan | She, 赣州, she, abetes, Sugar, ếp                            | ゅう, ennale, ếp, 达斯, ولوج, aphrag                         |
| lo       | Texans, 安徽省, mega, 魏晋, sẹo, uksi                  | Samsung, 安徽省, Hyderabad, texas, Texas, Самар               | lắng, Samsung, Hyderabad, Dallas, Austin, AMD            |
| laxa     | كبيرا, بيب, eggia, チック, ebut, ordnete             | IBILITY, 長的, 明媚, IBLE, μένο, كبيرا                         | Hyderabad, ющим, 合肥, înement, Pradesh, брь               |
| hu       | 职守, planetary, gede, blessed, вной, acun          | gede, 管理学院, elloworld, 职守, Batu, berto                     | derabad, ésped, 개인의, 职守, sapi, 성급                        |
| ji       | ackson, j, ennifer, annis, igsaw, Определение     | annis, RARY, 哪, ackson, ennifer, पर                        | ourney, żeli, štění, ennifer, uxtap, useppe              |
| hu       | lợi, HH, Macy, elsing, vester, eldon              | 自身, でない, 自身的, 自己的工作, Lester, clc                           | Judy, ji, Jack, 개인의, 快地, JACK                            |
| cin      | 呐, チ, بغي, herited, ucle, мирового                | 呐, チ, ucle, ergy, nect, بغي                                | ning, Cin, ocular, oidal, ematic, CIN                    |
| na       | utilus, сти, ظر, Semb, początku, issan            | сти, issan, ņem, Semb, importe, utilus                     | utilus, țional, 百川, issan, сти, рс                       |
| F        | UTURE, erguson, landers, razier, ergus, ahrenheit | Иванов, тамо, Prosec, Calls, ATTLE, Depot                  | 값, ункци, 값을, 函数的, 신문, ahrenheit                         |
| Dobari   | Hindi, Singh, 学院, ingung, Ja, yah                 | 重复, 重新, 次数, remake, 反复, DDR                                | 次的, Ministro, DB, 复出, amente, yah                        |
| hu       | elsing, vester, ományos, вной, Macy, 再造           | Macy, Lester, 自身, هی, clidean, Mich                        | Jain, Jim, Cincinnati, Jack, ỳnh, jin                    |
| puko     | SERVICE, liar, reator, staan, 만원을, หรา            | ся, ajari, ycling, ན, URED, 了一次                            | ğlu, LOUR, ministero, gether, IOS, strar                 |
| vah      | spl, sence, schriften, schulen, enticator, hh     | spl, ы, schriften, ын, yard, enticator                     | lg, rschein, scheinlich, hh, sul, 紧要                     |
| ro       | oth, Ρ, aned, xy, hm, 刹                           | oth, 次, Ρ, erb, 点钟, anj                                    | ràng, rỉ, yaume, oster, 刹, 嗦                             |
| hu       | ományos, الفعال, Macy, elsing, ρή, Hiz            | dokonce, چار, Lester, ވ, částí, découvrir                  | 独一无, Jain, Mexico, jin, чний, چار                        |
| telagaze | conomie, zze, ppelin, imbabwe, ukunft, volmente   | zze, volmente, emme, arden, きました, 何不                       | valuate, valuation, Washington, volmente, Valentine, Val |
| vah      | spl, 左右, رج, sence, Jessie, самих                 | orn, 紧要, それ, 瘀, istribution, έ                             | sul, olics, 紧要, rschein, رات, ybrid                      |
| na       | utilus, początku, بلکه, osiasi, сти, Semb         | สน, osiasi, ught, Semb, Salle, issan                       | utilus, ught, ZIONALE, początku, utilis, сти             |
| kobala   | 任何时候, Lumpur, 리스트, しくて, Firenze, atatype          | igheid, 며, prevention, perdida, ight, 任何时候                 | loon, frican, irement, 昌吉, Lumpur, ateral                |
| darakuna | Besar, レッジ, utzung, foreach, ومش, arked           | спо, specify, レッジ, dela, ấy, 对的                            | sociaux, Social, sociais, sociale, 社会经济, sociedade       |
| e        | ureka, стествен, legant, lixir, valuator, Cart    | leanor, legant, psilon, ureka, js, ф                       | ureka, leanor, legant, levation, lixir, clipse           |
| teli     | Fountain, èvre, ーパー, Marl, yec, gium              | Marl, èvre, ateral, ઓ, ğin, plate                          | age, RARY, Nadu, hafte, Tel, èvre                        |

### permuted_ctx, S lens

| word     | early                                  | mid                                      | late                                            |
|:---------|:---------------------------------------|:-----------------------------------------|:------------------------------------------------|
| suk      | uk, Suk, 색, 淤, впослед, yy             | sium, sun, reduk, 痺, 겸, 색                | sium, Suzuki, سك, sequ, tuk, 겸                  |
| hu       | thu, Thu, Hu, ju, Kh, hu               | chuva, Kh, duer, Hu, 攜手, 虞               | Hu, hh, ヘ, হ, hu, humidity                      |
| darakuna | una, ENA, zun, usan, JUN, lernen       | yczną, 不下去, entro, ENA, operasi, endente | くん, una, yczną, unas, reffen, ungkan            |
| soca     | oca, så, секу, occa, dea, goal         | occa, umsi, ocas, 有经验, ógicas, ناع       | acha, cara, cę, umsi, eca, omat                 |
| vu       | vu, Vu, vu, vui, Vu, vínc              | vu, vu, 빈, Vu, voul, Vu                  | vu, vu, Vu, Vu, vn, NV                          |
| telagaze | aze, aves, izzate, ache, gaze, ISE     | aze, gesch, aves, acoes, isée, reshape   | aze, zen, aute, izamos, izzate, enze            |
| valure   | valeur, ure, VALUE, value, ures, value | валю, ures, valeur, 利潤, tener, VALUE     | ures, URE, urence, ure, tener, 利率               |
| moku     | oku, Goku, Moon, 电动机, ogo, odos        | będziemy, Moon, oku, 电动机, stort, шому    | шому, 熔融, mkdir, mouth, milk, 開口                |
| tu       | tu, Tu, Tu, tu, تو, 투                  | tu, تو, Tu, Tu, 투, 투                     | tui, トゥ, 투, TU, 투, tu                           |
| sadixi   | i, ị, í, Xi, Xi, і                     | ị, i, zi, 式, 지, xid                      | yi, i, zi, esi, и, ائي                          |
| lo       | lo, Lo, Lo, LO, LO, lo                 | loans, lo, 回复, loom, loan, loan          | Lo, loans, lo, Lo, LO, ило                      |
| laxa     | a, x, yra, sas, xlsx, lsx              | stora, aja, x, adds, sas, اء             | 存放, اء, ľa, xa, Scha, XA                        |
| hu       | hu, Hu, Hu, HU, HO, hd                 | hu, HU, ho, 入住, Hu, Hu                   | Hu, HU, huynh, uhr, huur, hub                   |
| ji       | ji, Ji, ji, JI, Shi, jt                | JI, ji, Ji, jt, Shi, geni                | Ji, jl, ji, JI, ji, jt                          |
| hu       | Hu, hu, Hu, Ho, Wu, Ho                 | Hoe, hu, Hu, Hut, Ho, Ho                 | Hoe, Hu, hygiene, Hu, Gateway, hu               |
| cin      | cin, Cin, cin, Tin, cinemas, chin      | cin, Cin, CIN, cin, dent, Clin           | cin, Cin, cin, سین, CIN, cin                    |
| na       | Na, na, Na, NA, NA, na                 | NA, Na, NA, ナ, na, na                    | NA, NA, sodium, Na, ナ, na                       |
| F        | Ｆ, F, F, F, Ф, f                       | Ｆ, Fizz, F, 富民, フォー, QPointF             | Ｆ, F, ฟ, F, Ф, F                                |
| Dobari   | ari, Atari, ARI, バリ, ahari, Compartir  | برا, Forever, répét, ari, tekr, 보수       | Modification, Bari, ari, repetitive, ARIO, Cara |
| hu       | Hu, hu, Hu, HO, HU, hygiene            | Hu, hu, hygiene, Hut, HU, 欧姆             | Hu, hu, Hu, hd, 欧姆, HU                          |
| puko     | uko, ubo, uvo, usco, poke, buffalo     | uko, Muon, взно, buffalo, ubo, locking   | uko, Muon, icao, пуска, pickle, кладки          |
| vah      | vah, vah, Bah, Nah, nah, Kah           | vah, vah, nah, Pah, Bah, amah            | vah, vah, Veh, amah, Nah, Pah                   |
| ro       | ro, RO, Ro, ロ, Ro, RO                  | РО, ro, RO, ロ, رو, re                    | Ro, رو, ロ, ROD, ro, Ro                          |
| hu       | Hut, Hu, Hu, 的组织, MH, Ho               | Richards, Hut, 卻是, Gut, ORI, Où          | 欧姆, کو, ho, Duplicate, hygiene, Hu              |
| telagaze | aze, aves, iste, èses, зе, azes        | аны, aze, èses, aves, atasets, Lease     | aze, Lease, 이즈, aves, enze, zen                 |
| vah      | vah, vah, Maher, nah, yah, Nah         | vah, 甚, dahil, vah, 韶华, yah              | vah, vah, yah, nah, vell, pah                   |
| na       | Na, na, na, نہ, Na, ન                  | na, nam, ナ, نہ, nè, Naz                  | ナ, na, NA, nam, nas, န                          |
| kobala   | ala, ALA, opol, kala, けれど, 华丽          | Mala, ala, apat, kala, блока, ateral     | Mala, ála, pala, 杀戮, olla, bestät               |
| darakuna | una, unn, un, UNA, ина, jena           | jena, unud, una, вання, owaniu, unn      | una, unan, jena, anan, UNA, enden               |
| e        | e, E, е, Е, E, Е                       | E, Е, e, е, エ, Е                         | E, Е, e, エ, elemen, e                           |
| teli     | eli, 抜き, preci, Semi, LI, ofil         | eli, lemetry, 皮, לת, testi, یقی          | тени, eli, relief, Elli, 丽的, olie               |

### english_ctx, logit lens

| word     | early                                                  | mid                                                           | late                                                        |
|:---------|:-------------------------------------------------------|:--------------------------------------------------------------|:------------------------------------------------------------|
| Consider | هذا, الآن, zunächst, 国庆节, Two, teraz                   | 到目前, двух, pues, 良久, zunächst, الآن                           | ations, 到目前, 下图, подробнее, Cases, прямоуго                 |
| the      | two, three, 这个问题, simplest, Two, 医疗                    | simplest, second, một, two, 문제를, JO                           | case, simplest, equation, cases, Case, scenario             |
| count    | 计数, Counts, count, iš, Count, counts                   | elier, của, Char, ability, แ, ylist                           | erc, inue, подробнее, ability, mundur, DownLatch            |
| that     | Might, you, we, 专门为, produced, might                   | Might, arises, 用于, 行李, arose, arise                           | arises, arose, arise, emerges, entsteht, occurs             |
| the      | bewild, inflicted, ktor, vypl, мы, vous                | aforementioned, would, Might, ovaj, he, мы                    | greedy, simplistic, naive, Reference, user, official        |
| grader   | че, evaluates, 和法律, 通过后, wget, 心胸                      | pickle, Foot, 认可的, suction, 和李, 一天天                           | produces, 会产生, computes, would, Would, generates            |
| will     | be, eventually, eventual, 不会因为, hopefully, iams        | وكيف, 不自觉, 和李, باشد, 和家长, влечь                               | produce, 返回, return, Produce, returns, Return               |
| return   | je, 出一片, 一片, 首先是, Ultimately, 回的                       | 取决于, depends, From, From, monument, Scrap                     | 记, versus, 针对, 假如, Call, Suppose                            |
| the      | oretical, difference, 先是, oret, một, 不仅                | sum, product, number, sum, تعداد, 或是                          | number, número, Number, Number, sum, number                 |
| program  | executed, execution, matic, 代码, program, code          | literally, call, 代码, matic, Golf, calls                       | matic, samples, Samples, scans, sample, 遍历                  |
| samples  | 取样, berichte, タバ, берут, 采, 通常是                        | ätze, probes, discret, 并按, неде, 多达                           | على, 五点, функции, вдоль, puntos, Funktion                   |
| the      | entire, 并根据, 先是, Crom, большое, same                   | 함, 极有可能, pertinent, ivative, 除了在, 围栏                          | 函数, function, functions, function, função, функции          |
| values   | of, của, 彼此, 奇异, values, uffix                         | of, ของ, của, 并按, เ, 除了在                                      | ของ, of, của, της, 域, của                                   |
| of       | выбран, AVAILABLE, uldig, 奇异, المختلفة, varying        | ordin, выбран, appropri, pertinent, 在学生, endono               | функции, 函数, Funktion, fonctions, Funktionen, funções       |
| F        | 银行, 函数, ió, demean, spar, intégr                       | Suites, prescribing, Tcp, コー, Scheduler, treaty               | на, Rin, auf, منتصف, tại, across                            |
| on       | behalf, einander, nect, loads, suatu, arbitrarily      | vertices, discret, suatu, discrete, vertices, intervals       | fixed, 固定的, 固定, Fixed, eine, fixe                           |
| the      | excluded, ses, infected, vicinity, violated, specified | vicinity, relevant, вплоть, various, ühlt, начиная            | specified, 区间, domain, vicinity, interval, widest           |
| fixed    | fixed, 固定的, 固定, fixed, Fixed, Fixed                    | fixed, 固定的, fixed, predetermined, FIXED, 而又                   | array, 网格, grid, Oxford, grid, inspace                      |
| grid     | grid, grid, 网格, ечно, 别墅, physi                        | consisting, 团结协作, Resolution, locations, Resolution, interval | described, specified, mentioned, defined, consisting, shown |
| so       | it, 天然, 它, inherently, 即使, 在选择                         | regardless, it, effectively, 它, 必然, 难免                        | depending, 它, its, it, there, oooo                          |
| on       | behalf, وعلى, الرغم, yx, 点缀, argar                     | every, سبيل, vertices, каждый, الرغم, 不太                      | each, every, каждый, هر, Each, каждого                      |
| the      | smallest, busiest, slightest, specified, 实则, 绘制        | vicinity, slightest, crowded, 临界, زیب, aps                    | vicinity, left, outskirts, sidelines, axis, verge           |
| grader   | Oce, Xét, Pens, 的工作, wget, 妇                           | 层面, 的工作, Occ, 看来, 본, 的大                                       | side, workstation, 的工作, にとって, execution, executing          |
| grid     | ଅ, Sangat, 子供, Lisboa, teg, 鸡精                         | sites, 的手指, sampler, dodge, 分辨率, цена                         | there, Terdapat, terdapat, 就有, There, there                 |
| the      | Peut, angekommen, umes, 也许, same, 依次                   | 呈现出, angekommen, seolah, 分辨率, jQuery, 可能会出现                   | curve, 函数, value, values, функции, value                    |
| count    | 计数, 一下, counts, ers, Counts, count                     | occurs, 取决于, depends, grows, 几乎是, 讥                           | includes, depends, jumped, grows, 将是, 必然是                   |
| is       | omers, otope, 水瓶, 水位, реб, 成活                          | always, always, 而随着, 比分, 如下, omers                            | 恒定, constant, 恒, always, 固定的, fixed                         |
| five     | fold, distinct, zehn, ze, 颜六, jersey                   | distinct, 缺一, 夺冠, fold, 颜六, acre                              | everywhere, regardless, 无论, Regardless, 不论, 无论是在            |

### english_ctx, J++ lens

| word     | early                                                    | mid                                                    | late                                                             |
|:---------|:---------------------------------------------------------|:-------------------------------------------------------|:-----------------------------------------------------------------|
| Consider | Contrast, Augusto, 虑, Consid, Exhib, Aspect              | Contrast, الروسي, 一个简单的, DEFINE, C, Consid             | Cooper, Cooler, Ко, Case, sistema, 曹                             |
| the      | ecosystems, 生态环境, scientifique, 科学与, composta, 生态系统      | gravitational, 家庭教育, ocean, radial, aque, hydro        | case, differential, transformation, case, dynamics, relationship |
| count    | getCount, COUNT, enance, 计数, counts, Counts              | getCount, 副县长, 县域, COUNT, COUNT, Count                 | 副县长, erc, CNT, CNT, COUNTY, Conta                                |
| that     | 放量, اقة, 源于, rằng, 량, прохла                             | 源于, rằng, That, arose, 常用于, 人次                         | arises, emerges, occurs, arose, entsteht, arise                  |
| the      | 公司在, ottle, Компания, 会社, 市场中, beker                     | 公司在, 人所, empresa, машины, beker, Компания              | aforementioned, greedy, gradient, simulator, survey, scanner     |
| grader   | grinder, feeder, exam, grading, verifier, scraper        | operated, camer, implemented, Romero, Adler, 在第        | performs, осуществляет, 会给, 会产生, produces, производить           |
| will     | WILL, 将在, المستقبل, sarà, 将成为, 后将                        | 预计在, sắp, 将要, atil, 예상, WILL                           | 返回, produce, Produce, произвести, return, return                 |
| return   | RETURN, Return, Returns, Returned, Return, Returning     | RETURN, Returned, Return, Rett, getter, Return         | RETURN, Return, Return, Returned, για, untuk                     |
| the      | ən, umfass, 红色, 红色的, gesamte, אר                         | nombre, número, aantal, count, darkest, primero        | nombre, количеству, numero, número, number, количество           |
| program  | 程序的, 执行程序, Program, PROGRAM, execut, PROGRAM             | 程序的, 执行程序, 程序中, Programma, 小程序, PROG                   | PROG, Prog, prog, Prog, 程, Programm                              |
| samples  | Sampler, Samples, Sampling, sampling, SAMPLE, sampler    | Sampler, Sampling, Sampler, SAMPLE, Sampling, SAMPLE   | Sam, SAM, Samuel, Samp, Sampling, Сам                            |
| the      | landscapes, Sampler, участки, 人体的, 样本, 地形                | 구간, участки, เธอ, gái, 函数的, 路段                         | function, 函数的, función, fonction, function, Funktion             |
| values   | Value, setValue, VALUES, 贬值, Valores, contentValues      | ของ, VALUES, Valores, Value, значений, ของ             | ของ, ของ, của, of, μιας, Valu                                    |
| of       | Valores, 函数, необходимое, 值和, των, VALUES                | 函数的, 在各种, 函数, さまざまな, функции, 함수                       | Funktion, function, 函数的, fungsi, функцию, функци                 |
| F        | F, UF, Fs, FP, Fs, VF                                    | Fer, Fon, Fs, Fighters, F, Func                        | Fn, на, Fn, xF, trên, Fs                                         |
| on       | ON, وعلى, ON, AGON, ON, FON                              | وعلى, ON, 了一系列, 间隔, 指定地点, протяжении                   | 固定的, 固定, fixed, suatu, 고정, fixed                                 |
| the      | graphs, regiões, الأرض, 隧道, physiques, 曲面                | 第一段, длиной, начиная, widest, 最长的, lengths             | 区间, specified, domain, vicinity, widest, interval                |
| fixed    | FIXED, Fixed, Fixed, FIX, 不动, fixed                      | FIXED, Fixed, Fixed, 固定的, FixedSize, FIX               | FIXED, Fixed, FIX, FixedSize, predetermined, 定的                  |
| grid     | grids, Grid, Grid, 网格, grid, GRID                        | 网格员, 网格, Grid, GRID, Mesh, Grid                        | Grid, GRID, Mesh, Grid, GridLayout, described                    |
| so       | SO, ソ, Со, 索, โซ, soy                                    | Со, Soares, Sof, SO, So, Со                            | SO, Soares, SO, reso, let, Со                                    |
| on       | ON, وعلى, addOn, ON, ON, andon                           | ON, وعلى, On, ON, ON, وعلي                             | ON, ON, ON, 洋葱, onions, onion                                    |
| the      | waarop, 表面的, Oberfläche, 上的, وعلى, 之上                    | peninsula, 堵车, 附近, 付近, vicinity, region                | outskirts, vicinity, left, sidelines, widest, busiest            |
| grader   | grinder, simulator, commissioner, charger, feeder, guild | 的身上, 作用下, اجرا, environment, runtime, 的大               | side, Side, itself, 侧, Side, herself                             |
| grid     | grid, 网格员, grids, grid, Grid, GRID                       | 网格员, 网格, Mesh, spacing, GRID, mesh                     | terdapat, GRID, 栅, GridLayout, Mesh, Grid                        |
| the      | 有大, appearance, immagini, images, 摹, waarop              | 到处都是, stej, 景色, waarop, 划分为, 实景图                       | curve, 曲线, 函数的, 曲线的, curves, curve                               |
| count    | cnt, getCount, 计数, counts, COUNT, Count                  | getCount, Count, Grow, Count, count, 计数                | includes, Includes, inclui, Includes, incluye, includes          |
| is       | 不小于, NIS, BIS, AIS, setIs, 很高的                           | always, toujours, constant, incremented, всегда, 发生了变化 | constant, 固定的, constant, 恒定, always, toujours                    |
| five     | деся, cinque, five, Five, cinqu, cinq                    | Five, cinque, 在五, quinto, five, 的五                     | 无论是在, 无论, 无论在, 在五, Five, 无论是                                     |

### english_ctx, R lens

| word     | early                                                       | mid                                                          | late                                                     |
|:---------|:------------------------------------------------------------|:-------------------------------------------------------------|:---------------------------------------------------------|
| Consider | 将一个, yourself, 到目前, 这样的情况, examining, amantes               | небольших, 一个简单的, situazioni, 到目前, Lets, 良久                  | ations, 到目前, 下图, cazul, подробнее, Cases                 |
| the      | ประกอบ, biological, seguenti, dihad, chemical, complexities | dynamics, seguenti, simplest, Sym, scenario, inverse         | case, differential, case, simplest, Case, scenario       |
| count    | ability, ables, 计数, Counts, versus, counts                  | ability, ของการ, aantal, of, count, される                      | erc, inue, ability, DownLatch, enance, ervis             |
| that     | vron, 님을, happened, occurred, объем, encompasses            | arose, arises, فقال, 源于, happened, 誇る                        | arises, arose, emerges, accompanies, arise, emerged      |
| the      | poszczegól, 某人, 好呢, authorities, 某一个, fullest               | aforementioned, ovaj, poszczegól, 好呢, 某人, 人所                 | greedy, naive, aforementioned, Reference, user, gradient |
| grader   | expects, evaluates, assess, receives, accepts, examines     | implemented, collects, identifies, operates, Evelyn, imposes | 会产生, produces, performs, obtains, achieves, 会对           |
| will     | бъде, буде, ولن, undergo, be, 不會                            | бъде, داشته, であろう, undergo, upcoming, 不自觉                    | produce, Produce, return, 产生, 產生, yield                  |
| return   | upon, deltas, beep, 回来的, 回的, optimized                      | From, choc, 取决于, monument, upon, From                        | 针对, Call, 假如, Call, 简称, versus                           |
| the      | smallest, simplest, difference, lion, 越多, number            | sum, banyaknya, количество, intersection, 降水量, sums          | número, Number, numero, number, количество, sum          |
| program  | executed, Program, matic, program, executable, 代码           | executed, executing, ran, executable, 运行, sequence           | matic, searches, scans, starts, examines, explores       |
| samples  | 自然风光, RX, monoc, jitter, εύ, gam                            | probes, 自然风光, ويق, 不均匀, rentan, discret                      | Funktion, على, polyval, Ở, вдоль, função                 |
| the      | entire, entirety, contours, coastline, 数据进行, 完整地            | curves, участки, contours, funzione, curve, 并作               | function, função, Funktion, 函数, 函数的, Functions           |
| values   | โกร, imme, близи, magnesium, olving, Are                    | 在各个, oi, auprès, 都能够, of, sequentially                       | ของ, of, της, μιας, của, 域                               |
| of       | さまざまな, carbohydrates, koje, 和各种, TEN, 在不同的                  | функции, さまざまな, 和各种, 在各个, препарата, 某一                      | Funktion, функции, Funktionen, 函数, fonctions, Functions  |
| F        | erguson, UTURE, ahrenheit, UND, razier, Darling             | ącego, Headquarters, Leak, Function, prescribing, nergy      | across, на, บน, 在各个, Across, Rin                         |
| on       | behalf, وعلى, النحو, occasion, clipped, kívül               | behalf, vertices, sampled, discret, stations, suatu          | fixed, 固定的, фик, Fixed, Fixed, suatu                     |
| the      | walls, infected, waves, vicinity, 等内容, islands              | vicinity, longest, lengths, widest, waves, 禁区                | specified, domain, widest, 区间, specified, диапазоне      |
| fixed    | 不变的, lod, 不移, agenda, immutable, fx                         | fixed, predetermined, 固定的, Fixed, 不变的, preset                | array, 网格, positions, grid, Uniform, inspace             |
| grid     | Savannah, Sahara, sails, spanning, Orth, 的问候                | spanning, parcels, locations, consisting, ranging, intervals | described, mentioned, specified, defined, shown, cent    |
| so       | it, 它, it, they, 就有了, Whenever                              | 必然, 无论, 难免, inherently, 可知, it                               | its, оно, depending, imagine, depending, 它               |
| on       | وعلى, behalf, eday, النحو, occasion, 之交                     | وعلى, behalf, سبيل, 高架, occasion, 望去                         | occasion, each, каждый, каждого, каждом, jedem           |
| the      | vicinity, smallest, outset, brink, backdrop, walls          | vicinity, brink, près, peninsula, axis, 拐点                   | vicinity, outskirts, sidelines, verge, widest, brink     |
| grader   | 们的, глазах, 的美, sees, MAC, 的心灵                              | hosts, 层面, runtime, 面前, 层面的, 环境下                             | side, 而言, behalf, CPU, にとって, platforms                   |
| grid     | sails, Sahara, 벗어나, sekitarnya, Bahamas, planes             | map, populated, spacing, Map, Map, overlaps                  | Terdapat, terdapat, there, 就会有, spacing, 就有              |
| the      | 絵, 这种人, 会出现, 更是一, distances, 每件                             | 呈现出, seolah, 到处都是, 分辨率, totul, 不承担任何                         | curve, 曲线, функции, 函数的, curves, 函数                      |
| count    | 计数, counts, Counts, Россия, totals, 的人数                     | occurs, определяется, counts, 一数, 数是, grows                  | includes, Includes, INCLUDE, Includes, grows, increases  |
| is       | shown, portrayed, 首先要, synonymous, omers, accounted         | always, always, synonymous, consistent, ALWAYS, evident      | 恒定, constant, fixed, always, 固定的, constant               |
| five     | деся, Thirty, пять, 六个, Five, hundred                       | надцать, uut, 创伤, hj, crowned, patriotic                     | 不论, 无论在, 无论是在, 无论, Regardless, Regardless                |

### english_ctx, S lens

| word     | early                                                          | mid                                                             | late                                                    |
|:---------|:---------------------------------------------------------------|:----------------------------------------------------------------|:--------------------------------------------------------|
| Consider | Consider, Consider, consider, considers, consider, considering | Consider, consider, considers, Consider, considering, considera | consider, 考慮, Considering, considers, considerare, 需要考虑 |
| the      | The, Consider, Consider, The, nThe, The                        | Consider, Рассмотрим, nThe, Consider, The, consider             | nThe, Рассмотрим, The, Dalla, 简述, Century               |
| count    | count, Count, Count, counts, count, Counts                     | count, Count, counts, Count, Counts, counts                     | count, Count, Count, counts, count, counting            |
| that     | that, that, That, That, que, THAT                              | that, that, That, que, That, THAT                               | that, that, THAT, WHICH, That, lesquels                 |
| the      | bahwa, THE, nThe, that, that, que                              | bahwa, InThe, nThe, that, Lorsque, 这与                           | nThe, the, The, THE, InThe, ethe                        |
| grader   | ader, ders, टर, ều, ador, gian                                 | lider, NSDictionary, lord, 衫, locator, udge                     | istrator, 감독, mpr, gregator, shader, Picker             |
| will     | Will, will, will, Will, sẽ, WILL                               | will, Will, will, Will, sẽ, akan                                | will, Will, will, Will, sẽ, WILL                        |
| return   | returned, return, returning, returns, return, return           | returned, return, returning, return, return, returns            | returning, returned, retorn, RETURN, returns, 回來        |
| the      | The, the, The, The, nThe, the                                  | The, nThe, the, the, مثل, The                                   | the, The, nThe, uneven, the, ethe                       |
| program  | program, programs, program, Program, Programs, Program         | program, programs, program, programs, Program, 的程序              | programs, program, programs, program, Program, Program  |
| samples  | samples, Sampling, sampling, sampled, Sampling, sample         | sampled, Sampling, Sampling, sampling, สำรวจ, Samples           | Sampling, sampled, samples, Samples, Sampling, sampling |
| the      | THE, The, THE, the, nThe, the                                  | ตรวจสอบ, The, 需要将, narrativa, approximate, demonstrating        | nThe, thew, the, Dalla, Expanded, ремен                 |
| values   | values, Values, value, Werte, valeurs, values                  | values, Values, value, quantities, flavors, 时间段                 | values, Values, value, flavors, qualities, quantities   |
| of       | of, OF, Of, значений, of, Of                                   | ของ, of, של, of, quantities, ของการ                             | Of, ของ, of, of, thức, của                              |
| F        | Ｆ, F, F, F, f, f                                               | функций, Festa, Ｆ, cpf, افع, Tactics                            | Festa, функций, ФС, افع, encji, Font                    |
| on       | on, On, ON, ON, on, på                                         | on, På, aboard, onto, på, on                                    | onto, on, บน, บน, on, aboard                            |
| the      | the, 请在, THE, the, The, THE                                    | the, 要坚持, THE, dalla, 登上, THE                                   | thew, the, 粮油, منظمة, InThe, 春季                         |
| fixed    | fixed, fixed, Fixed, 固定, Fixed, 固定的                            | Fixed, fixed, fixed, predetermined, Cố, 既定                      | Fixed, Cố, fopen, fixed, Fixed, 固有                      |
| grid     | grid, Grid, grid, grids, Grid, grid                            | grid, lưới, Grid, Grid, grids, 十九大                              | Grid, grids, grid, grid, 电网, GRID                       |
| so       | so, So, so, So, 所以, So                                         | so, so, So, So, So, するので                                        | so, So, so, So, così, なので                               |
| on       | On, On, on, on, ON, On                                         | On, On, on, on, På, ON                                          | on, On, On, on, ON, On                                  |
| the      | the, บน, sulla, on, THE, 请在                                    | InThe, During, На, On, บน, On                                   | InThe, onth, options, nThe, روی, На                     |
| grader   | agger, ader, ador, ator, lord, टर                              | ерь, Patel, スター, дь, Jenner, leaflet                            | bler, uder, shader, halter, solver, trum                |
| grid     | grid, Grid, grids, Grid, grid, grid                            | grid, grids, Grid, ridge, chantier, GRID                        | grid, Grid, grids, GRID, grid, grid                     |
| the      | whose, THE, die, The, the, tada                                | 某一天, whose, nighttime, bahwa, wherein, bestselling              | nThe, The, the, bestselling, ethe, WordPress            |
| count    | count, counts, Count, count, Count, Counts                     | counts, count, Count, counts, Counts, Count                     | count, counts, counts, Count, Count, counted            |
| is       | is, are, was, were, Is, was                                    | is, sont, was, are, were, são                                   | is, was, Is, is, was, êtes                              |
| five     | five, five, Five, Five, cinco, seven                           | five, five, cinco, seven, dieci, 在五                             | five, dieci, five, семь, nineteen, 在五                   |

## Check: rank of an English word itself at its own position (english_ctx)

Rank among the 217519 display tokens, 1 is best, of the word's own token (any case) in the read at its last token. Median over the words of the English control sentence that are one display token.

| lens   |   early |   mid |   late |
|:-------|--------:|------:|-------:|
| logit  |    3094 |  3995 |  45828 |
| J++    |       3 |     5 |     36 |
| R      |     931 |  1287 |  32688 |
| S      |       1 |     1 |      1 |

(26 words. Chance is about 108759.)

## Rank of the guessed English gloss at each Gaberil word

The gloss was written before any lens was run (src/gaberil/prompts.py GLOSS). Rank 1 is best. `own` = at the word in gaberil_ctx; `bare` = same word with no English context; `other word, same slot` = the slot holds a different Gaberil word (permuted_ctx); `other slots` = median rank of the same gloss at the other Gaberil words of gaberil_ctx.
SHOULD: if the coined word carries the meaning, `own` is far below `other word, same slot` and `other slots`. If only the context carries it, the three are alike.


### logit lens, mid band

| word     | gloss           |    own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|-------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |  20088 |   4115 |                   19709 |         29086 |
| hu       | the/it          |  14368 |   5118 |                         |         13840 |
| puko     | count/answer    | 104856 | 143466 |                  104680 |         39676 |
| vah      | that/which      |  26463 | 108440 |                  140377 |         18442 |
| teli     | will            |  19640 |  36544 |                   66427 |         66198 |
| suk      | return          |  62981 |  69853 |                   17950 |         16111 |
| tu       | to              |  86630 | 139255 |                         |        100310 |
| darakuna | work            | 121616 |  88649 |                   46332 |         72294 |
| hu       | the/it          |  10439 |  53109 |                         |         13840 |
| telagaze | samples/sampler |  13805 |  51161 |                     140 |         16486 |
| hu       | the/it          |    778 |  35408 |                         |         13840 |
| valure   | values/value    |     39 |    133 |                   34892 |         22485 |
| na       | of/at           |   4886 |  14391 |                         |         13671 |
| F        | F               | 128370 | 114864 |                         |         37921 |
| moku     | on              |   5589 |   8180 |                   85396 |          6700 |
| hu       | the/it          |   5844 |  21363 |                         |         13840 |
| sadixi   | fixed           |  18984 |  69416 |                   55057 |         40411 |
| laxa     | grid            |  10868 |  68687 |                   17537 |         37457 |
| ro       | so              |    724 |   6330 |                         |         45356 |
| hu       | the/it          |  10995 |  37906 |                         |         13840 |
| laxa     | grid            |  62531 | 110226 |                  137843 |         37457 |
| na       | of/at           |  77872 |  54005 |                         |         13671 |
| ji       | that/its        |  14796 |  31476 |                    7913 |         16472 |
| puko     | count/answer    |  25018 |  32265 |                   34948 |         39676 |
| e        | is              |  17412 |  77658 |                         |         51385 |
| cin      | five            |  81613 |  87662 |                   61917 |         54717 |

### J++ lens, mid band

| word     | gloss           |   own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |  9959 |     24 |                   34516 |         35347 |
| hu       | the/it          | 33106 |  52604 |                         |         15397 |
| puko     | count/answer    | 81612 | 136077 |                   48257 |         51819 |
| vah      | that/which      | 17188 |  19937 |                   22293 |         28204 |
| teli     | will            | 69239 | 106024 |                   66368 |         71963 |
| suk      | return          | 65182 |  78086 |                   26052 |         16634 |
| tu       | to              |  1566 |   1299 |                         |         35020 |
| darakuna | work            | 69651 |  49028 |                   31230 |         51417 |
| hu       | the/it          | 74049 | 117180 |                         |         15397 |
| telagaze | samples/sampler | 23391 |  37686 |                   37019 |         51498 |
| hu       | the/it          | 42798 |  64464 |                         |         15397 |
| valure   | values/value    |     3 |      4 |                   41117 |         40667 |
| na       | of/at           | 10620 |  36296 |                         |         10757 |
| F        | F               |     1 |     24 |                         |         26069 |
| moku     | on              | 30456 |  19755 |                   13210 |          8232 |
| hu       | the/it          | 30838 |  66679 |                         |         15397 |
| sadixi   | fixed           | 43063 | 106873 |                   74862 |         55151 |
| laxa     | grid            | 16911 |  83371 |                  111561 |         78915 |
| ro       | so              |  3264 |  11573 |                         |         40551 |
| hu       | the/it          | 26811 |  63502 |                         |         15397 |
| laxa     | grid            | 35019 |  96492 |                  188754 |         78915 |
| na       | of/at           |  6152 |  19136 |                         |         10757 |
| ji       | that/its        | 13698 |  22652 |                    8063 |         32393 |
| puko     | count/answer    | 45143 |  69459 |                   17606 |         51819 |
| e        | is              | 97533 | 125362 |                         |         37607 |
| cin      | five            | 75122 |  98937 |                   58659 |         54633 |

### R lens, mid band

| word     | gloss           |    own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|-------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |  36318 |    995 |                   47970 |         30802 |
| hu       | the/it          |  45756 |  80389 |                         |         43291 |
| puko     | count/answer    |  71360 | 151281 |                   39306 |         45119 |
| vah      | that/which      |  51416 |  61735 |                   67081 |         21698 |
| teli     | will            | 116086 | 136808 |                  101634 |        116180 |
| suk      | return          |  64754 |  62403 |                   23556 |         21080 |
| tu       | to              |  31757 |  80640 |                         |        104544 |
| darakuna | work            |  87740 |  68651 |                   53557 |         45630 |
| hu       | the/it          |  54830 |  74364 |                         |         43291 |
| telagaze | samples/sampler |  33218 |  67600 |                    3284 |         24094 |
| hu       | the/it          |   7047 |  56345 |                         |         43291 |
| valure   | values/value    |     14 |     12 |                   43323 |         27695 |
| na       | of/at           |  14392 |  18089 |                         |         26023 |
| F        | F               |  58594 |   2916 |                         |         23140 |
| moku     | on              |  23714 |  13500 |                   11351 |         11582 |
| hu       | the/it          |  45419 |  91136 |                         |         43291 |
| sadixi   | fixed           |  18676 | 124106 |                   66770 |         31612 |
| laxa     | grid            |   8555 |  74389 |                   44920 |         39259 |
| ro       | so              |   4774 |  12924 |                         |         93745 |
| hu       | the/it          |    492 |  27852 |                         |         43291 |
| laxa     | grid            |  42993 | 125154 |                  146713 |         39259 |
| na       | of/at           |  31657 |  12128 |                         |         26023 |
| ji       | that/its        |  20747 |  31229 |                    6534 |         25328 |
| puko     | count/answer    |  19222 |  29207 |                   12188 |         45119 |
| e        | is              |  93285 | 131296 |                         |         63857 |
| cin      | five            |  48369 |  88588 |                   99383 |         69619 |

### S lens, mid band

| word     | gloss           |    own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|-------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |   8520 |    668 |                   54180 |         24864 |
| hu       | the/it          |  78306 |  49707 |                         |         26630 |
| puko     | count/answer    |  33836 |  77856 |                   21270 |         30193 |
| vah      | that/which      |   3983 |   4714 |                   45358 |         40402 |
| teli     | will            |  27756 |  50777 |                   73813 |         70346 |
| suk      | return          |  61106 |  55649 |                   51611 |         19079 |
| tu       | to              |    165 |    100 |                         |         29453 |
| darakuna | work            |  35158 |  69825 |                   62377 |         27562 |
| hu       | the/it          |  11531 |   6502 |                         |         26630 |
| telagaze | samples/sampler |  11479 |  12485 |                   57979 |         41329 |
| hu       | the/it          |  10667 |   6715 |                         |         26630 |
| valure   | values/value    |      4 |      6 |                   23939 |         14035 |
| na       | of/at           |   2569 |   1103 |                         |         22738 |
| F        | F               |     15 |      2 |                         |         48064 |
| moku     | on              |  72516 |  75846 |                   64190 |         26692 |
| hu       | the/it          |  22083 |  11982 |                         |         26630 |
| sadixi   | fixed           |   2372 |   1533 |                   38564 |         18055 |
| laxa     | grid            |  49667 |  48979 |                   96980 |         32987 |
| ro       | so              |    182 |    763 |                         |         33482 |
| hu       | the/it          |   1624 |   3428 |                         |         26630 |
| laxa     | grid            |  61433 |  58570 |                   84974 |         32987 |
| na       | of/at           |   2648 |   4953 |                         |         22738 |
| ji       | that/its        |  14606 |   5459 |                   16484 |         33488 |
| puko     | count/answer    |  27847 |  44595 |                   25816 |         30193 |
| e        | is              |  12344 |   7359 |                         |         36951 |
| cin      | five            | 119094 | 152895 |                   81316 |         88178 |

### Median rank over the coined content words (function-like words left out)

| lens   | band   |   own |   bare |   other word, same slot |   other slots | own < other slots   |
|:-------|:-------|------:|-------:|------------------------:|--------------:|:--------------------|
| logit  | early  | 46219 |  65894 |                   66428 |         44006 | 7/15                |
| logit  | mid    | 20088 |  68687 |                   46332 |         37457 | 9/15                |
| logit  | late   | 53044 |  96276 |                   58761 |         53828 | 5/15                |
| J++    | early  | 43796 |  51937 |                   45664 |         53505 | 8/15                |
| J++    | mid    | 35019 |  69459 |                   37019 |         51498 | 10/15               |
| J++    | late   | 35252 |  54178 |                   45537 |         52143 | 11/15               |
| R      | early  | 30477 |  36338 |                   35031 |         33418 | 6/15                |
| R      | mid    | 36318 |  67600 |                   44920 |         31612 | 7/15                |
| R      | late   | 73603 |  94856 |                   49951 |         44806 | 7/15                |
| S      | early  | 40198 |  66590 |                   56228 |         38065 | 8/15                |
| S      | mid    | 27847 |  48979 |                   54180 |         30193 | 8/15                |
| S      | late   | 22155 |  20807 |                   49525 |         27075 | 7/15                |

## Does a read follow the word or its slot?

Cosine between the z-score reads of two positions, mean over pairs. permuted_ctx has the same slots as gaberil_ctx with the coined content words moved around.
Caveat: the same word ends in the same token, so `same word, other slot` is high at early depth for that reason alone.

| lens   | band   |   same word, other slot |   other word, same slot |   other word, other slot |   same word and slot, context removed |
|:-------|:-------|------------------------:|------------------------:|-------------------------:|--------------------------------------:|
| logit  | early  |                    0.79 |                    0.39 |                     0.28 |                                  0.89 |
| logit  | mid    |                    0.60 |                    0.40 |                     0.21 |                                  0.77 |
| logit  | late   |                    0.68 |                    0.31 |                     0.25 |                                  0.83 |
| J++    | early  |                    0.92 |                    0.30 |                     0.28 |                                  0.95 |
| J++    | mid    |                    0.85 |                    0.39 |                     0.34 |                                  0.89 |
| J++    | late   |                    0.86 |                    0.42 |                     0.38 |                                  0.94 |
| R      | early  |                    0.90 |                    0.22 |                     0.15 |                                  0.94 |
| R      | mid    |                    0.74 |                    0.33 |                     0.20 |                                  0.81 |
| R      | late   |                    0.70 |                    0.31 |                     0.24 |                                  0.83 |
| S      | early  |                    0.86 |                    0.22 |                     0.16 |                                  0.92 |
| S      | mid    |                    0.81 |                    0.31 |                     0.20 |                                  0.87 |
| S      | late   |                    0.84 |                    0.29 |                     0.24 |                                  0.90 |

## Summary: gaberil_ctx, mid band, top tokens per lens

| word     | gloss guessed before   | logit                                             | J++                                          | R                                                          | S                                               |
|:---------|:-----------------------|:--------------------------------------------------|:---------------------------------------------|:-----------------------------------------------------------|:------------------------------------------------|
| Dobari   | good/again/now         | 曾经说过, 网讯, fieldName, 本科毕业生, parm, الشكل           | Bari, Sari, ć, Pari, 巴厘, Bali                | kamu, 曾经说过, omega, Singh, 生态文明建设, zeggen                   | Decrypt, Atari, Achie, 바로가기, đen, Bari          |
| hu       | the/it                 | ertz, 你还是, ikut, BERT, ساعت, 技术有限公司               | magyar, 匈牙利, Magyar, Hungary, Hungarian, hu  | magyar, 亚, 십니까, translations, concord, ساعت                | Hu, HU, Huawei, κυ, Buchanan, трудового         |
| puko     | count/answer           | сию, itiva, itivo, QRSTUVWXYZ, 션, ENTIAL          | culo, Pueblo, Preto, Oto, Mojo, palo         | URED, culo, LEAR, Mö, 了一支, Mojo                            | uko, ubo, icao, ukupu, Ukra, κλο                |
| vah      | that/which             | carbonate, spl, う, olidays, EFI, 必要があります          | vah, Veh, vah, yah, veh, vih                 | spl, Frem, schriften, ళ, ы, Vy                             | vah, Cah, Veh, صاح, 避让, vah                     |
| vu       |                        | 妈, anted, allem, čer, Fore, wor                   | vu, Vuex, Vu, Vu, vu, vn                     | 妈, жением, anted, گذ, allem, gjør                          | vu, Vu, vu, Vu, ув, seguido                     |
| kobala   | grader                 | 며, uluh, گران, classname, ңыз, IENT               | Cala, Bá, Mala, Pala, calab, Bil             | 며, loon, ست, Firenze, 四季度, vedere                          | ala, Mala, ALA, Galaxy, oba, alar               |
| teli     | will                   | hydro, inclusa, rakyat, qual, まつ, IGENCE          | oli, ائي, 水利, 水性, Tik, sedi                  | Water, aqu, óra, 水性, Water, waterproof                     | eli, 铁皮, 特尔, teil, tiết, teoría                 |
| suk      | return                 | long, enjoyment, PLEMENT, amoto, تابعة, ătoare    | Suk, SU, サク, нику, 苏丹, SMK                   | berry, ariah, IMARY, ariş, 经审理查明, Padding                  | suk, Suk, cyc, Kül, suitcase, исключ            |
| tu       | to                     | ennen, ebbe, cks, массо, vựng, MB                 | Tu, Ту, Tu, TU, トゥ, TU                       | 不二, vựng, 国家发展改革委, ennen, IPLE, ológico                    | 街头, tu, tuition, сту, Tu, Wyatt                 |
| darakuna | work                   | Boliv, Accomp, 発達, 石门, сообщили, kuat             | Bolivia, 秘鲁, boliv, Boliv, Peru, 雅安          | 秘鲁, Bolivia, Chile, Boliv, Cord, GLUT                      | yczną, ountains, bureaux, imiento, tenda, enang |
| lo       |                        | midst, vided, οποίο, 인한, 新興, 팬                    | LO, Ло, Lod, Lola, Lo, Lol                   | midst, 팬, تح, gend, 인한, Featured                           | lo, nello, слово, 洛, Lo, lø                     |
| soca     |                        | entst, المدني, 建设项目, lesi, illons, imento         | Cra, cea, Sara, coa, Cola, ocoa              | 而动, щихся, 建设项目, ircuit, clave, evoli                      | 小城, centa, eca, oad, ove, oca                   |
| hu       | the/it                 | СУ, inkle, altern, IGHLIGHT, 있어야, семян           | HU, HU, Hu, hu, fru, Hu                      | gede, 点击右上角, elloworld, ahah, 昊天, СУ                       | Chu, HU, phu, 沮, hu, Hu                         |
| telagaze | samples/sampler        | ellschaft, UILD, vous, volmente, 끔, 않은            | zze, AZE, eze, azeera, Zoe, ζ                | urope, ppelin, volmente, ellschaft, 끔, ぇ                   | aze, isée, gesch, गए, izzate, IZED              |
| hu       | the/it                 | 必答, central, self, 中矩, ulsion, Ell                | Hu, Hul, HU, HH, HU, Hou                     | interopRequireDefault, 必答, 自身, ئت, StandardItem, traveling | Hut, hu, patria, Hyd, Hu, Hu                    |
| valure   | values/value           | oft, る, pisode, cker, grab, 不胜数                   | Aure, maxValue, Value, Cher, GetValue, asure | oft, вать, of, cimal, asure, less                          | ures, urence, валю, VALUE, valore, uré          |
| na       | of/at                  | cruel, 婆婆, ht, nil, ional, 为空                     | ナ, الني, นา, 娜娜, 娜, Nai                      | ori, utilus, con, clipboard, สน, ď                         | ナ, Na, นา, نا, ナ, na                            |
| F        | F                      | тамо, 诚勿扰, uransi, 会随着, babys, Guardians          | F, FF, xF, F, Fs, Fé                         | Prosec, 要及时, Иванов, тамо, Astra, 要做到                      | Ｆ, 富民, TensorFlow, Fizz, Festa, ФЕ              |
| moku     | on                     | くちゃ, рая, ellement, فوظ, duro, 多岁                 | poku, MQ, Mou, Mori, وم, Roku                | فوظ, بيق, dại, supper, рая, edBy                           | oku, będziemy, poku, تمر, Goku, Memo            |
| hu       | the/it                 | lif, Chapter, normal, 中通, tax, NORMAL             | Hul, Hum, Hu, Hr, Huawei, HU                 | Percy, ományos, точного, temporal, ahah, зиден             | جو, ха, Hu, hu, 欧姆, Harmony                     |
| sadixi   | fixed                  | が増, Sue, ON, 百草, ordem, 它们在                       | Xi, xi, Xi, XI, XI, ði                       | ゅう, 好多, 了一個, افته, 两旁, umumkan                             | Xi, isti, i, ị, imi, zi                         |
| laxa     | grid                   | itektur, wszy, ON, 了一道, quate, civile             | xa, XA, Astra, xa, Xia, Zara                 | 了一道, 了一個, стики, チック, wid, quate                           | а, за, AZE, ra, ja, ende                        |
| ro       | so                     | ansom, هلاك, ondon, orts, entanto, 一緒             | RO, Ro, ORO, RIO, RIO, 罗那                    | oth, eah, ev, hat, Ρ, ving                                 | РО, RO, ro, resolutions, ロ, ро                  |
| hu       | the/it                 | aramente, четов, découvrir, другую, 咧, соединений | Hum, Hu, HU, هی, Hul, hu                     | 从那, четов, Percy, 咧, ARP, とっても                             | хи, Où, Harmony, جو, Hut, वह                    |
| kobala   | grader                 | ensation, рске, dito, 形状的, Galleria, sudd         | Cala, Bowl, kala, pala, Bella, Bil           | frican, arikan, ensation, dimension, 统战部, Juda             | ilə, ELLA, abilité, ala, Elegant, ABILITY       |
| laxa     | grid                   | 爆裂, стики, 狼狈, Nordrhein, Zambia, 锋利              | 這兩, ambas, sa, Lena, wich, 这两                | стики, Both, 两者, Both, 这两, iss                             | 纸张, ña, лада, лы, cks, ları                     |
| na       | of/at                  | 为标准, 阿姆斯特, competit, ioned, สน, ighbour           | Né, Να, Nai, Nash, НА, Nas                   | สน, 为标准, osiasi, Hag, 路上, Brussels                         | na, nam, na, Na, Na, ナ                          |
| ji       | that/its               | idity, szych, 何度, szej, ennifer, новение          | Ji, JI, ji, ジ, jij, jie                      | Определение, igsaw, ฬ, RARY, ennifer, ких                  | Ji, физи, ji, jl, JI, jt                        |
| puko     | count/answer           | aliment, Hardy, 행을, 년대, Corporate, lékař          | Piero, Pinto, Preto, Pek, Pueblo, Paulo      | Floyd, alap, фици, ologne, водитель, ترول                  | Kündigung, ucked, ipto, pickle, pton, ardon     |
| e        | is                     | ßer, leanor, ited, psilon, cause, 名的              | Ea, エ, Ei, ae, Ев, AE                        | ureka, leanor, psilon, orge, legant, стествен              | E, Е, e, е, エ, Е                                |
| cin      | five                   | 呐, ucle, rail, Detta, adle, Fang                  | cin, Cin, cin, CIN, ЦИ, 彩电                   | 呐, ucle, チ, ější, 活力的, adle                                | cin, Cin, CIN, sin, 찬, Tin                      |

run.md: /workspace/2026/gaberil/outputs/20261210T095336_02_lens_readout_Qwen3.5-9B/run.md
reads: /workspace/2026/gaberil/outputs/20261210T095336_02_lens_readout_Qwen3.5-9B/reads.jsonl
total 56s
