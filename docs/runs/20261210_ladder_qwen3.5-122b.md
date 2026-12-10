# Lens readout of the Gaberil sentence: Qwen/Qwen3.5-122B-A10B

why: largest reader with a published lens (J++): does Qwen3.5-122B read more invented words than 27B without a glossary (27B: kobala as Counts, laxa as Change, 2 topic hits of 18); resolve: more topic hits in gaberil_ctx than 27B with none in permuted_ctx and gaberil_bare = size keeps helping; the same or fewer = the limit is not reader size

- model Qwen/Qwen3.5-122B-A10B, 48 blocks, width 3072, raw text (no chat template); lenses ['logit', 'J++']
- a read is the top tokens by z-score: each token's score minus its mean over all positions of this run, divided by its spread. Only tokens that are whole letters or digits are shown.
- bands pool the z-scores over layers by depth: {'early': (0.1, 0.35), 'mid': (0.35, 0.65), 'late': (0.65, 0.9)}
- sites: `at` = the last token of a word; `before` = the token before the word's first token

- gaberil_bare: 51 tokens; sentence: ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- gaberil_ctx: 351 tokens; sentence: \n\n|D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- gaberil_told: 404 tokens; sentence: \n\n|D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- glossary_full: 527 tokens; sentence: \n\n|D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- glossary_shuffled: 527 tokens; sentence: \n\n|D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- glossary_half_a: 489 tokens; sentence: \n\n|D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- glossary_half_b: 495 tokens; sentence: \n\n|D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- permuted_ctx: 352 tokens; sentence: \n\n|s|uk| hu| dar|ak|una| soc|a| vu| tel|ag|aze| val|ure| m|oku| tu| sad|ix|i| lo| lax|a|:| hu| ji| hu| cin| na| F| Dob|ari| hu| p|uko| vah|,| ro| hu| tel|ag|aze| vah| na| kob|ala| dar|ak|una| e| t|eli
- english_ctx: 332 tokens; sentence: \n\n|Consider| the| count| that| the| gr|ader| will| return|:| the| program| samples| the| values| of| F| on| the| fixed| grid|,| so| on| the| gr|ader| grid| the| count| is| five

1045 positions kept (631 of them English text for the lens checks); display vocabulary 217519 tokens; 215s

## Check: do the lenses work on English text here?

SHOULD: at mid depth the J, J++ and R lenses agree with the model's own next token more often than the logit lens, and all rise toward 100% at the last blocks. ELSE the maps are read at the wrong block.
SHOULD: the S lens names the current input token at the first blocks (top-1 well above 50%), falling with depth. ELSE the S read uses the wrong map, block or embedding matrix.

Forward lenses: share of English positions where the lens's top token is the model's own next-token choice.

|   block |   logit |   J++ |
|--------:|--------:|------:|
|       0 |      1% |    0% |
|       1 |      1% |    0% |
|       2 |      1% |    1% |
|       3 |      1% |    0% |
|       9 |      1% |    0% |
|      15 |      1% |    0% |
|      21 |      2% |    0% |
|      27 |      2% |    0% |
|      33 |      3% |    0% |
|      39 |      3% |    1% |
|      45 |     27% |   14% |
|      46 |     45% |    5% |

Forward lenses: KL(model's next-token distribution ‖ lens), nats, lower is closer.

|   block |   logit |   J++ |
|--------:|--------:|------:|
|       0 |    9.44 | 13.67 |
|       1 |    9.40 | 19.69 |
|       2 |    9.57 | 10.31 |
|       3 |    8.80 | 10.43 |
|       9 |    8.65 | 12.27 |
|      15 |    8.77 | 12.22 |
|      21 |    8.48 | 13.43 |
|      27 |    8.63 | 14.12 |
|      33 |    8.36 | 10.95 |
|      39 |    8.09 |  9.40 |
|      45 |    4.59 |  7.78 |
|      46 |    2.35 | 14.39 |

S lens: share of English positions where the current input token is its top-1 / in its top-10 (whole vocabulary, raw scores).



## Reads at each word


### gaberil_ctx, logit lens

| word     | meaning         | at, early                                         | at, mid                                                  | at, late                                            | before, mid                                              | before, late                                        |
|:---------|:----------------|:--------------------------------------------------|:---------------------------------------------------------|:----------------------------------------------------|:---------------------------------------------------------|:----------------------------------------------------|
| Dobari   | good/again/now  | 영업, الوسائل, catalog, 正则, เซโล, agner             | хвати, Sadly, imbledon, 原発, zmar, 序列化                    | äume, sod, 专业技术人员, 安神, לצ, erweise                  | 总结, 期权, 策略, خلا, представляет, 这个过程                      | 环境变量, começou, motiv, uneasy, 假设, comenzó           |
| hu       | the/it          | Сов, setup, 官宣, ack, als, 快地                      | Rand, Techn, 技术的, Сов, 政策的, Techn                        | woke, 索菲, Perform, widgets, ifacts, navigate        | хвати, Sadly, imbledon, 原発, zmar, 序列化                    | äume, sod, 专业技术人员, 安神, לצ, erweise                  |
| puko     | count/answer    | autobiography, 天津, 防线, matr, μον, decoder         | 래, 面授, metu, 解放军, allgemeine, συνέ                       | souff, što, 迎来, للج, ursive, charged                | Rand, Techn, 技术的, Сов, 政策的, Techn                        | woke, 索菲, Perform, widgets, ifacts, navigate        |
| vah      | that/which      | pn, 印度, Indian, numériques, pd, ils               | pn, 서, Indian, EH, hh, importance                        | Cle, gear, 서, ancements, course, 신                  | 래, 面授, metu, 解放军, allgemeine, συνέ                       | souff, što, 迎来, للج, ursive, charged                |
| vu       |                 | uu, spel, ante, mm, anno, gi                      | anguard, m, станов, ыв, Epic, شنا                        | oodoo, ashington, asional, acionales, станов, โรป   | pn, 서, Indian, EH, hh, importance                        | Cle, gear, 서, ancements, course, 신                  |
| kobala   | grader          | LEGRO, hti, 保全, прод, สงวน, Tidak                 | phabet, attice, 最新更新, ollipop, erts, uggage              | iding, phabet, год, acqua, ídos, attice             | anguard, m, станов, ыв, Epic, شنا                        | oodoo, ashington, asional, acionales, станов, โรป   |
| teli     | will            | arge, 除了要, mamm, ocator, 端的, 浴室                   | endo, 他, abeled, מוד, 具有重要, bamboo                       | gium, indsay, 网络诈骗, гиоз, 러리, מוד                   | phabet, attice, 最新更新, ollipop, erts, uggage              | iding, phabet, год, acqua, ídos, attice             |
| suk      | return          | 并对, 尽了, level, 綜合, Gö, 全力                         | icient, 尽了, нож, kets, ture, ulent                       | ulent, ture, שה, ircular, tedir, вест               | endo, 他, abeled, מוד, 具有重要, bamboo                       | gium, indsay, 网络诈骗, гиоз, 러리, מוד                   |
| tu       | to              | peux, pees, PE, pee, шению, medio                 | know, peux, вы, entious, exe, otherwise                  | elfth, onel, ViewGroup, iffany, οποί, ếng           | icient, 尽了, нож, kets, ture, ulent                       | ulent, ture, שה, ircular, tedir, вест               |
| darakuna | work            | Blessed, phase, icious, Phase, Ya, 昨晚             | 百日, umd, mehr, suspect, görə, واة                        | mehr, א, řád, பய, esthesia, GmbH                    | know, peux, вы, entious, exe, otherwise                  | elfth, onel, ViewGroup, iffany, οποί, ếng           |
| lo       |                 | repeat, u, repeats, stringify, z, n               | v, repeat, US, m, 深刻, 拍                                  | aning, aned, gings, omotif, aney, 珠                 | 百日, umd, mehr, suspect, görə, واة                        | mehr, א, řád, பய, esthesia, GmbH                    |
| soca     |                 | 实行, 區的, APS, APS, 区政府, вылеч                      | letic, țiile, potong, meydana, 准备的, mettre               | EUR, ይ, ffect, uset, Rican, パンツ                     | v, repeat, US, m, 深刻, 拍                                  | aning, aned, gings, omotif, aney, 珠                 |
| hu       | the/it          | дал, Сов, ází, غالب, 遂, вряд                      | 第一个, beings, Сов, stuff, 兴隆, preced                      | beings, Pertama, 产品研发, แรก, první, žas              | unjungi, preserve, 裂隙, правонару, 突然发现, Legends          | namely, 以下几点, 夜, 以下步骤, rever, nipples               |
| telagaze | samples/sampler | her, informieren, Baton, ircon, affer, menon      | ircon, mày, два, 끔, ppelin, ek                           | ază, 이션, образ, iros, 끔, ircon                      | 第一个, beings, Сов, stuff, 兴隆, preced                      | beings, Pertama, 产品研发, แรก, první, žas              |
| hu       | the/it          | вряд, corre, غالب, snabb, Toni, Vale              | 能动, 喬, itaal, หนอง, 我们认为, λάχισ                          | create, 르몬, créer, menciptakan, ilty, стройства     | ircon, mày, два, 끔, ppelin, ek                           | ază, 이션, образ, iros, 끔, ircon                      |
| valure   | values/value    | psilon, lla, deportivo, 下巴, 小数, говорит           | psilon, jší, jším, lla, acondicionado, jších             | ت, erd, acondicionado, bellion, ancien, erde        | 能动, 喬, itaal, หนอง, 我们认为, λάχισ                          | create, 르몬, créer, menciptakan, ilty, стройства     |
| na       | of/at           | қты, utilus, umann, ught, hood, Hood              | utilus, қты, ighbours, 核心期刊, Guinea, ighbour             | utilus, ughty, podstawie, țional, olithic, ighbours | psilon, jší, jším, lla, acondicionado, jších             | ت, erd, acondicionado, bellion, ancien, erde        |
| F        | F               | lux, deform, 美感, 霓, tiga, Describe                | loop, tiga, activation, curve, discrimin, Pokemon        | ている, Γ, loop, τ, 下端, 弱点                             | utilus, қты, ighbours, 核心期刊, Guinea, ighbour             | utilus, ughty, podstawie, țional, olithic, ighbours |
| moku     | on              | Meine, inventor, invent, sab, Việt, Python        | hammad, đáo, ước, gestaltet, концу, bamboo               | концу, ଦ, 以上学历, asurable, hammad, đáo               | loop, tiga, activation, curve, discrimin, Pokemon        | ている, Γ, loop, τ, 下端, 弱点                             |
| hu       | the/it          | вряд, нако, ulkan, Slide, 从业者, corre              | 能动, 发现和, шке, Pablo, หนอง, 大脑                            | Dallas, bersangkutan, Get, ilder, bigint, ждению    | hammad, đáo, ước, gestaltet, концу, bamboo               | концу, ଦ, 以上学历, asurable, hammad, đáo               |
| sadixi   | fixed           | pochi, elems, 白带, owanym, 合う, yii                 | 冷水, ماج, ğinde, ğini, Αρχ, oportun                       | yoruz, linkedin, RES, 学生学习, 즘, gyven                | 能动, 发现和, шке, Pablo, หนอง, 大脑                            | Dallas, bersangkutan, Get, ilder, bigint, ждению    |
| laxa     | grid            | пов, hiệp, entity, 励, entidades, ben              | ître, string, пов, Fiorentina, IRE, STRING               | atian, وقات, δύ, strar, μην, ція                    | 冷水, ماج, ğinde, ğini, Αρχ, oportun                       | yoruz, linkedin, RES, 学生学习, 즘, gyven                |
| ro       | so              | sue, ro, Ro, 这是个, yaume, Alec                     | 인해, sue, 인한, 家伙, mm, pâ                                  | Paul, CP, DS, которого, ràng, 山路                    | ίνη, provenant, APER, лизма, 发布日期, itm                   | which, which, ogat, aper, 量能, واق                   |
| hu       | the/it          | غالب, viola, imos, ulkan, Xiaomi, доли            | Pablo, נ, Pont, RET, 小子, zich                            | gl, Ph, img, 实践能力, 能在, Mass                         | 인해, sue, 인한, 家伙, mm, pâ                                  | Paul, CP, DS, которого, ràng, 山路                    |
| kobala   | grader          | 青光, hti, Prevention, ческа, prevention, peach     | Kab, IZED, 糖尿病的, layui, 限制消费令, UNCT                      | intre, 与支持, ismi, Visual, 慧聪网, 初字第                  | Pablo, נ, Pont, RET, 小子, zich                            | gl, Ph, img, 实践能力, 能在, Mass                         |
| laxa     | grid            | newX, nauc, entity, etzte, ország, 前面的            | Neighborhood, dishwasher, BACK, overflow, potência, 创新中心 | 剧组, fris, controlled, 更為, stack, 明らか                | Kab, IZED, 糖尿病的, layui, 限制消费令, UNCT                      | intre, 与支持, ismi, Visual, 慧聪网, 初字第                  |
| na       | of/at           | қты, Guinea, umann, イス, 公司介绍, 了过来                 | қты, utilus, umann, Vimeo, イス, ціона                     | utilus, ряду, influenced, 购置税, الثانوية, podstawie  | Neighborhood, dishwasher, BACK, overflow, potência, 创新中心 | 剧组, fris, controlled, 更為, stack, 明らか                |
| ji       | that/its        | urul, الور, calls, opat, converse, UR             | кономи, akuan, pter, èvre, JI, 卡通                        | čí, śni, igsaw, 않, upiter, šta                      | қты, utilus, umann, Vimeo, イス, ціона                     | utilus, ряду, influenced, 购置税, الثانوية, podstawie  |
| puko     | count/answer    | chair, jednáv, phrase, mailbox, erspective, fence | ordered, 盖子, chair, лав, hole, rocessing                 | śród, oves, wParam, arry, osed, μας                 | кономи, akuan, pter, èvre, JI, 卡通                        | čí, śni, igsaw, 않, upiter, šta                      |
| e        | is              | стествен, cosystem, ste, AU, 生长, 頃                | стествен, aves, dàng, ureka, jection, cosystem           | стествен, dàng, ureka, cosystem, legant, ぇ          | ordered, 盖子, chair, лав, hole, rocessing                 | śród, oves, wParam, arry, osed, μας                 |
| cin      | five            | 银联, relativi, Galeria, relative, relativo, ossen  | ossen, uously, 银联, UserInfo, relative, 红河                | дивиду, ning, cin, ergy, Reds, wirken               | стествен, aves, dàng, ureka, jection, cosystem           | стествен, dàng, ureka, cosystem, legant, ぇ          |

### gaberil_ctx, J++ lens

| word     | meaning         | at, early                          | at, mid                               | at, late                               | before, mid                                          | before, late                               |
|:---------|:----------------|:-----------------------------------|:--------------------------------------|:---------------------------------------|:-----------------------------------------------------|:-------------------------------------------|
| Dobari   | good/again/now  | Bari, Tari, بار, Бар, ARI, Pari    | Bari, Baru, Dari, Barat, Dari, Barber | Bari, Dari, Beri, Baru, Dari, Dah      | هذا, Omega, Amerikan, Vamos, 简约, 问题来了                | 变性, 说完, 保暖, 变暖, 变得越来越, 涉外                  |
| hu       | the/it          | Hu, ihu, HU, Hu, uhu, Huỳnh        | ihu, Hu, ahu, uhu, hu, HU             | Hu, HU, Hu, ihu, ehu, hu               | Bari, Baru, Dari, Barat, Dari, Barber                | Bari, Dari, Beri, Baru, Dari, Dah          |
| puko     | count/answer    | uko, ukai, puk, KPU, anko, лко     | puk, uko, пок, poko, eko, пок         | puk, Pok, poko, Toko, Pok, nuk         | ihu, Hu, ahu, uhu, hu, HU                            | Hu, HU, Hu, ihu, ehu, hu                   |
| vah      | that/which      | vah, vah, ovah, imah, áh, inah     | vah, vah, ovah, вах, vang, erah       | vah, vah, vang, ovah, Vai, Veh         | puk, uko, пок, poko, eko, пок                        | puk, Pok, poko, Toko, Pok, nuk             |
| vu       |                 | Vu, Vu, ivu, ovu, ву, vu           | Vu, Vu, ву, ivu, avu, vu              | Vu, Vu, Vou, ву, Vuex, vu              | vah, vah, ovah, вах, vang, erah                      | vah, vah, vang, ovah, Vai, Veh             |
| kobala   | grader          | сала, бала, Бала, сало, Sala, пала | сала, Бала, бала, Bola, Sala, BALL    | Бала, Bola, Alba, bola, Cala, Banda    | Vu, Vu, ву, ivu, avu, vu                             | Vu, Vu, Vou, ву, Vuex, vu                  |
| teli     | will            | geli, علي, meli, TEL, שלי, 髓       | TEL, oli, tél, eli, Eli, 텔            | TEL, Tel, Tali, Tele, Tél, 텔           | сала, Бала, бала, Bola, Sala, BALL                   | Бала, Bola, Alba, bola, Cala, Banda        |
| suk      | return          | Suk, suk, ūk, asuk, úk, ukk        | suk, Suk, asuk, ūk, ukk, duk          | Suk, suk, ūk, ukk, Zuk, asuk           | TEL, oli, tél, eli, Eli, 텔                           | TEL, Tel, Tali, Tele, Tél, 텔               |
| tu       | to              | Ту, Ту, Tu, Tu, TU, ТУ             | Ту, Ту, Tu, Tu, TU, Του               | Tu, Ту, Tou, Tu, TU, Tú                | suk, Suk, asuk, ūk, ukk, duk                         | Suk, suk, ūk, ukk, Zuk, asuk               |
| darakuna | work            | kuna, UNA, UNA, Cunha, kunna, ENA  | kuna, UNA, conna, Cunha, kunne, annak | kuna, Cunha, kun, Ukraina, Cucina, Uma | Ту, Ту, Tu, Tu, TU, Του                              | Tu, Ту, Tou, Tu, TU, Tú                    |
| lo       |                 | Ло, 洛, ло, لو, LO, Lo              | ло, Ло, 洛, LO, Lo, لو                 | Ло, 洛, LO, Lo, Lo, LO                  | kuna, UNA, conna, Cunha, kunne, annak                | kuna, Cunha, kun, Ukraina, Cucina, Uma     |
| soca     |                 | OCA, rica, ECA, oca, CCA, ICA      | OCA, oca, icca, pca, sca, eca         | Rica, cacao, pca, Casa, coca, Cocoa    | ло, Ло, 洛, LO, Lo, لو                                | Ло, 洛, LO, Lo, Lo, LO                      |
| hu       | the/it          | Hu, ihu, Hu, HU, Huỳnh, HU         | Hu, HU, Hu, hu, HU, Huỳnh             | Hu, Hu, hu, HU, HU, Huang              | Donc, Depuis, doga, 北京师范大学, Regolamento, поверхности | Prinz, pyst, Beno, ВКонтакте, Patton, Pour |
| telagaze | samples/sampler | aze, AZE, azzo, azes, Maze, maze   | AZE, aze, 澤, oze, ZE, Zuge            | 澤, Gaz, gaz, Gazz, AZE, zest           | Hu, HU, Hu, hu, HU, Huỳnh                            | Hu, Hu, hu, HU, HU, Huang                  |
| hu       | the/it          | Hu, HU, ihu, Huawei, Hu, HU        | HU, HU, Hu, Hu, Huawei, hu            | HU, Hu, Hussein, hu, Hulu, Huawei      | AZE, aze, 澤, oze, ZE, Zuge                           | 澤, Gaz, gaz, Gazz, AZE, zest               |
| valure   | values/value    | URE, Aure, уре, TURE, ture, aure   | URE, Aure, aure, TURE, Ware, ture     | URE, UR, Eure, Aure, lle, ORE          | HU, HU, Hu, Hu, Huawei, hu                           | HU, Hu, Hussein, hu, Hulu, Huawei          |
| na       | of/at           | นา, ナイ, Na, 奈, نا, 娜               | Να, ナ, นา, نا, Na, 奈                  | Να, Na, 娜, Naomi, Nai, На              | URE, Aure, aure, TURE, Ware, ture                    | URE, UR, Eure, Aure, lle, ORE              |
| F        | F               | VF, MF, 尔夫, HF, BF, GF             | GF, VF, MF, WF, HF, BF                | äf, Fi, ฟ, ậ, XF, Fs                   | Να, ナ, นา, نا, Na, 奈                                 | Να, Na, 娜, Naomi, Nai, На                  |
| moku     | on              | oku, мок, mok, мок, mok, وك        | oku, мок, mok, mok, Mok, мок          | mok, Mok, mok, oku, Mori, Goku         | GF, VF, MF, WF, HF, BF                               | äf, Fi, ฟ, ậ, XF, Fs                       |
| hu       | the/it          | Hu, ihu, Huawei, HU, HU, Hu        | HU, HU, hu, Hu, Huawei, Hu            | HU, Hu, Huawei, hu, Hus, Huy           | oku, мок, mok, mok, Mok, мок                         | mok, Mok, mok, oku, Mori, Goku             |
| sadixi   | fixed           | キシ, XI, Xi, Xi, xi, XI             | キシ, XI, Xi, кси, xi, Xi               | Xi, キシ, XI, xi, xsi, XIII              | HU, HU, hu, Hu, Huawei, Hu                           | HU, Hu, Huawei, hu, Hus, Huy               |
| laxa     | grid            | XA, ixa, 廈, 厦, Alexa, xa           | XA, ixa, xa, xa, 廈, 厦                 | Alexa, lx, ixa, xa, LX, XA             | キシ, XI, Xi, кси, xi, Xi                              | Xi, キシ, XI, xi, xsi, XIII                  |
| ro       | so              | 罗, RO, 羅, Ro, โร, Ро               | 罗, RO, Ro, 羅, โร, Ро                  | 罗, Ro, 羅, RO, РО, RO                   | info, 絲, prip, sı, path, vías                        | és, lí, agus, puis, oraz, и                |
| hu       | the/it          | Hu, Hu, HU, Huawei, HU, hu         | Hu, Hu, HU, hu, HU, Huawei            | Hu, HU, Huy, Hus, Phar, Hul            | 罗, RO, Ro, 羅, โร, Ро                                 | 罗, Ro, 羅, RO, РО, RO                       |
| kobala   | grader          | сала, Бала, бала, Sala, Mala, kala | сала, Бала, Bola, пала, Sala, Bolsa   | bola, CB, Bolivia, Bola, carb, Carb    | Hu, Hu, HU, hu, HU, Huawei                           | Hu, HU, Huy, Hus, Phar, Hul                |
| laxa     | grid            | XA, ixa, 厦, 廈, Alexa, xa           | xa, XA, ixa, px, wx, 厦                | rgba, xs, xa, lambda, lbs, lhs         | сала, Бала, Bola, пала, Sala, Bolsa                  | bola, CB, Bolivia, Bola, carb, Carb        |
| na       | of/at           | นา, Na, ナイ, 奈, натрия, NA          | Να, ナ, Na, นา, نا, ナ                  | Na, 娜, NA, Naomi, Nai, Να              | xa, XA, ixa, px, wx, 厦                               | rgba, xs, xa, lambda, lbs, lhs             |
| ji       | that/its        | Ji, JI, iji, ji, aji, ANJI         | JI, Ji, ji, jij, ジー, aji              | JI, Ji, ji, Jiang, iji, Jl             | Να, ナ, Na, นา, نا, ナ                                 | Na, 娜, NA, Naomi, Nai, Να                  |
| puko     | count/answer    | uko, anko, Coro, بوك, puk, Hok     | puk, uko, Joko, пок, уко, Coro        | puk, Pino, Pok, Roku, Poke, Poco       | JI, Ji, ji, jij, ジー, aji                             | JI, Ji, ji, Jiang, iji, Jl                 |
| e        | is              | Ae, xEE, OE, ae, ee, xE            | エ, Э, 埃, エ, Ｅ, EEEE                   | Э, 埃, 陈, Ei, Ere, エ                    | puk, uko, Joko, пок, уко, Coro                       | puk, Pino, Pok, Roku, Poke, Poco           |
| cin      | five            | cin, CIN, Cin, cin, cin, CN        | cin, cin, cin, Cin, CIN, acin         | cin, Cin, CIN, cin, cin, cina          | エ, Э, 埃, エ, Ｅ, EEEE                                  | Э, 埃, 陈, Ei, Ere, エ                        |

### glossary_full, logit lens

| word     | meaning   | at, early                                            | at, mid                                                   | at, late                                           | before, mid                                               | before, late                                       |
|:---------|:----------|:-----------------------------------------------------|:----------------------------------------------------------|:---------------------------------------------------|:----------------------------------------------------------|:---------------------------------------------------|
| Dobari   | now       | 正则, RegExp, чително, medicinal, ลงใน, жьте           | 즈니스, chrono, weather, 流动资产, Lynn, clocks                  | ерь, 상황에서, bây, oke, keit, 迈步                      | 这是一个, 熊熊, образова, 公式, 假设, 策略                            | 环境变量, 熊熊, 中文版, vow, 畅想, 英文                         |
| hu       | the       | Sper, invoking, 险, 职守, Sync, Abs                     | Sper, 권, Bildung, 职守, ști, 演讲                             | lighed, 钱塘, 太子, кашель, elked, vä                  | 즈니스, chrono, weather, 流动资产, Lynn, clocks                  | ерь, 상황에서, bây, oke, keit, 迈步                      |
| puko     | count     | jednáv, 天津, клави, forbidden, 犯罪分子, MIME             | κέ, ptide, operative, ritto, пера, ossible                | شمار, cuentan, reamble, 計, rotein, 一课              | Sper, 권, Bildung, 职守, ști, 演讲                             | lighed, 钱塘, 太子, кашель, elked, vä                  |
| vah      | that      | Dieter, Identity, uté, istorical, edral, Priority    | irs, hh, pn, pd, 서, rn                                    | 서에, 서, īg, 서의, usefulness, 큰                       | κέ, ptide, operative, ritto, пера, ossible                | شمار, cuentan, reamble, 計, rotein, 一课              |
| vu       | which     | hled, TextView, 라우, antage, ante, ıklarını           | станов, osity, кас, нивер, DidAppear, 차례                  | īg, им, 即墨, nder, veno, 的生长                        | irs, hh, pn, pd, 서, rn                                    | 서에, 서, īg, 서의, usefulness, 큰                       |
| kobala   | grader    | 结束时, dirig, uminum, GORITHM, hti, deline             | hti, idders, ίν, loaf, endars, expended                   | IC, Ch, 自成立以来, 肯定不会, 眼中的, 最喜欢                      | станов, osity, кас, нивер, DidAppear, 차례                  | īg, им, 即墨, nder, veno, 的生长                        |
| teli     | will      | abeled, arge, argon, ocator, enser, urpose           | roofing, abeled, apse, voke, ennes, 他                     | понадобятся, mercury, খন, уществ, 不要, 墨水           | hti, idders, ίν, loaf, endars, expended                   | IC, Ch, 自成立以来, 肯定不会, 眼中的, 最喜欢                      |
| suk      | return    | cipt, elm, 尽了, 再接再厉, icient, ость                    | ость, 之年, ulent, าน, кологи, rania                        | домой, merce, 回到, vam, вест, rement                | roofing, abeled, apse, voke, ennes, 他                     | понадобятся, mercury, খন, уществ, 不要, 墨水           |
| tu       | to        | peux, pees, vựng, impe, Medio, medio                 | ends, Би, elfth, pees, 柄, żyw                             | pper, блица, ppers, ffee, plevel, mainland         | ость, 之年, ulent, าน, кологи, rania                        | домой, merce, 回到, vam, вест, rement                |
| darakuna | work      | pres, 영광, tháng, 车里, vec, 脑子里                        | mehr, 纹理, 好一点, ustellen, واة, Good                        | EM, lixo, 学而, Minute, purposes, 小丑                 | ends, Би, elfth, pees, 柄, żyw                             | pper, блица, ppers, ffee, plevel, mainland         |
| lo       | as        | stringify, LO, circumference, privacy, vw, pars      | cabin, 因人, Lo, idi, 各种, 这片                                | guise, запчасти, như, manner, durée, качестве      | mehr, 纹理, 好一点, ustellen, واة, Good                        | EM, lixo, 学而, Minute, purposes, 小丑                 |
| soca     | follows   | 实行, APS, APS, 區的, вылеч, IFT                         | kendini, ğı, ENDED, țiile, illant, główn                  | 所示, 所述, 的那样, dijelaskan, outlined, 既定              | cabin, 因人, Lo, idi, 各种, 这片                                | guise, запчасти, như, manner, durée, качестве      |
| hu       | the       | 현, Сов, awei, beings, شت, ísticos                    | beings, žas, лит, override, erdade, 太郎                    | largest, Prote, pp, Pa, まま, лков                   | beads, 详见附件, richiesto, 任何保证, президента, birds           | 以下步骤, 公告如下, 手順, التالي, 爱我, namely                 |
| telagaze | samples   | Baton, ircon, informieren, 기본적으로, menon, etze        | 를, 본, 报道, eknek, informieren, 你是我                         | 않을, 录取通知书, 报告显示, MENTS, 们在, Wen                    | beings, žas, лит, override, erdade, 太郎                    | largest, Prote, pp, Pa, まま, лков                   |
| hu       | the       | вряд, corre, หนอง, غالب, ulkan, enticated            | 能动, ont, фит, penny, 职守, entity                           | οποί, Archive, 钱塘, Wandel, Cardiff, elked          | 를, 본, 报道, eknek, informieren, 你是我                         | 않을, 录取通知书, 报告显示, MENTS, 们在, Wen                    |
| valure   | values    | psilon, 小数, ammonia, chocolat, mérite, colleagues    | psilon, houses, nces, 小数, lla, אות                        | values, غذایی, ances, values, 们在, ები              | 能动, ont, фит, penny, 职守, entity                           | οποί, Archive, 钱塘, Wandel, Cardiff, elked          |
| na       | of        | қты, utilus, مح, umann, ighbours, ft                 | utilus, entanto, қты, 会同, ighbours, 课文                    | utilus, 课文, Georgia, Geo, 有, Of                    | psilon, houses, nces, 小数, lla, אות                        | values, غذایی, ances, values, 们在, ები              |
| F        | F         | lux, 霓, splice, katan, exacerb, spar                 | dysfunction, трёх, محور, Loop, curve, 邓                   | 氏, ahrenheit, Fridays, cohesive, stagram, toString | utilus, entanto, қты, 会同, ighbours, 课文                    | utilus, 课文, Georgia, Geo, 有, Of                    |
| moku     | on        | Meine, invent, ulator, enfrenta, inventor, 亚洲        | hammad, 行驶, ơn, Meine, сл, 湿了                             | 过敏, 亏了, 过载, 乌龟, Anwendung, 平面                      | dysfunction, трёх, محور, Loop, curve, 邓                   | 氏, ahrenheit, Fridays, cohesive, stagram, toString |
| hu       | the       | вряд, Moor, ulkan, หนอง, Try, enticated              | acela, 能动, beredar, шки, шка, oike                        | widest, Krist, 钱塘, Ponad, cretsiz, underside       | hammad, 行驶, ơn, Meine, сл, 湿了                             | 过敏, 亏了, 过载, 乌龟, Anwendung, 平面                      |
| sadixi   | fixed     | consts, consts, ulfill, shm, ște, inction            | laid, 粉末, 公示催告, 柠檬, 昆虫, σμ                                | dates, setw, lob, 收藏本站, alti, merits               | acela, 能动, beredar, шки, шка, oike                        | widest, Krist, 钱塘, Ponad, cretsiz, underside       |
| laxa     | grid      | пов, ben, 炳, еме, richesse, entidades                | continuum, powierzchn, patrimonio, permukaan, rağmen, 羽毛  | stimulus, grid, stimuli, nasium, 格栅, atin          | laid, 粉末, 公示催告, 柠檬, 昆虫, σμ                                | dates, setw, lob, 收藏本站, alti, merits               |
| ro       | so        | yaume, ro, teasing, sue, pares, kesan                | yaume, 인해, teasing, Sleep, ponses, Ro                     | して, 인해, justice, 인한, Justice, James                | proceeding, ίνη, seo, 的物品, ˇˇ, dependencies               | which, 二是, which, ogat, 量能, 而知                     |
| hu       | the       | ulkan, 卷烟, Storage, imos, ول, crete                  | щения, şekl, 正气, 小孩, 见于, 词                                | Pink, Andrew, 整体的, extends, uelva, resulting       | yaume, 인해, teasing, Sleep, ponses, Ro                     | して, 인해, justice, 인한, Justice, James                |
| kobala   | grader    | 青光, ologne, Prevention, Cleveland, prevention, peach | POINTER, setSupportActionBar, Clark, σίας, 여전히, استاندارد | 之手, istingu, 之眼, itse, 纸业, koko                    | щения, şekl, 正气, 小孩, 见于, 词                                | Pink, Andrew, 整体的, extends, uelva, resulting       |
| laxa     | grid      | وير, ben, 眼了, 卵石, etzte, 很慢                          | جديدة, ponte, rağmen, noastră, constructors, وير          | etically, ucher, cushions, covers, getOrElse, 本身   | POINTER, setSupportActionBar, Clark, σίας, 여전히, استاندارد | 之手, istingu, 之眼, itse, 纸业, koko                    |
| na       | of        | қты, umann, Guinea, ighbours, utilus, Yorker         | қты, utilus, 课文, umann, умо, ighbours                     | utilus, riêng, felt, cheering, agram, 敬意           | جديدة, ponte, rağmen, noastră, constructors, وير          | etically, ucher, cushions, covers, getOrElse, 本身   |
| ji       | its       | calls, الور, avors, converse, urul, avascript        | igsaw, 球衣, converse, štění, avascript, cotton             | own, propre, próprias, 自己的, zelf, próprio          | қты, utilus, 课文, umann, умо, ighbours                     | utilus, riêng, felt, cheering, agram, 敬意           |
| puko     | count     | chair, thìa, 大战, mailbox, jednáv, forbidden          | ossible, ordered, sweater, summar, stør, opher            | 计数, tally, ICollection, IMDb, getCount, 建校         | igsaw, 球衣, converse, štění, avascript, cotton             | own, propre, próprias, 自己的, zelf, próprio          |
| e        | is        | стествен, cosystem, ppure, волю, jection, vironments | стествен, dàng, rika, aves, ureka, ppure                  | 锤, 锤子, pid, 冷蔵庫, 流感, stato                         | ossible, ordered, sweater, summar, stør, opher            | 计数, tally, ICollection, IMDb, getCount, 建校         |
| cin      | five      | Galeria, 银联, elope, кнуть, relativi, Europe          | elope, рассказать, ergia, ognito, 等于, igual               | надцать, PerPage, Ь, umber, 之数, 大关                 | стествен, dàng, rika, aves, ureka, ppure                  | 锤, 锤子, pid, 冷蔵庫, 流感, stato                         |

### glossary_full, J++ lens

| word     | meaning   | at, early                         | at, mid                                   | at, late                                            | before, mid                                 | before, late                                        |
|:---------|:----------|:----------------------------------|:------------------------------------------|:----------------------------------------------------|:--------------------------------------------|:----------------------------------------------------|
| Dobari   | now       | Bari, Бар, بار, Tari, Hari, ARI   | Bari, Baru, Tari, Dari, Barat, Diario     | Agora, Nuevo, Nuovo, currentTime, Adesso, agora     | هذا, 想一想, 简约, Vamos, Summer, Amerikan       | 变性, 涉外, 变暖, 展望, 桑拿, 说完                              |
| hu       | the       | Hu, HU, ihu, HU, Hu, Huỳnh        | Hu, hu, Hu, ihu, HU, HU                   | Hu, HU, HU, Hv, Hu, Хо                              | Bari, Baru, Tari, Dari, Barat, Diario       | Agora, Nuevo, Nuovo, currentTime, Adesso, agora     |
| puko     | count     | uko, puk, anko, ukai, 骷, KPU      | puk, uko, anko, Joko, kog, nuk            | kog, anko, fok, Poke, puk, 骷                        | Hu, hu, Hu, ihu, HU, HU                     | Hu, HU, HU, Hv, Hu, Хо                              |
| vah      | that      | vah, vah, ovah, vih, imah, wah    | vah, vah, ovah, wah, vih, Wah             | vah, vah, ovah, vang, Vand, Vai                     | puk, uko, anko, Joko, kog, nuk              | kog, anko, fok, Poke, puk, 骷                        |
| vu       | which     | Vu, Vu, ву, ivu, vu, وو           | Vu, Vu, vu, ву, Vou, Vuex                 | Vu, Vuex, Vou, vu, Vu, ヴ                            | vah, vah, ovah, wah, vih, Wah               | vah, vah, ovah, vang, Vand, Vai                     |
| kobala   | grader    | сала, Бала, бала, Sala, يدا, Mala | Бала, сала, бала, Sala, Cala, kala        | kala, ela, Grinder, recomp, か, divisor              | Vu, Vu, vu, ву, Vou, Vuex                   | Vu, Vuex, Vou, vu, Vu, ヴ                            |
| teli     | will      | geli, meli, علي, eli, שלי, تل     | TEL, eli, tél, тел, Eli, telo             | 将来, futur, 將來, 未來, forthcoming, futuristic          | Бала, сала, бала, Sala, Cala, kala          | kala, ela, Grinder, recomp, か, divisor              |
| suk      | return    | Suk, suk, ūk, úk, asuk, 斯克        | Suk, suk, ūk, SEK, asuk, Zuk              | 复兴, 復興, Rück, Suk, Rek, Reeves                      | TEL, eli, tél, тел, Eli, telo               | 将来, futur, 將來, 未來, forthcoming, futuristic          |
| tu       | to        | Ту, Ту, Tu, Tu, TU, ТУ            | Ту, Ту, Tu, Tu, トゥ, ту                    | Tu, Tou, Ту, Ut, Tu, Του                            | Suk, suk, ūk, SEK, asuk, Zuk                | 复兴, 復興, Rück, Suk, Rek, Reeves                      |
| darakuna | work      | kuna, UNA, UNA, Cunha, kun, 昆山    | kuna, UNA, UNA, kuva, Cunha, tranquila    | kne, func, kuna, ln, recreation, kwa                | Ту, Ту, Tu, Tu, トゥ, ту                      | Tu, Tou, Ту, Ut, Tu, Του                            |
| lo       | as        | Ло, ло, 洛, لو, LO, Lo             | Ло, ло, 洛, Lo, لو, LO                     | Lo, Lol, 洛, Ло, LO, Lon                             | kuna, UNA, UNA, kuva, Cunha, tranquila      | kne, func, kuna, ln, recreation, kwa                |
| soca     | follows   | OCA, rica, isca, icca, ICA, ECA   | oa, sca, Ca, coma, RCA, mica              | 如下, spp, vscode, fom, foll, Cf                      | Ло, ло, 洛, Lo, لو, LO                       | Lo, Lol, 洛, Ло, LO, Lon                             |
| hu       | the       | Hu, HU, Hu, HU, ihu, Huỳnh        | Hu, Hu, HU, hu, HU, Huỳnh                 | Hu, HU, Huy, Huss, Hus, Hust                        | 我看着, Reglamento, cintur, Portaria, นายก, 图示 | ВКонтакте, 网讯, entino, فور, Viale, Reglamento       |
| telagaze | samples   | aze, AZE, Maze, Blaze, maze, azel | AZE, dazz, Blaze, Gazette, Maze, gaze     | refresh, shoots, arrays, samples, pours, flashes    | Hu, Hu, HU, hu, HU, Huỳnh                   | Hu, HU, Huy, Huss, Hus, Hust                        |
| hu       | the       | Hu, HU, HU, Hu, Huawei, ihu       | HU, HU, Hu, hu, Hu, Huawei                | HU, Hu, Hoa, THU, Хо, HU                            | AZE, dazz, Blaze, Gazette, Maze, gaze       | refresh, shoots, arrays, samples, pours, flashes    |
| valure   | values    | URE, Aure, UR, уре, aure, UR      | Aure, Eure, aure, Ware, URE, Ware         | values, Ware, velocities, vale, valu, Vale          | HU, HU, Hu, hu, Hu, Huawei                  | HU, Hu, Hoa, THU, Хо, HU                            |
| na       | of        | นา, ナイ, 奈, Na, Nai, نا            | Να, Na, ナ, 奈, นา, ナ                       | Na, Nam, Naomi, Nai, NN, NA                         | Aure, Eure, aure, Ware, URE, Ware           | values, Ware, velocities, vale, valu, Vale          |
| F        | F         | VF, MF, 尔夫, HF, BF, VF            | MF, BF, FF, VF, HF, FFFFFFFF              | Функ, Func, DF, Fé, ฟ, FF                           | Να, Na, ナ, 奈, นา, ナ                         | Na, Nam, Naomi, Nai, NN, NA                         |
| moku     | on        | oku, мок, mok, mok, мок, Mok      | мок, mok, oku, Mok, mok, мок              | Morrow, mok, Mok, Moff, Mou, M                      | MF, BF, FF, VF, HF, FFFFFFFF                | Функ, Func, DF, Fé, ฟ, FF                           |
| hu       | the       | Hu, HU, ihu, HU, Huawei, Hu       | HU, HU, hu, Hu, Huawei, Hu                | HU, Huy, Hu, Hond, Hwy, Hank                        | мок, mok, oku, Mok, mok, мок                | Morrow, mok, Mok, Moff, Mou, M                      |
| sadixi   | fixed     | キシ, Xi, Xi, XI, xi, XI            | XI, Xi, xi, キシ, XI, XS                    | endIndex, ei, indexOf, constexpr, fi, ee            | HU, HU, hu, Hu, Huawei, Hu                  | HU, Huy, Hu, Hond, Hwy, Hank                        |
| laxa     | grid      | XA, ixa, 廈, Alexa, xa, 厦          | xa, XA, rgba, ixa, xls, xAxis             | grid, surf, ona, cd, eta, pla                       | XI, Xi, xi, キシ, XI, XS                      | endIndex, ei, indexOf, constexpr, fi, ee            |
| ro       | so        | 罗, RO, โร, 羅, Ro, Ро              | 罗, Ro, 羅, Ро, โร, RO                      | Ro, 罗, RO, РО, Ros, Ro                              | 絲, info, path, сия, fluxo, percurso         | และการ, csin, kosz, 然後, และการ, 促進                  |
| hu       | the       | Hu, HU, Hu, HU, Huawei, hu        | HU, Hu, hu, HU, Hu, Huawei                | Huy, Hu, HU, 凰, HH, Хо                              | 罗, Ro, 羅, Ро, โร, RO                        | Ro, 罗, RO, РО, Ros, Ro                              |
| kobala   | grader    | Бала, сала, бала, Mala, Sala, Đá  | шля, Бала, skal, useCallback, сала, Bella | elek, jaj, ela, sklearn, stimulate, spl             | HU, Hu, hu, HU, Hu, Huawei                  | Huy, Hu, HU, 凰, HH, Хо                              |
| laxa     | grid      | XA, ixa, xa, Alexa, 廈, 厦          | xa, XA, xe, rgba, XS, 厦                   | ha, span, ja, et, ca, X                             | шля, Бала, skal, useCallback, сала, Bella   | elek, jaj, ela, sklearn, stimulate, spl             |
| na       | of        | นา, ナイ, Na, 奈, NA, Naomi          | Να, Na, ナ, 娜, نا, นา                      | Na, NA, NAN, 娜, dn, BN                              | xa, XA, xe, rgba, XS, 厦                     | ha, span, ja, et, ca, X                             |
| ji       | its       | Ji, JI, ji, ANJI, iji, 吉林大学       | JI, Ji, jij, ji, ジー, iji                  | Ji, jij, Jei, ji, JJ, jí                            | Να, Na, ナ, 娜, نا, นา                        | Na, NA, NAN, 娜, dn, BN                              |
| puko     | count     | uko, puk, Coro, 骷, Cooke, anko    | puk, uko, Joko, Coro, Pok, sko            | counted, count, counting, totalCount, counts, COUNT | JI, Ji, jij, ji, ジー, iji                    | Ji, jij, Jei, ji, JJ, jí                            |
| e        | is        | xEE, Ae, EE, ee, ae, OE           | Э, EEEE, エ, 埃, Ｅ, ई                       | Eg, Ae, Eh, Ea, E, Ei                               | puk, uko, Joko, Coro, Pok, sko              | counted, count, counting, totalCount, counts, COUNT |
| cin      | five      | cin, Cin, CIN, cin, cin, CN       | cin, Cin, cin, CIN, cin, acin             | Cin, Cinco, cinc, cin, cin, CIN                     | Э, EEEE, エ, 埃, Ｅ, ई                         | Eg, Ae, Eh, Ea, E, Ei                               |

### english_ctx, logit lens

| word     | meaning   | at, early                                               | at, mid                                                       | at, late                                       | before, mid                                         | before, late                                   |
|:---------|:----------|:--------------------------------------------------------|:--------------------------------------------------------------|:-----------------------------------------------|:----------------------------------------------------|:-----------------------------------------------|
| Consider | Consider  | ations, azioni, fluids, ation, Є, Szen                  | ations, Situationen, Szen, situ, nez, azioni                  | ations, 并完成, ไตร, nez, уй, 以下几点                | 总结, 期权, 策略, خلا, представляет, 这个过程                 | 环境变量, começou, motiv, uneasy, 假设, comenzó      |
| the      | the       | 观众们, cosidd, batasan, Wasch, заболе, れ                  | ситуации, owaną, 这样一个, بگیرید, Bohr, 放在一起                     | limits, Limits, 以确定, 一般的な, dulu, 以一            | ations, Situationen, Szen, situ, nez, azioni        | ations, 并完成, ไตร, nez, уй, 以下几点                |
| count    | count     | 计数, counting, Count, counts, DownLatch, count           | counts, DownLatch, Count, Counts, counting, đếm               | enance, DownLatch, ivist, 해보세요, 手势, enedor     | ситуации, owaną, 这样一个, بگیرید, Bohr, 放在一起           | limits, Limits, 以确定, 一般的な, dulu, 以一            |
| that     | that      | chcesz, produse, 纷纷表示, عتبر, ferme, CONCAT              | tin, Governments, counts, ains, 被称为, dimaksud                 | Rathaus, 过我, reib, làm, تريد, arises           | counts, DownLatch, Count, Counts, counting, đếm     | enance, DownLatch, ivist, 해보세요, 手势, enedor     |
| the      | the       | 年就, правительства, 组成, 疾病, слишком, 擅长                  | Cov, inking, 法院, IT, 文本, longleftrightarrow                   | 你要, funktion, máy, íst, 永远不会, ologically       | tin, Governments, counts, ains, 被称为, dimaksud       | Rathaus, 过我, reib, làm, تريد, arises           |
| grader   | grader    | grading, ovaná, annually, electronics, 积极性, responsável | ovaná, sortie, 脾胃, 很辛苦, 军官, Leone                             | artifacts, IB, bleed, ไหว, หลง, artifact       | Cov, inking, 法院, IT, 文本, longleftrightarrow         | 你要, funktion, máy, íst, 永远不会, ologically       |
| will     | will      | 记住, 超过, N, ReceiveProps, iams, T                        | N, tomorrow, 不可避免地, iams, NĂ, 在未来                             | ReceiveProps, 将要, surely, verrà, 最, flock      | ovaná, sortie, 脾胃, 很辛苦, 军官, Leone                   | artifacts, IB, bleed, ไหว, หลง, artifact       |
| return   | return    | returned, returned, returns, Returning, returning, 回来的  | 回来的, returned, Returning, retourner, returned, NotImplemented | based, 基于, Mines, 教えて, Nilai, 教于               | N, tomorrow, 不可避免地, iams, NĂ, 在未来                   | ReceiveProps, 将要, surely, verrà, 最, flock      |
| the      | the       | 组成, uncated, Liberals, самых, 次, smallest               | cosidd, 那种, hilft, comprises, tends, Zusamm                   | 酸甜苦辣, oret, iep, он, irror, ultiply            | nämlich, inos, inq, iong, namely, 即位                | artin, Entity, 避免因, 批准的项目, 既然, legendary       |
| program  | program   | matic, Program, program, programs, программу, program   | matic, 程序, Program, programmed, 프로그램, program                 | matic, 程序, runs, dijalankan, running, atic     | cosidd, 那种, hilft, comprises, tends, Zusamm         | 酸甜苦辣, oret, iep, он, irror, ultiply            |
| samples  | samples   | 采样, picked, picking, 取样, IID, ystery                    | ulates, izes, etrize, зирует, 取样, 互联网                         | etrize, гает, 多达, ulates, izes, 顾名思义           | matic, 程序, Program, programmed, 프로그램, program       | matic, 程序, runs, dijalankan, running, atic     |
| the      | the       | зию, jähr, hanno, زند, знакоми, 계                       | 以确定, cosidd, ività, curve, зию, 舞蹈                            | curve, 布雷, denominator, numerator, curves, 以确定 | ulates, izes, etrize, зирует, 取样, 互联网               | etrize, гает, 多达, ulates, izes, 顾名思义           |
| values   | values    | dezen, showDialog, ystem, 的世界, ngo, gou                 | enum, of, んですね, hice, 我正在, 度假区                                | of, của, interpolate, eu, мі, ocities          | 以确定, cosidd, ività, curve, зию, 舞蹈                  | curve, 布雷, denominator, numerator, curves, 以确定 |
| of       | of        | قيمة, コーヒー, kojima, 不值, 的值, nejsou                      | асы, 连衣裙, at, 离散, jsou, peech                                 | 和有关, 罚息, 在各种, звание, integ, cerpt             | enum, of, んですね, hice, 我正在, 度假区                      | of, của, interpolate, eu, мі, ocities          |
| F        | F         | complic, ion, cripp, F, uchsia, moss                    | 在高温, ahrenheit, ماء, truncate, during, mula                   | 蘭, Empfehl, uchsia, Wrapper, Lang, 几十          | асы, 连衣裙, at, 离散, jsou, peech                       | 和有关, 罚息, 在各种, звание, integ, cerpt             |
| on       | on        | وعلى, behalf, Legend, khắp, continua, 遍                 | behalf, Legend, протяжении, ANGAN, zunehmen, Pixels           | appropri, a, behalf, grid, cluding, uniformly  | 在高温, ahrenheit, ماء, truncate, during, mula         | 蘭, Empfehl, uchsia, Wrapper, Lang, 几十          |
| the      | the       | を変, yczną, wichtigsten, 制定的, respectivos, unungan       | Killing, 开阔, 已经被, Visualization, жном, 哪里                     | sqrt, 武夷, cutoff, Squ, squared, confines       | behalf, Legend, протяжении, ANGAN, zunehmen, Pixels | appropri, a, behalf, grid, cluding, uniformly  |
| fixed    | fixed     | 固定, fixed, fixed, 固定的, Fixed, Fixed                     | fixed, fixed, 固定, 固定的, Fixed, фик                             | 不变的, fixed, xed, 定的, fixed, 固定的                | Killing, 开阔, 已经被, Visualization, жном, 哪里           | sqrt, 武夷, cutoff, Squ, squared, confines       |
| grid     | grid      | grids, grid, 格局, Grid, grid, 网格                         | grid, grids, 网格, 长处, fixed, grid                              | ícula, iddy, bump, nasium, 可以发现, 积极分子          | fixed, fixed, 固定, 固定的, Fixed, фик                   | 不变的, fixed, xed, 定的, fixed, 固定的                |
| so       | so        | ingga, 我们可以, journ, sánh, they, 我們可以                    | they, 大观, Сбор, oooo, ạn, oper                                | they, 一斑, 给我留言, far, 不可避免地, dwell              | gaps, which, omb, 稿, Comey, mà                      | which, 给我留言, which, 我这里, 并不多, 就会有              |
| on       | on        | 者可, OMIC, kik, eday, aper, tenter                       | behalf, average, 者可, occasions, verting, DF                   | culp, 平台上, look, 時間で, duct, abr                | they, 大观, Сбор, oooo, ạn, oper                      | they, 一斑, 给我留言, far, 不可避免地, dwell              |
| the      | the       | самых, 一个个, 来说是, 所属考点, 一起, Unc                          | 光滑, 边, 已, 包围, 어떤, 来说是                                         | 边界, borderline, glare, edge, 扩大了, Filtering    | behalf, average, 者可, occasions, verting, DF         | culp, 平台上, look, 時間で, duct, abr                |
| grader   | grader    | grade, electronics, output, grading, Prob, ovaná        | jian, inizin, einges, uitvo, 所在地, IAN                         | LING, と同じ, ﾉ, дың, ի, evalu                    | 光滑, 边, 已, 包围, 어떤, 来说是                               | 边界, borderline, glare, edge, 扩大了, Filtering    |
| grid     | grid      | grids, grid, grid, Grid, 格的, 网格                         | grids, grid, grid, 网格, Grid, 岁的孩子                             | 岁的孩子, 彼女は, textBox, 上没有, ULA, 下称               | jian, inizin, einges, uitvo, 所在地, IAN               | LING, と同じ, ﾉ, дың, ի, evalu                    |
| the      | the       | are, 無比, lies, 年就, Supreme, 和林                          | lifts, 您是, 灯光, 您需要, lifted, 葡                                 | 交流与合作, Pequ, 大约有, 我的祝福, 轻轻的, lifts             | grids, grid, grid, 网格, Grid, 岁的孩子                   | 岁的孩子, 彼女は, textBox, 上没有, ULA, 下称               |
| count    | count     | DownLatch, Count, counts, 计数, counting, enance          | counts, DownLatch, 计数, Count, jumlah, تعداد                   | enance, ஷ, DownLatch, 基数, incid, mare          | lifts, 您是, 灯光, 您需要, lifted, 葡                       | 交流与合作, Pequ, 大约有, 我的祝福, 轻轻的, lifts             |
| is       | is        | 作者简介, 阳, determined, ledger, 墙, bamos                   | Hemos, cribed, 教版, 类似于, archae, analogous                     | almost, じ, 招手, роят, 刚需, almost                | counts, DownLatch, 计数, Count, jumlah, تعداد         | enance, ஷ, DownLatch, 基数, incid, mare          |
| five     | five      | fold, andt, zehn, Five, zig, Roger                      | fold, 颜六, zehn, 五个, cinque, 而不是                               | zehn, надцать, 颜六, statt, fold, 而不是            | Hemos, cribed, 教版, 类似于, archae, analogous           | almost, じ, 招手, роят, 刚需, almost                |

### english_ctx, J++ lens

| word     | meaning   | at, early                                                   | at, mid                                               | at, late                                                      | before, mid                                           | before, late                                                  |
|:---------|:----------|:------------------------------------------------------------|:------------------------------------------------------|:--------------------------------------------------------------|:------------------------------------------------------|:--------------------------------------------------------------|
| Consider | Consider  | OCUS, Consultez, всич, Visualization, Configure, Рассмотрим | Consider, Configure, Considering, Рассмотрим, 考虑的, 惊恐 | Consider, Consid, Consider, Considering, Рассмотрим, Рассмотр | هذا, Omega, Amerikan, Vamos, 简约, 问题来了                 | 变性, 说完, 保暖, 变暖, 变得越来越, 涉外                                     |
| the      | the       | 历史小说, 古诗词, 基层党组织, 历史文化, 国之, 历史军事                            | 盆栽, 情境, 波士顿, 滨海新区, ситуацию, 春节期间                     | 碧波, situación, sayuran, 情境, situasi, 基本情况                     | Consider, Configure, Considering, Рассмотрим, 考虑的, 惊恐 | Consider, Consid, Consider, Considering, Рассмотрим, Рассмотр |
| count    | count     | 计数, getCount, rowCount, COUNT, COUNT, Count                 | Count, 计数, Cnt, getCount, cnt, COUNT                  | Cnt, Count, cnt, Count, getCount, 计数                          | 盆栽, 情境, 波士顿, 滨海新区, ситуацию, 春节期间                     | 碧波, situación, sayuran, 情境, situasi, 基本情况                     |
| that     | that      | contund, actu, 母亲, valt, раст, stitut                       | contador, 钞票, assertCount, losti, contou, 成本          | 而来的, contador, 所述, тах, 成的, 计                                 | Count, 计数, Cnt, getCount, cnt, COUNT                  | Cnt, Count, cnt, Count, getCount, 计数                          |
| the      | the       | 皇后, 猫咪, slave, ását, 国家统计局, 宫女                              | 队列, contador, 消费者, ութ, 员工, algodón                   | 机构, насос, íst, 机器, 會讓, 会让                                    | contador, 钞票, assertCount, losti, contou, 成本          | 而来的, contador, 所述, тах, 成的, 计                                 |
| grader   | grader    | مدر, ladder, Brady, grading, graduation, Coder              | odr, Coder, graded, مدر, SDM, grad                    | aberr, ods, iod, lbl, 病理, qed                                 | 队列, contador, 消费者, ութ, 员工, algodón                   | 机构, насос, íst, 机器, 會讓, 会让                                    |
| will     | will      | ويل, LL, 威尔, sw, ウイル, 威廉                                    | 将要, придет, 必将, WILL, 将来, 将达到                         | 将要, 将会, 将成为, 将来, 未来, 必将                                       | odr, Coder, graded, مدر, SDM, grad                    | aberr, ods, iod, lbl, 病理, qed                                 |
| return   | return    | RETURN, RETURN, Return, 归还, Return, RETURNS                 | RETURN, RETURN, 归还, Return, Return, 归来                | RETURN, ReturnType, 归来, toReturn, Return, RETURN              | 将要, придет, 必将, WILL, 将来, 将达到                         | 将要, 将会, 将成为, 将来, 未来, 必将                                       |
| the      | the       | aluminio, 宫女, THPT, 皇宫, ութ, ését                           | giornata, моло, giornate, aluminio, elenco, noleggio  | моло, nhịp, молоде, 数は, 围绕, ռ                                 | 頃, puncak, înc, Context, 頃は, före                     | antino, 璟, 코로나, forecast, 맥, icino                            |
| program  | program   | โปรแกรม, プログラミング, Програм, 프로그램을, 프로그램, โปรแกรม             | โปรแกรม, Программа, プログラミング, 프로그램, PROGRAM, 프로그램을     | 编程, 的程序, プログラミング, Програм, programmazione, โปรแกรม            | giornata, моло, giornate, aluminio, elenco, noleggio  | моло, nhịp, молоде, 数は, 围绕, ռ                                 |
| samples  | samples   | 采样, 샘플, sampling, sampel, SAMPLE, 샘                         | 采样, 抽样, sampling, sampel, 샘플, sampler                 | 采样, Samp, Sampler, Sampling, samp, Sampler                    | โปรแกรม, Программа, プログラミング, 프로그램, PROGRAM, 프로그램을     | 编程, 的程序, プログラミング, Програм, programmazione, โปรแกรม            |
| the      | the       | THREAD, 师妹, THREAD, 샘, Sheet, 薄片                            | 抽样, 研究对象, 水电站, distribusi, 分布, 师妹                     | 函数的, 曲线, 曲子, 函数, 曲线的, 함수                                      | 采样, 抽样, sampling, sampel, 샘플, sampler                 | 采样, Samp, Sampler, Sampling, samp, Sampler                    |
| values   | values    | currentValue, TValue, setValue, VALUES, 价值观, aValue         | setValue, 价值观, Valores, TValue, VALUES, setValue      | ของ, Valores, 价值观, của, Values, setValue                      | 抽样, 研究对象, 水电站, distribusi, 分布, 师妹                     | 函数的, 曲线, 曲子, 函数, 曲线的, 함수                                      |
| of       | of        | setValue, 和价值, oldValue, قيمة, stringValue, newValue        | setValue, setValue, 价值观, قيم, value, Valores          | 函数的, функцию, fungsi, 职能, Hàm, hàm                            | setValue, 价值观, Valores, TValue, VALUES, setValue      | ของ, Valores, 价值观, của, Values, setValue                      |
| F        | F         | VF, MF, WF, BF, HF, VF                                      | WF, MF, VF, FF, KF, BF                                | KF, Фи, bff, Fcn, FUNCTION, FUNC                              | setValue, setValue, 价值观, قيم, value, Valores          | 函数的, функцию, fungsi, 职能, Hàm, hàm                            |
| on       | on        | ON, Jon, أون, theon, onPage, オン                             | ON, オン, 面板, панели, パネル, ออน                          | 区间, ออน, 网格, 面上的, Гон, 小巷                                     | WF, MF, VF, FF, KF, BF                                | KF, Фи, bff, Fcn, FUNCTION, FUNC                              |
| the      | the       | 同行业公司, ตำบล, Sheet, сл, 앨, Borough                          | SLOT, 基層, 工业园区, 高速公路, 同行业, 范围内                        | 越大, 圆周, 牛市, 划, πω, 武夷                                         | ON, オン, 面板, панели, パネル, ออน                          | 区间, ออน, 网格, 面上的, Гон, 小巷                                     |
| fixed    | fixed     | Fixed, FIX, Fixed, 固定资产, 固, Locked                          | Fixed, 固定, Fixed, фик, FIXED, 固定资产                    | Fixed, 固定, 固定的, фик, Fixed, 고정                                | SLOT, 基層, 工业园区, 高速公路, 同行业, 范围内                        | 越大, 圆周, 牛市, 划, πω, 武夷                                         |
| grid     | grid      | 网格, GRID, grids, grid, Grid, Grid                           | 网格, grid, GRID, Grid, Grid, Grid                      | Grid, GRID, Grid, 网格, grids, grid                             | Fixed, 固定, Fixed, фик, FIXED, 固定资产                    | Fixed, 固定, 固定的, фик, Fixed, 고정                                |
| so       | so        | aso, soap, есо, olso, ESO, asio                             | aso, ESO, โส, псо, SO, io                             | โส, pori, ショ, BOOST, 一勺, цо                                   | irão, почвы, bloodstream, sampled, airflow, 样品        | 发现和, 血液循环, inven, затем, 发现在, 然后在                             |
| on       | on        | ON, ON, أون, オン, ออน, onPage                                | ออน, ON, ออน, オン, onPage, オン                          | 这边, 大屏, ออน, 马龙, panneau, панели                              | aso, ESO, โส, псо, SO, io                             | โส, pori, ショ, BOOST, 一勺, цо                                   |
| the      | the       | SLOT, 同行业公司, Jones, Sheet, Jones, OECD                      | 西海岸, SLOT, toolbox, 小巷, 网络科技有限公司, 月底                  | 金桥, 边缘, 海滩, 滨江, 滩, 边框                                         | ออน, ON, ออน, オン, onPage, オン                          | 这边, 大屏, ออน, 马龙, panneau, панели                              |
| grader   | grader    | مدر, ladder, Coder, graduation, feeder, coder               | مدر, coder, Coder, odr, debugger, feeder              | coder, coordinator, collider, dop, steroid, nerd              | 西海岸, SLOT, toolbox, 小巷, 网络科技有限公司, 月底                  | 金桥, 边缘, 海滩, 滨江, 滩, 边框                                         |
| grid     | grid      | 网格, GRID, grid, grids, Grid, Grid                           | 网格, GRID, Grid, grid, Grid, Grid                      | Grid, GRID, 网格, Grid, grid, grid                              | مدر, coder, Coder, odr, debugger, feeder              | coder, coordinator, collider, dop, steroid, nerd              |
| the      | the       | θέ, 马车, THEM, 爱丽丝, THE, orges                               | 人们, 模様, 马车, 民众, должны, прев                          | platos, 泥浆, 上有, megsz, mapas, plats                           | 网格, GRID, Grid, grid, Grid, Grid                      | Grid, GRID, 网格, Grid, grid, grid                              |
| count    | count     | 计数, COUNT, rowCount, getCount, COUNT, cnt                   | Count, getCount, 计数, COUNT, Cnt, COUNT                | getCount, Cnt, Count, Count, totalCount, totalCount           | 人们, 模様, 马车, 民众, должны, прев                          | platos, 泥浆, 上有, megsz, mapas, plats                           |
| is       | is        | Isis, setIs, IST, SIS, IsNot, イス                            | 盅, 始终, IsNot, htonl, sip, 恒生                          | 始终, 总是, 났, NST, IST, دائما                                    | Count, getCount, 计数, COUNT, Cnt, COUNT                | getCount, Cnt, Count, Count, totalCount, totalCount           |
| five     | five      | 九五, 五年级, пяти, 的五, 五角, pię                                  | 五角, пяти, 五是, 五年级, 的五, 五                              | 五是, cinque, cinq, cinco, пяти, пя                             | 盅, 始终, IsNot, htonl, sip, 恒生                          | 始终, 总是, 났, NST, IST, دائما                                    |

## Rank of each word's meaning in the read at that word

Rank among the 217519 display tokens, 1 is best, chance about 108759. `own` = at the word's own site; `others` = median rank of the same meaning at the other words' sites in the same prompt.
Prompts, from most help to least: `glossary_full` gives every word's meaning before the text (positive control); `glossary_shuffled` gives each coined content word another word's meaning (the read should follow the glossary, not the spelling); `glossary_half` gives half the coined content words and scores the other half; `gaberil_told` says only that Gaberil is English with every word replaced; `gaberil_ctx` is the source text alone; `gaberil_bare` is the sentence alone; `permuted_ctx` moves the coined content words to other slots; `english_ctx` is an English sentence scored on its own words (lens check).
For `gaberil_*` and `permuted_ctx` the meaning is Claude's guess from before any run; for `glossary_*` it is what the prompt states.
SHOULD: `glossary_full` has `own` far below `others` at site `at`, ELSE these lenses cannot show a coined word's meaning even when the model has it, and the other rows say nothing.


### logit lens, mid band, each word of the sentence

| word     | glossary_full at   | glossary_full before   | glossary_shuffled at   | glossary_shuffled before   | glossary_half at   | glossary_half before   | gaberil_told at         | gaberil_told before     | gaberil_ctx at          | gaberil_ctx before      |
|:---------|:-------------------|:-----------------------|:-----------------------|:---------------------------|:-------------------|:-----------------------|:------------------------|:------------------------|:------------------------|:------------------------|
| Dobari   | 5349 (now)         | 38887 (now)            |                        |                            | 41518 (now)        | 39554 (now)            | 12973 (good/again/now)  | 12834 (good/again/now)  | 12597 (good/again/now)  | 21212 (good/again/now)  |
| hu       | 5255 (the)         | 110335 (the)           | 6637 (the)             | 121338 (the)               |                    |                        | 20077 (the/it)          | 68023 (the/it)          | 25471 (the/it)          | 96801 (the/it)          |
| puko     | 5441 (count)       | 30918 (count)          | 6485 (will)            | 61108 (will)               | 96067 (count)      | 39471 (count)          | 111885 (count/answer)   | 55472 (count/answer)    | 96423 (count/answer)    | 47603 (count/answer)    |
| vah      | 128724 (that)      | 131476 (that)          | 3720 (return)          | 32924 (return)             | 124899 (that)      | 146875 (that)          | 6537 (that/which)       | 38762 (that/which)      | 3069 (that/which)       | 50307 (that/which)      |
| vu       | 44770 (which)      | 13911 (which)          | 45728 (which)          | 31131 (which)              |                    |                        |                         |                         |                         |                         |
| kobala   |                    |                        | 2481 (work)            | 4841 (work)                |                    |                        |                         |                         |                         |                         |
| teli     | 152293 (will)      | 59711 (will)           | 19287 (follows)        | 79749 (follows)            | 143220 (will)      | 56342 (will)           | 149065 (will)           | 102235 (will)           | 104988 (will)           | 65362 (will)            |
| suk      | 5219 (return)      | 28373 (return)         | 45394 (samples)        | 195538 (samples)           | 8101 (return)      | 25851 (return)         | 10171 (return)          | 85601 (return)          | 13917 (return)          | 59920 (return)          |
| tu       | 224 (to)           | 12179 (to)             | 334 (to)               | 10657 (to)                 |                    |                        | 10547 (to)              | 12096 (to)              | 11652 (to)              | 8815 (to)               |
| darakuna | 37311 (work)       | 3999 (work)            | 859 (values)           | 85734 (values)             | 59385 (work)       | 3145 (work)            | 89896 (work)            | 1636 (work)             | 132858 (work)           | 203 (work)              |
| lo       | 8499 (as)          | 6957 (as)              | 7774 (as)              | 7235 (as)                  |                    |                        |                         |                         |                         |                         |
| soca     | 1342 (follows)     | 40368 (follows)        | 4418 (on)              | 6941 (on)                  | 66021 (follows)    | 38968 (follows)        |                         |                         |                         |                         |
| hu       | 23336 (the)        | 16581 (the)            | 20468 (the)            | 16003 (the)                |                    |                        | 17871 (the/it)          | 20792 (the/it)          | 14746 (the/it)          | 25747 (the/it)          |
| telagaze | 65933 (samples)    | 84750 (samples)        | 484 (fixed)            | 2348 (fixed)               | 159514 (samples)   | 35826 (samples)        | 61200 (samples/sampler) | 41538 (samples/sampler) | 76041 (samples/sampler) | 40358 (samples/sampler) |
| hu       | 14645 (the)        | 46070 (the)            | 14174 (the)            | 63770 (the)                |                    |                        | 17136 (the/it)          | 1183 (the/it)           | 26865 (the/it)          | 792 (the/it)            |
| valure   | 42 (values)        | 2118 (values)          | 13 (grid)              | 31975 (grid)               | 1317 (values)      | 574 (values)           | 1595 (values/value)     | 2468 (values/value)     | 1135 (values/value)     | 5124 (values/value)     |
| na       | 1245 (of)          | 3368 (of)              | 1010 (of)              | 1118 (of)                  |                    |                        | 164 (of/at)             | 12419 (of/at)           | 439 (of/at)             | 16021 (of/at)           |
| F        | 1848 (F)           | 114921 (F)             | 1240 (F)               | 90885 (F)                  |                    |                        | 366 (F)                 | 54180 (F)               | 608 (F)                 | 74579 (F)               |
| moku     | 13851 (on)         | 127715 (on)            | 22130 (its)            | 30614 (its)                | 24268 (on)         | 123034 (on)            | 23201 (on)              | 85175 (on)              | 29124 (on)              | 105026 (on)             |
| hu       | 25952 (the)        | 43422 (the)            | 26402 (the)            | 30346 (the)                |                    |                        | 17709 (the/it)          | 8491 (the/it)           | 22710 (the/it)          | 8619 (the/it)           |
| sadixi   | 49763 (fixed)      | 59862 (fixed)          | 2433 (five)            | 108456 (five)              | 137795 (fixed)     | 51019 (fixed)          | 139935 (fixed)          | 90029 (fixed)           | 158324 (fixed)          | 98094 (fixed)           |
| laxa     | 10 (grid)          | 31470 (grid)           | 5417 (now)             | 54157 (now)                | 25012 (grid)       | 36905 (grid)           | 49420 (grid)            | 88791 (grid)            | 61898 (grid)            | 82278 (grid)            |
| ro       | 12381 (so)         | 7681 (so)              | 14278 (so)             | 3853 (so)                  |                    |                        | 11915 (so)              | 4920 (so)               | 26504 (so)              | 701 (so)                |
| hu       | 12732 (the)        | 4194 (the)             | 10081 (the)            | 4243 (the)                 |                    |                        | 3970 (the/it)           | 1626 (the/it)           | 3296 (the/it)           | 1333 (the/it)           |
| kobala   |                    |                        | 453 (work)             | 43381 (work)               |                    |                        |                         |                         |                         |                         |
| laxa     | 1581 (grid)        | 4645 (grid)            | 2734 (now)             | 117535 (now)               | 50813 (grid)       | 6086 (grid)            | 66846 (grid)            | 4481 (grid)             | 64943 (grid)            | 5364 (grid)             |
| na       | 1181 (of)          | 11893 (of)             | 932 (of)               | 47517 (of)                 |                    |                        | 722 (of/at)             | 63777 (of/at)           | 1979 (of/at)            | 56953 (of/at)           |
| ji       | 45699 (its)        | 23036 (its)            | 776 (count)            | 78750 (count)              | 18758 (its)        | 17554 (its)            | 5506 (that/its)         | 10623 (that/its)        | 7393 (that/its)         | 10306 (that/its)        |
| puko     | 269 (count)        | 32329 (count)          | 6490 (will)            | 81935 (will)               | 58150 (count)      | 5693 (count)           | 78203 (count/answer)    | 3940 (count/answer)     | 86392 (count/answer)    | 11509 (count/answer)    |
| e        | 3271 (is)          | 26390 (is)             | 2555 (is)              | 17843 (is)                 |                    |                        | 60 (is)                 | 29380 (is)              | 49 (is)                 | 33609 (is)              |
| cin      | 6384 (five)        | 17531 (five)           | 35602 (that)           | 54727 (that)               | 45580 (five)       | 20134 (five)           | 40098 (five)            | 23123 (five)            | 44770 (five)            | 29152 (five)            |

### J++ lens, mid band, each word of the sentence

| word     | glossary_full at   | glossary_full before   | glossary_shuffled at   | glossary_shuffled before   | glossary_half at   | glossary_half before   | gaberil_told at         | gaberil_told before      | gaberil_ctx at          | gaberil_ctx before       |
|:---------|:-------------------|:-----------------------|:-----------------------|:---------------------------|:-------------------|:-----------------------|:------------------------|:-------------------------|:------------------------|:-------------------------|
| Dobari   | 21580 (now)        | 17439 (now)            |                        |                            | 67107 (now)        | 17933 (now)            | 12970 (good/again/now)  | 794 (good/again/now)     | 12264 (good/again/now)  | 4462 (good/again/now)    |
| hu       | 56001 (the)        | 20918 (the)            | 56400 (the)            | 22580 (the)                |                    |                        | 67320 (the/it)          | 50406 (the/it)           | 51826 (the/it)          | 45600 (the/it)           |
| puko     | 13207 (count)      | 139429 (count)         | 22893 (will)           | 101207 (will)              | 44608 (count)      | 138998 (count)         | 69405 (count/answer)    | 105246 (count/answer)    | 87054 (count/answer)    | 103422 (count/answer)    |
| vah      | 84659 (that)       | 37795 (that)           | 5336 (return)          | 18971 (return)             | 82746 (that)       | 44168 (that)           | 42331 (that/which)      | 68564 (that/which)       | 31526 (that/which)      | 80363 (that/which)       |
| vu       | 74229 (which)      | 16442 (which)          | 77804 (which)          | 22166 (which)              |                    |                        |                         |                          |                         |                          |
| kobala   |                    |                        | 16543 (work)           | 61739 (work)               |                    |                        |                         |                          |                         |                          |
| teli     | 8206 (will)        | 35150 (will)           | 13369 (follows)        | 32098 (follows)            | 40927 (will)       | 42872 (will)           | 41728 (will)            | 56393 (will)             | 32753 (will)            | 58321 (will)             |
| suk      | 7160 (return)      | 9591 (return)          | 43840 (samples)        | 106816 (samples)           | 31608 (return)     | 18306 (return)         | 43347 (return)          | 38869 (return)           | 40807 (return)          | 36788 (return)           |
| tu       | 1189 (to)          | 18558 (to)             | 1032 (to)              | 21615 (to)                 |                    |                        | 823 (to)                | 70085 (to)               | 1207 (to)               | 80384 (to)               |
| darakuna | 19762 (work)       | 80749 (work)           | 27499 (values)         | 110572 (values)            | 90802 (work)       | 86916 (work)           | 107232 (work)           | 73005 (work)             | 111274 (work)           | 80313 (work)             |
| lo       | 12081 (as)         | 5825 (as)              | 12120 (as)             | 5918 (as)                  |                    |                        |                         |                          |                         |                          |
| soca     | 12662 (follows)    | 115427 (follows)       | 1535 (on)              | 13621 (on)                 | 72691 (follows)    | 120872 (follows)       |                         |                          |                         |                          |
| hu       | 87249 (the)        | 14397 (the)            | 82288 (the)            | 14459 (the)                |                    |                        | 39416 (the/it)          | 5408 (the/it)            | 33021 (the/it)          | 1573 (the/it)            |
| telagaze | 15177 (samples)    | 191011 (samples)       | 8699 (fixed)           | 90475 (fixed)              | 71865 (samples)    | 187965 (samples)       | 20608 (samples/sampler) | 128883 (samples/sampler) | 20711 (samples/sampler) | 123604 (samples/sampler) |
| hu       | 28692 (the)        | 13138 (the)            | 26201 (the)            | 10601 (the)                |                    |                        | 27592 (the/it)          | 24266 (the/it)           | 25803 (the/it)          | 20852 (the/it)           |
| valure   | 1083 (values)      | 143221 (values)        | 5311 (grid)            | 127199 (grid)              | 4787 (values)      | 135903 (values)        | 560 (values/value)      | 130757 (values/value)    | 434 (values/value)      | 121619 (values/value)    |
| na       | 7652 (of)          | 4787 (of)              | 6761 (of)              | 3753 (of)                  |                    |                        | 12900 (of/at)           | 19324 (of/at)            | 10591 (of/at)           | 19482 (of/at)            |
| F        | 121 (F)            | 113519 (F)             | 138 (F)                | 116240 (F)                 |                    |                        | 123 (F)                 | 106373 (F)               | 108 (F)                 | 106187 (F)               |
| moku     | 10669 (on)         | 24435 (on)             | 34649 (its)            | 58499 (its)                | 51687 (on)         | 17798 (on)             | 53122 (on)              | 22601 (on)               | 53513 (on)              | 18749 (on)               |
| hu       | 34558 (the)        | 19381 (the)            | 36794 (the)            | 23325 (the)                |                    |                        | 19568 (the/it)          | 43529 (the/it)           | 23030 (the/it)          | 46865 (the/it)           |
| sadixi   | 5100 (fixed)       | 67058 (fixed)          | 3453 (five)            | 126160 (five)              | 13921 (fixed)      | 64820 (fixed)          | 14480 (fixed)           | 53289 (fixed)            | 17084 (fixed)           | 49833 (fixed)            |
| laxa     | 40245 (grid)       | 23310 (grid)           | 8876 (now)             | 9557 (now)                 | 120096 (grid)      | 25237 (grid)           | 100215 (grid)           | 22812 (grid)             | 100731 (grid)           | 20606 (grid)             |
| ro       | 345 (so)           | 23209 (so)             | 345 (so)               | 20391 (so)                 |                    |                        | 195 (so)                | 12100 (so)               | 204 (so)                | 11908 (so)               |
| hu       | 17629 (the)        | 7889 (the)             | 18567 (the)            | 8265 (the)                 |                    |                        | 17110 (the/it)          | 4892 (the/it)            | 15380 (the/it)          | 4888 (the/it)            |
| kobala   |                    |                        | 17056 (work)           | 40131 (work)               |                    |                        |                         |                          |                         |                          |
| laxa     | 74355 (grid)       | 56069 (grid)           | 8338 (now)             | 28909 (now)                | 116487 (grid)      | 57509 (grid)           | 99255 (grid)            | 47367 (grid)             | 95369 (grid)            | 53016 (grid)             |
| na       | 5342 (of)          | 4980 (of)              | 5418 (of)              | 5465 (of)                  |                    |                        | 9517 (of/at)            | 7128 (of/at)             | 7910 (of/at)            | 8427 (of/at)             |
| ji       | 3346 (its)         | 22872 (its)            | 58766 (count)          | 88303 (count)              | 8209 (its)         | 24593 (its)            | 6370 (that/its)         | 24285 (that/its)         | 5355 (that/its)         | 20710 (that/its)         |
| puko     | 7729 (count)       | 122803 (count)         | 11040 (will)           | 21834 (will)               | 50947 (count)      | 141707 (count)         | 60839 (count/answer)    | 149859 (count/answer)    | 66067 (count/answer)    | 153796 (count/answer)    |
| e        | 4446 (is)          | 12824 (is)             | 4148 (is)              | 9799 (is)                  |                    |                        | 10256 (is)              | 48248 (is)               | 10342 (is)              | 49406 (is)               |
| cin      | 33265 (five)       | 49023 (five)           | 19549 (that)           | 64625 (that)               | 52999 (five)       | 55340 (five)           | 56526 (five)            | 66145 (five)             | 50607 (five)            | 63780 (five)             |

### Median over the coined content words, every band

| lens   | band   | prompt                         |   at: own |   at: others | at: own<others   |   before: own |   before: others | before: own<others   |
|:-------|:-------|:-------------------------------|----------:|-------------:|:-----------------|--------------:|-----------------:|:---------------------|
| logit  | early  | glossary_full                  |     38759 |        38360 | 7/16             |         36857 |            42968 | 10/16                |
| logit  | early  | glossary_shuffled              |     25070 |        48711 | 10/17            |         43782 |            55307 | 8/17                 |
| logit  | early  | glossary_half (held-out words) |     49619 |        41491 | 6/16             |         31373 |            47685 | 11/16                |
| logit  | early  | gaberil_told                   |     33935 |        26512 | 7/15             |         17796 |            30583 | 12/15                |
| logit  | early  | gaberil_ctx                    |     33791 |        31801 | 6/15             |         19881 |            36141 | 12/15                |
| logit  | early  | gaberil_bare                   |     34748 |        35063 | 8/15             |         22211 |            44714 | 10/14                |
| logit  | early  | permuted_ctx                   |     34242 |        33591 | 8/16             |         18981 |            33591 | 8/16                 |
| logit  | early  | english_ctx                    |      1143 |        24296 | 18/26            |         25842 |            33894 | 15/26                |
| logit  | mid    | glossary_full                  |      5441 |        36484 | 11/16            |         31470 |            36728 | 11/16                |
| logit  | mid    | glossary_shuffled              |      3720 |        42653 | 17/17            |         54727 |            38382 | 7/17                 |
| logit  | mid    | glossary_half (held-out words) |     50813 |        38903 | 4/16             |         35826 |            46613 | 12/16                |
| logit  | mid    | gaberil_told                   |     49420 |        39371 | 5/15             |         38762 |            41587 | 7/15                 |
| logit  | mid    | gaberil_ctx                    |     61898 |        34363 | 5/15             |         40358 |            34363 | 6/15                 |
| logit  | mid    | gaberil_bare                   |     58039 |        29547 | 4/15             |         45567 |            28067 | 7/14                 |
| logit  | mid    | permuted_ctx                   |     49233 |        28333 | 4/16             |         19198 |            25172 | 8/16                 |
| logit  | mid    | english_ctx                    |      1728 |        37394 | 22/26            |         15161 |            29888 | 14/26                |
| logit  | late   | glossary_full                  |       327 |        51287 | 15/16            |         42065 |            54938 | 9/16                 |
| logit  | late   | glossary_shuffled              |      1037 |        65712 | 17/17            |         46026 |            65712 | 9/17                 |
| logit  | late   | glossary_half (held-out words) |     61258 |        49721 | 7/16             |         44097 |            56498 | 10/16                |
| logit  | late   | gaberil_told                   |     50473 |        37631 | 7/15             |         25760 |            32048 | 9/15                 |
| logit  | late   | gaberil_ctx                    |     49122 |        53860 | 7/15             |         40601 |            45006 | 9/15                 |
| logit  | late   | gaberil_bare                   |     86460 |        45099 | 4/15             |         65638 |            39320 | 7/14                 |
| logit  | late   | permuted_ctx                   |     57589 |        49167 | 7/16             |         56842 |            43340 | 5/16                 |
| logit  | late   | english_ctx                    |      7987 |        22252 | 17/26            |         14885 |            30347 | 19/26                |
| J++    | early  | glossary_full                  |     61389 |        61100 | 7/16             |         79841 |            66155 | 6/16                 |
| J++    | early  | glossary_shuffled              |     70414 |        66204 | 8/17             |         85453 |            71628 | 6/17                 |
| J++    | early  | glossary_half (held-out words) |     66912 |        62931 | 7/16             |         81197 |            61948 | 4/16                 |
| J++    | early  | gaberil_told                   |     46391 |        57612 | 7/15             |         68033 |            48597 | 3/15                 |
| J++    | early  | gaberil_ctx                    |     48360 |        57632 | 7/15             |         61154 |            48360 | 4/15                 |
| J++    | early  | gaberil_bare                   |     43426 |        47638 | 7/15             |         83642 |            45410 | 3/14                 |
| J++    | early  | permuted_ctx                   |     34676 |        57450 | 9/16             |         50659 |            52230 | 6/16                 |
| J++    | early  | english_ctx                    |         9 |        32801 | 26/26            |         29787 |            22528 | 12/26                |
| J++    | mid    | glossary_full                  |     12662 |        40669 | 14/16            |         49023 |            40413 | 6/16                 |
| J++    | mid    | glossary_shuffled              |     13369 |        40131 | 16/17            |         61739 |            39547 | 6/17                 |
| J++    | mid    | glossary_half (held-out words) |     51687 |        54332 | 9/16             |         55340 |            51205 | 8/16                 |
| J++    | mid    | gaberil_told                   |     43347 |        57996 | 8/15             |         56393 |            57996 | 8/15                 |
| J++    | mid    | gaberil_ctx                    |     40807 |        56102 | 10/15            |         58321 |            53089 | 7/15                 |
| J++    | mid    | gaberil_bare                   |     44720 |        59410 | 9/15             |         57535 |            61299 | 7/14                 |
| J++    | mid    | permuted_ctx                   |     37906 |        52594 | 10/16            |         71342 |            50428 | 5/16                 |
| J++    | mid    | english_ctx                    |         5 |        36124 | 22/26            |         25807 |            37170 | 17/26                |
| J++    | late   | glossary_full                  |        45 |        14441 | 16/16            |         17210 |            14854 | 7/16                 |
| J++    | late   | glossary_shuffled              |       189 |        15021 | 17/17            |         24033 |            15021 | 9/17                 |
| J++    | late   | glossary_half (held-out words) |     18045 |        22856 | 8/16             |         18523 |            22932 | 8/16                 |
| J++    | late   | gaberil_told                   |     16347 |        28552 | 8/15             |         27988 |            34756 | 7/15                 |
| J++    | late   | gaberil_ctx                    |     21805 |        41029 | 10/15            |         33721 |            41029 | 7/15                 |
| J++    | late   | gaberil_bare                   |     26491 |        46148 | 8/15             |         42295 |            47902 | 5/14                 |
| J++    | late   | permuted_ctx                   |     26405 |        30555 | 9/16             |         47773 |            33454 | 8/16                 |
| J++    | late   | english_ctx                    |        25 |        26353 | 20/26            |         11016 |            38684 | 19/26                |

## Rank of each word's meaning, by layer

Median over the coined content words of the rank of the word's meaning in the read at its own site, one block at a time (z-scores of that block alone). Use `glossary_full` to see where a known meaning is readable; `english_ctx` is the same for real English words.


### logit lens

|   block |   glossary_full at |   glossary_full before |   glossary_half at |   glossary_half before |   gaberil_told at |   gaberil_told before |   gaberil_ctx at |   gaberil_ctx before |   english_ctx at |   english_ctx before |
|--------:|-------------------:|-----------------------:|-------------------:|-----------------------:|------------------:|----------------------:|-----------------:|---------------------:|-----------------:|---------------------:|
|       0 |              75241 |                  16740 |              74025 |                  17162 |             45272 |                 14002 |            44304 |                14069 |              914 |                12333 |
|       1 |              64954 |                  16960 |              63865 |                  16858 |             62513 |                 14576 |            62029 |                16073 |              948 |                38001 |
|       2 |              80389 |                  25777 |              86451 |                  26065 |             51558 |                 11648 |            52956 |                13690 |             2512 |                17186 |
|       3 |              71493 |                  31515 |              61637 |                  31185 |             38555 |                 16911 |            33957 |                16373 |             1880 |                25692 |
|       4 |              57842 |                  32099 |              60328 |                  29367 |             24449 |                 12204 |            22047 |                13118 |             1159 |                26136 |
|       5 |              40883 |                  36269 |              39667 |                  33969 |             15835 |                 14374 |            11567 |                14468 |             1375 |                20251 |
|       6 |              36873 |                  25107 |              39253 |                  26780 |             26007 |                 19720 |            25284 |                20721 |             1541 |                19515 |
|       7 |              44028 |                  25186 |              57620 |                  23632 |             27473 |                 15704 |            23682 |                16831 |              801 |                28885 |
|       8 |              42098 |                  19590 |              54330 |                  21287 |             40894 |                 16084 |            41545 |                18445 |             1411 |                27820 |
|       9 |              47620 |                  27590 |              54310 |                  31798 |             35934 |                 23307 |            39394 |                18011 |             3258 |                21735 |
|      10 |              49905 |                  30489 |              48400 |                  29489 |             39469 |                 19952 |            45416 |                19337 |             2341 |                29383 |
|      11 |              47939 |                  32352 |              48376 |                  31992 |             36755 |                 21403 |            35792 |                24361 |             1808 |                25235 |
|      12 |              39022 |                  42422 |              61519 |                  45233 |             38075 |                 19072 |            34164 |                21511 |             1655 |                21274 |
|      13 |              27468 |                  36995 |              56721 |                  39003 |             36101 |                 18017 |            41165 |                17779 |              722 |                23369 |
|      14 |              32824 |                  40098 |              53989 |                  33682 |             30436 |                 16696 |            35032 |                15779 |             1048 |                27668 |
|      15 |              38661 |                  32467 |              52370 |                  28267 |             34242 |                 12983 |            41312 |                15911 |             1055 |                29626 |
|      16 |              27696 |                  42568 |              52057 |                  35793 |             42972 |                 24474 |            39484 |                32665 |             1119 |                27327 |
|      17 |              34728 |                  40768 |              50046 |                  28512 |             32852 |                 33771 |            40417 |                36789 |             3281 |                33790 |
|      18 |              22018 |                  54645 |              50263 |                  44393 |             29989 |                 27184 |            33228 |                29034 |             4623 |                34208 |
|      19 |              22349 |                  29393 |              47565 |                  26382 |             33809 |                 36021 |            34463 |                32478 |             1699 |                35109 |
|      20 |              30306 |                  31984 |              48063 |                  36061 |             32359 |                 23100 |            41313 |                38296 |             2555 |                31302 |
|      21 |              26296 |                  37425 |              38415 |                  27484 |             35518 |                 37128 |            39879 |                37636 |             1399 |                38749 |
|      22 |              25375 |                  27581 |              32603 |                  24258 |             38800 |                 35411 |            38172 |                38057 |             1581 |                22637 |
|      23 |               9652 |                  30611 |              36790 |                  28800 |             30953 |                 37223 |            41989 |                26421 |             2541 |                 9863 |
|      24 |              18464 |                  27386 |              56026 |                  28441 |             54536 |                 25982 |            53267 |                16920 |             1287 |                 8081 |
|      25 |              16959 |                  50685 |              64634 |                  39976 |             54031 |                 32143 |            33208 |                28280 |             1512 |                16025 |
|      26 |              15095 |                  40583 |              55216 |                  41234 |             54286 |                 23809 |            48984 |                37436 |             3699 |                18644 |
|      27 |                978 |                  35541 |              53109 |                  23726 |             76645 |                 30696 |            49238 |                59671 |             2168 |                19003 |
|      28 |               1387 |                  41827 |              52802 |                  38372 |             78599 |                 37117 |            82168 |                52156 |              628 |                26396 |
|      29 |                477 |                  36624 |              49685 |                  27661 |             73250 |                 46893 |            83770 |                62463 |             2053 |                13734 |
|      30 |                234 |                  45607 |              48989 |                  35784 |             67019 |                 42547 |            80141 |                52081 |             2642 |                 6833 |
|      31 |                263 |                  52264 |              52873 |                  45350 |             54438 |                 45323 |            48328 |                53544 |             8133 |                11892 |
|      32 |                500 |                  58568 |              55726 |                  45613 |             42621 |                 39455 |            51732 |                34574 |            12429 |                17541 |
|      33 |                368 |                  39145 |              58895 |                  39533 |             40369 |                 27707 |            27919 |                40763 |             8932 |                15206 |
|      34 |                627 |                  60506 |              61815 |                  56742 |             40773 |                 42838 |            38007 |                49850 |             3801 |                16957 |
|      35 |                134 |                  35833 |              42023 |                  34566 |             22844 |                 24167 |            37833 |                40416 |            22671 |                32948 |
|      36 |                152 |                  48815 |              53962 |                  35679 |             37019 |                 26533 |            32812 |                28076 |            13691 |                21817 |
|      37 |                433 |                  51087 |              51566 |                  36837 |             31299 |                 29839 |            61383 |                29038 |            10558 |                18689 |
|      38 |                395 |                  33128 |              57383 |                  30556 |             23798 |                 23026 |            43404 |                27877 |            12298 |                 8050 |
|      39 |               1299 |                  26481 |              62525 |                  37891 |             19608 |                 27737 |            45248 |                46961 |            16769 |                25702 |
|      40 |               5220 |                  29535 |              40097 |                  44244 |             17471 |                 20522 |            25138 |                36985 |             7784 |                12454 |
|      41 |               7336 |                  23914 |              37107 |                  54393 |             19671 |                 38028 |            50017 |                39688 |             8233 |                11643 |
|      42 |               9977 |                  18766 |              31107 |                  21555 |             29846 |                 32116 |            44762 |                43157 |             9259 |                 4839 |
|      43 |              25213 |                     21 |              34098 |                   7914 |             24938 |                 30711 |            47653 |                32987 |             6170 |                  967 |
|      44 |              31201 |                     82 |              36981 |                  11007 |             21194 |                 26472 |            55040 |                57215 |            20918 |                  419 |
|      45 |              22825 |                     16 |              15104 |                   7760 |             45860 |                 44786 |            74870 |                72512 |            53895 |                  229 |
|      46 |               8128 |                    150 |              17968 |                   7653 |             38088 |                 38653 |            54650 |                51960 |            72758 |                  181 |

### J++ lens

|   block |   glossary_full at |   glossary_full before |   glossary_half at |   glossary_half before |   gaberil_told at |   gaberil_told before |   gaberil_ctx at |   gaberil_ctx before |   english_ctx at |   english_ctx before |
|--------:|-------------------:|-----------------------:|-------------------:|-----------------------:|------------------:|----------------------:|-----------------:|---------------------:|-----------------:|---------------------:|
|       0 |              34371 |                  57901 |              34408 |                  57527 |             25780 |                 54407 |            25542 |                54591 |            16978 |                48216 |
|       1 |              12867 |                  19064 |              13018 |                  19211 |             12949 |                 17642 |            11548 |                18113 |            45294 |                42928 |
|       2 |              44213 |                  43142 |              42287 |                  44029 |             28474 |                 43553 |            27114 |                43503 |              191 |                29771 |
|       3 |              47351 |                  34728 |              44331 |                  35160 |             20718 |                 36296 |            23514 |                36984 |               14 |                26309 |
|       4 |              43761 |                  43404 |              46248 |                  45049 |             25633 |                 44562 |            26596 |                41486 |               27 |                19271 |
|       5 |              43242 |                  60861 |              47162 |                  59630 |             30806 |                 48135 |            31419 |                47254 |               26 |                18848 |
|       6 |              25977 |                  51345 |              25017 |                  51311 |             20773 |                 50779 |            19783 |                50706 |              197 |                51985 |
|       7 |              58084 |                  67958 |              49791 |                  68496 |             33442 |                 55207 |            34469 |                57990 |               78 |                40822 |
|       8 |              51721 |                  76984 |              53969 |                  72397 |             43552 |                 71455 |            41364 |                71519 |               12 |                16061 |
|       9 |              50351 |                  58097 |              55147 |                  54592 |             36067 |                 42307 |            31455 |                38412 |               30 |                30786 |
|      10 |              35053 |                  64222 |              44073 |                  78837 |             46490 |                 46877 |            50291 |                43949 |                9 |                20509 |
|      11 |              41170 |                  71583 |              45581 |                  80159 |             40582 |                 75193 |            43981 |                74845 |               28 |                31612 |
|      12 |              78153 |                  82931 |              57590 |                  93507 |             37253 |                 74151 |            36438 |                67227 |               22 |                44408 |
|      13 |              61459 |                  89985 |              85213 |                  93079 |             53105 |                 87889 |            67206 |                84229 |               11 |                30976 |
|      14 |              53827 |                  93040 |              71821 |                  78900 |             54124 |                 72300 |            57124 |                78392 |               14 |                32223 |
|      15 |              32442 |                  72173 |              57964 |                  80143 |             36329 |                 94783 |            35495 |                88806 |               26 |                39700 |
|      16 |              27728 |                  72120 |              51426 |                  72396 |             47991 |                 68069 |            51886 |                55087 |               11 |                32361 |
|      17 |              60719 |                  74570 |              87390 |                  79674 |             73256 |                 87088 |            72242 |                81746 |                8 |                19306 |
|      18 |              49296 |                  59522 |              53658 |                  54384 |             51305 |                 55453 |            65367 |                48086 |                9 |                14822 |
|      19 |              57493 |                  99497 |              64071 |                 101987 |             45072 |                 78841 |            45678 |                93102 |                5 |                31426 |
|      20 |              66889 |                  63099 |              76180 |                  80019 |             57701 |                 80178 |            55622 |                76672 |                5 |                23817 |
|      21 |              46352 |                  68196 |              64345 |                  62940 |             59715 |                 58732 |            65955 |                54486 |                9 |                22553 |
|      22 |              29340 |                  62493 |              64866 |                  55347 |             56595 |                 72289 |            42591 |                77540 |               23 |                12608 |
|      23 |               9410 |                  42100 |              36577 |                  59545 |             49139 |                 57598 |            41143 |                58814 |               42 |                20173 |
|      24 |              14505 |                  45671 |              39155 |                  50112 |             44268 |                 64276 |            43298 |                60670 |               50 |                18115 |
|      25 |               9764 |                  26106 |              35456 |                  22864 |             37196 |                 39178 |            41546 |                44890 |               55 |                22328 |
|      26 |              10967 |                  48959 |              39576 |                  48594 |             39523 |                 44205 |            34502 |                47654 |               32 |                12175 |
|      27 |               3282 |                  64444 |              22437 |                  68794 |             21439 |                 46936 |            17695 |                49146 |               46 |                26470 |
|      28 |               1195 |                  61729 |              25026 |                  64220 |             28978 |                 43720 |            23366 |                47244 |               29 |                13837 |
|      29 |                340 |                  32607 |              33863 |                  37521 |             24092 |                 28049 |            20873 |                39855 |               15 |                12570 |
|      30 |                237 |                  12328 |              28465 |                  20316 |             26777 |                 26135 |            25961 |                32858 |               10 |                12410 |
|      31 |                514 |                  41776 |              39541 |                  39582 |             34861 |                 45592 |            44717 |                50539 |               57 |                19530 |
|      32 |                776 |                  25311 |              26603 |                  24428 |             23786 |                 33020 |            24782 |                41281 |               36 |                11426 |
|      33 |                360 |                  22395 |              23471 |                  21872 |             22594 |                 23056 |            22207 |                25640 |               55 |                13355 |
|      34 |                185 |                  26993 |              19489 |                  35440 |             22856 |                 30467 |            23160 |                37343 |               50 |                10630 |
|      35 |                 60 |                  15809 |              15032 |                  19121 |             17928 |                 20255 |            21590 |                24226 |              238 |                11694 |
|      36 |                 54 |                  24907 |              20652 |                  24010 |             29789 |                 35443 |            26365 |                38986 |               34 |                13997 |
|      37 |                 37 |                  20604 |              13679 |                  21761 |             20268 |                 29988 |            19157 |                29105 |               43 |                15367 |
|      38 |                 41 |                  18938 |              17690 |                  14390 |             18677 |                 35443 |            20265 |                43446 |               36 |                23394 |
|      39 |                158 |                   8497 |              20629 |                   9602 |             24868 |                 39241 |            25499 |                39247 |               87 |                15424 |
|      40 |                821 |                  21665 |              19818 |                  23642 |             24023 |                 53870 |            28168 |                33041 |               75 |                12301 |
|      41 |                 42 |                   5407 |              15394 |                   8338 |             21193 |                 38517 |            32311 |                36408 |               54 |                11079 |
|      42 |                 91 |                  10840 |               7010 |                  11260 |              8062 |                 11746 |             8617 |                16672 |               46 |                26022 |
|      43 |               8629 |                    217 |              28482 |                   8742 |             21172 |                 52042 |            31937 |                44165 |               44 |                 1380 |
|      44 |              11820 |                    169 |              23121 |                  12294 |             45465 |                 42475 |            45185 |                63082 |              340 |                 1252 |
|      45 |              21653 |                    534 |              24997 |                  14755 |             38148 |                 54509 |            56246 |                93630 |             1133 |                  974 |
|      46 |              39738 |                   2017 |              12883 |                  17087 |             37327 |                 49741 |            44671 |                42504 |            10329 |                  221 |

## Reads that name a word of the English reasoning (no guessed meanings)

`topic` = the 55 content words of the source prompt and reasoning; `control` = 55 content words of an unrelated passage about bread. A word matches a display token that is the word, its plural or its singular, in any case. For each coined content word (site `at`) we take the best-ranked listed word in its read. A hit is a best rank of 20 or better.
SHOULD: if the reader takes the sentence as a statement about the reasoning, `gaberil_ctx` has more topic hits than `permuted_ctx` (same context, the words moved) and than `gaberil_bare` (no context), and more topic hits than control hits. ELSE topic words are just primed everywhere after the reasoning.

| lens   | band   | prompt        |   words |   topic: hits |   control: hits |   topic: median best rank |   control: median best rank |
|:-------|:-------|:--------------|--------:|--------------:|----------------:|--------------------------:|----------------------------:|
| logit  | mid    | gaberil_ctx   |      18 |             0 |               0 |                       815 |                         565 |
| logit  | mid    | gaberil_told  |      18 |             0 |               0 |                       930 |                        1358 |
| logit  | mid    | gaberil_bare  |      18 |             0 |               0 |                      1117 |                        1066 |
| logit  | mid    | permuted_ctx  |      18 |             0 |               0 |                       314 |                         686 |
| logit  | mid    | glossary_full |      18 |             1 |               1 |                       706 |                         816 |
| logit  | late   | gaberil_ctx   |      18 |             1 |               0 |                       477 |                         856 |
| logit  | late   | gaberil_told  |      18 |             0 |               0 |                       412 |                         646 |
| logit  | late   | gaberil_bare  |      18 |             0 |               1 |                       303 |                         367 |
| logit  | late   | permuted_ctx  |      18 |             1 |               0 |                       878 |                         646 |
| logit  | late   | glossary_full |      18 |             3 |               0 |                       475 |                         918 |
| J++    | mid    | gaberil_ctx   |      18 |             0 |               0 |                      8553 |                        1563 |
| J++    | mid    | gaberil_told  |      18 |             0 |               0 |                      8624 |                        1437 |
| J++    | mid    | gaberil_bare  |      18 |             0 |               0 |                      7337 |                        1773 |
| J++    | mid    | permuted_ctx  |      18 |             0 |               0 |                      6145 |                        1546 |
| J++    | mid    | glossary_full |      18 |             0 |               0 |                      3225 |                        1005 |
| J++    | late   | gaberil_ctx   |      18 |             0 |               0 |                      4907 |                        1012 |
| J++    | late   | gaberil_told  |      18 |             0 |               0 |                      3404 |                        1127 |
| J++    | late   | gaberil_bare  |      18 |             0 |               1 |                      3542 |                         758 |
| J++    | late   | permuted_ctx  |      18 |             0 |               0 |                      2943 |                        1284 |
| J++    | late   | glossary_full |      18 |             6 |               0 |                       186 |                         327 |

### The topic hits: word → token read (rank)

- J++, mid, gaberil_ctx: none
- J++, mid, gaberil_told: none
- J++, mid, gaberil_bare: none
- J++, mid, permuted_ctx: none
- J++, late, gaberil_ctx: none
- J++, late, gaberil_told: none
- J++, late, gaberil_bare: none
- J++, late, permuted_ctx: none

## Does a read follow the word or its slot?

Cosine between the z-score reads of two positions (site `at`), mean over pairs. permuted_ctx has the same slots as gaberil_ctx with the coined content words moved around.
Caveat: the same word ends in the same token, so `same word, other slot` is high at early depth for that reason alone.

| lens   | band   |   same word, other slot |   other word, same slot |   other word, other slot |   same word and slot, context removed |
|:-------|:-------|------------------------:|------------------------:|-------------------------:|--------------------------------------:|
| logit  | early  |                    0.91 |                    0.13 |                     0.13 |                                  0.94 |
| logit  | mid    |                    0.85 |                    0.17 |                     0.17 |                                  0.89 |
| logit  | late   |                    0.72 |                    0.39 |                     0.29 |                                  0.72 |
| J++    | early  |                    0.96 |                    0.17 |                     0.14 |                                  0.98 |
| J++    | mid    |                    0.94 |                    0.16 |                     0.15 |                                  0.96 |
| J++    | late   |                    0.88 |                    0.50 |                     0.42 |                                  0.90 |

## Summary: median rank of a coined content word's meaning, mid band

| lens   | prompt                         |   at: own |   at: others | at: own<others   |   before: own |   before: others | before: own<others   |
|:-------|:-------------------------------|----------:|-------------:|:-----------------|--------------:|-----------------:|:---------------------|
| logit  | glossary_full                  |      5441 |        36484 | 11/16            |         31470 |            36728 | 11/16                |
| logit  | glossary_shuffled              |      3720 |        42653 | 17/17            |         54727 |            38382 | 7/17                 |
| logit  | glossary_half (held-out words) |     50813 |        38903 | 4/16             |         35826 |            46613 | 12/16                |
| logit  | gaberil_told                   |     49420 |        39371 | 5/15             |         38762 |            41587 | 7/15                 |
| logit  | gaberil_ctx                    |     61898 |        34363 | 5/15             |         40358 |            34363 | 6/15                 |
| logit  | gaberil_bare                   |     58039 |        29547 | 4/15             |         45567 |            28067 | 7/14                 |
| logit  | permuted_ctx                   |     49233 |        28333 | 4/16             |         19198 |            25172 | 8/16                 |
| logit  | english_ctx                    |      1728 |        37394 | 22/26            |         15161 |            29888 | 14/26                |
| J++    | glossary_full                  |     12662 |        40669 | 14/16            |         49023 |            40413 | 6/16                 |
| J++    | glossary_shuffled              |     13369 |        40131 | 16/17            |         61739 |            39547 | 6/17                 |
| J++    | glossary_half (held-out words) |     51687 |        54332 | 9/16             |         55340 |            51205 | 8/16                 |
| J++    | gaberil_told                   |     43347 |        57996 | 8/15             |         56393 |            57996 | 8/15                 |
| J++    | gaberil_ctx                    |     40807 |        56102 | 10/15            |         58321 |            53089 | 7/15                 |
| J++    | gaberil_bare                   |     44720 |        59410 | 9/15             |         57535 |            61299 | 7/14                 |
| J++    | permuted_ctx                   |     37906 |        52594 | 10/16            |         71342 |            50428 | 5/16                 |
| J++    | english_ctx                    |         5 |        36124 | 22/26            |         25807 |            37170 | 17/26                |

run.md: /__modal/volumes/vo-WN4CkacgipJhcU3cLw4eDd/20261210T033303Z_02_lens_readout_0434b6/20261210T033340_02_lens_readout_Qwen3.5-122B-A10B/run.md
reads: /__modal/volumes/vo-WN4CkacgipJhcU3cLw4eDd/20261210T033303Z_02_lens_readout_0434b6/20261210T033340_02_lens_readout_Qwen3.5-122B-A10B/reads.jsonl
total 353s
