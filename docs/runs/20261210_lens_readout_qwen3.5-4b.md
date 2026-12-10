# Lens readout of the Gaberil sentence: Qwen/Qwen3.5-4B

why: why: can published lenses on Qwen3.5-4B name the meaning of the coined Gaberil words, and do J, J++ and R agree; resolve: gloss rank at own word far below other slots = word carries meaning to this reader, alike = only context does

- model Qwen/Qwen3.5-4B, 32 blocks, width 2560, raw text (no chat template); lenses ['logit', 'J', 'J++', 'R-bubskee', 'R', 'S']
- a read is the top tokens by z-score: each token's score minus its mean over all positions of this run, divided by its spread. Only tokens that are whole letters or digits are shown.
- bands pool the z-scores over layers by depth: {'early': (0.1, 0.35), 'mid': (0.35, 0.65), 'late': (0.65, 0.9)}

- gaberil_bare: 51 tokens; sentence: D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- gaberil_ctx: 252 tokens; sentence: D|ob|ari| hu| p|uko| vah| vu| kob|ala| t|eli| suk| tu| dar|ak|una| lo| soc|a|:| hu| tel|ag|aze| hu| val|ure| na| F| m|oku| hu| sad|ix|i| lax|a|,| ro| hu| kob|ala| lax|a| na| ji| p|uko| e| cin
- permuted_ctx: 253 tokens; sentence: 

|s|uk| hu| dar|ak|una| soc|a| vu| tel|ag|aze| val|ure| m|oku| tu| sad|ix|i| lo| lax|a|:| hu| ji| hu| cin| na| F| Dob|ari| hu| p|uko| vah|,| ro| hu| tel|ag|aze| vah| na| kob|ala| dar|ak|una| e| t|eli
- english_ctx: 233 tokens; sentence: .|

|Consider| the| count| that| the| gr|ader| will| return|:| the| program| samples| the| values| of| F| on| the| fixed| grid|,| so| on| the| gr|ader| grid| the| count| is| five

390 positions kept (235 of them English text for the lens checks); display vocabulary 217519 tokens; 6s

## Check: do the lenses work on English text here?

SHOULD: at mid depth the J, J++ and R lenses agree with the model's own next token more often than the logit lens, and all rise toward 100% at the last blocks. ELSE the maps are read at the wrong block.
SHOULD: the S lens names the current input token at the first blocks (top-1 well above 50%), falling with depth. ELSE the S read is wired wrong.

Forward lenses: share of English positions where the lens's top token is the model's own next-token choice.

|   block |   logit |   J |   J++ |   R-bubskee |   R |
|--------:|--------:|----:|------:|------------:|----:|
|       0 |      0% |  0% |    5% |          0% |  4% |
|       1 |      0% |  0% |    0% |          0% |  5% |
|       2 |      0% |  1% |    0% |          1% |  5% |
|       3 |      0% |  1% |    1% |          2% |  8% |
|       7 |      2% |  2% |    1% |          8% | 11% |
|      11 |      1% |  4% |    4% |          6% | 10% |
|      15 |      1% |  6% |    4% |          9% | 10% |
|      19 |      3% | 18% |    9% |         14% | 16% |
|      23 |      9% | 19% |   20% |         19% | 20% |
|      27 |     31% | 33% |   31% |         34% | 37% |
|      30 |     53% | 60% |   60% |         60% | 53% |

Forward lenses: KL(model's next-token distribution ‖ lens), nats, lower is closer.

|   block |   logit |     J |   J++ |   R-bubskee |    R |
|--------:|--------:|------:|------:|------------:|-----:|
|       0 |   13.03 | 10.00 |  9.13 |        9.84 | 7.24 |
|       1 |    9.63 | 12.09 |  9.02 |       10.18 | 6.88 |
|       2 |   10.48 |  9.73 |  7.38 |        8.03 | 6.55 |
|       3 |    8.84 |  9.21 |  7.05 |        8.80 | 6.23 |
|       7 |    8.85 |  7.97 |  7.89 |        6.49 | 5.39 |
|      11 |    8.85 |  7.35 |  5.49 |        5.73 | 5.41 |
|      15 |    8.89 |  5.37 |  4.94 |        4.61 | 5.44 |
|      19 |    8.48 |  4.58 |  4.64 |        3.32 | 4.51 |
|      23 |    6.51 |  4.67 |  3.63 |        3.49 | 3.49 |
|      27 |    4.49 |  4.29 |  4.02 |        3.37 | 3.18 |
|      30 |    1.43 |  1.10 |  1.03 |        1.09 | 1.43 |

S lens: share of English positions where the current input token is its top-1 / in its top-10 (whole vocabulary, raw scores).

|   block |   top-1 |   top-10 |
|--------:|--------:|---------:|
|       0 |     94% |     100% |
|       1 |     94% |     100% |
|       2 |     89% |      98% |
|       3 |     80% |      98% |
|       7 |     57% |      83% |
|      11 |     48% |      79% |
|      15 |     41% |      78% |
|      19 |     43% |      80% |
|      23 |     35% |      74% |
|      27 |     23% |      58% |
|      30 |     28% |      54% |

## Reads at the last token of each word


### gaberil_bare, logit lens

| word     | early                                             | mid                                                 | late                                         |
|:---------|:--------------------------------------------------|:----------------------------------------------------|:---------------------------------------------|
| Dobari   | 備, ειδ, rz, 天干, 了幾, where                         | malas, grupa, wooden, coach, Mic, dobry             | efek, grupa, January, federal, dobra, На     |
| hu       | Weiss, Rwanda, 제공, Si, Prof, قدر                  | Gain, gain, 못할, gains, 못하고, gain                    | wendung, О, З, weisen, Geneva, mõ            |
| puko     | 内有, cocaine, Guz, Buchanan, лидера, Kok           | ovenant, 医生建议, nowledge, 内有, 时令, 等不良                | nowledge, Пер, 了一张, achment, aching, عمر     |
| vah      | s, si, ogany, od, saf, glimpse                    | rms, s, ray, phys, ga, พา                           | s, v, ana, V, h, f                           |
| vu       | เกาะ, Freeman, 砾, migrate, dating, 大写             | ORIGINAL, 拿下, 媚, FU, elekt, neu                     | V, 我们, Vu, 你, 我, С                           |
| kobala   | memenuhi, fruition, кус, WC, 天星, PCI              | 空隙, Securities, 青春的, unt, Ideal, Responsive         | ugh, е, 邢, 年纪, 直角, outlined                  |
| teli     | banking, Banking, 银行业, 坚硬, 孕妈, India              | 것이라는, Fem, FILE, 谣言, هوا, jewellery                 | Mumbai, actory, Hyderabad, 通知, Delhi, 金属     |
| suk      | garis, pressor, Suk, daddy, 이르, Kloster           | 攻打, garis, 套, enjoyment, CLU, 济南                    | 黄, Suk, nano, venir, Raj, cession            |
| tu       | начинающих, qe, Diag, 가요, WARDS, 不二               | 延展, 가요, elekt, 트, 함께, チュ                            | Delhi, шения, India, 飞鸟, lateral, ク          |
| darakuna | hardwood, iglich, possibly, 不胜数, 为难, 够            | 不胜数, 颜色, 整齐, que, 鲜艳, possibly                      | 绍, irement, frican, solchen, Kw, structures  |
| lo       | Lo, SUP, Cogn, Pause, 停顿, LO                      | Angeles, 사무, arks, HV, ыми, save                    | oped, lắng, el, CALL, Angeles, kéo           |
| soca     | пособ, Man, 为什么说, До, До, uplift                  | 勤務, 轿, ols, 明了, Man, 永乐                             | Paris, frican, Spanish, German, fe, 贵阳       |
| hu       | 뿐만, จ, Hr, đeo, Zot, 南区                           | sequent, ce, Sah, 哉, Ce, 平安                         | wach, П, פ, П, Priority, প                   |
| telagaze | orgetown, Frau, cca, 方向, aze, فقد                 | MM, area, upt, MB, ige, es                          | дин, mạnh, Washington, WS, 火辣, ис            |
| hu       | чиной, nij, 逛, Fram, hn, 年级                       | 戚, Vish, noon, 拿, sequent, ambi                     | тором, 灵的, 经络, الك, awei, omio               |
| valure   | value, 值, 值的, values, Value, 的值                   | importance, indicative, password, 価, expressed, iod | ye, 高的, i, 大小, вым, 높                        |
| na       | stronie, 建构, 星标, κτη, pewno, preuves              | 租金, 在玩, 羁, qp, すごく, pristine                        | utilus, いう, resh, ught, ive, ucle            |
| F        | GB, cản, 接轨, 都城, iera, Cant                       | 估, 区位, DR, FC, 动漫, enemies                          | 형성, financial, capital, bank, 基金, Islamic    |
| moku     | Arrest, 貂, χρήση, جلسات, 黑暗, residence            | Pou, χρήση, Barr, Bass, Da, 下列                      | Br, Mb, MB, Carthy, Br, Men                  |
| hu       | nij, Irving, narrator, 所见, кормления, 年级          | 또한, 自由自在, Daun, Incl, 젠, 참                          | Phil, كل, 各方面的, الك, П, Companies            |
| sadixi   | ethyl, xước, и, Managing, الت, urious             | utive, 万的, типо, なぜ, empre, wore                    | empre, yan, humanitarian, ye, Sheldon, 雅的    |
| laxa     | few, hood, orted, 笑, wear, Supreme                | gut, onneur, oding, 边的, 扑鼻, ellaneous               | Haus, ordinary, ibility, ющий, uman, HIV     |
| ro       | なぜ, โร, kons, 后者, yx, CONS                        | er, o, 万象, old, e, ab                               | 起来, er, bol, e, 万象, o                        |
| hu       | Connected, 뮤지, Zot, normale, Captain, предложения | 在校, Param, 更方便, thành, 里克, darker                   | 补偿, Mag, كل, sakit, الك, percent             |
| kobala   | reminder, 经济建设, conn, нен, ugn, 対象                | sesuatu, aérea, kembali, ransom, 和应用, reminder      | testimonial, 的那, sesuatu, тар, 테, tender     |
| laxa     | famosa, orted, Tibetan, täglich, 相机, 扁            | követ, подверга, sponsor, hối, emit, learner        | 也很大, 替补, sponsor, 每股, uman, creating         |
| na       | stronie, edicine, aveur, رار, bargaining, мами    | ظر, хозя, eniendo, forefront, 晓得, dealers           | Fiber, Ф, percentage, investig, resh, utilus |
| ji       | まん, ourney, selben, Asking, 南北朝, Foram            | usalem, Sean, fib, ero, law, fig                    | African, жение, const, j, malaria, usalem    |
| puko     | WEEK, وأم, 积攒, Days, lasciando, 第一百三              | удли, zeug, carn, ARN, открытие, 和家庭                | vase, zeug, mire, Stars, VOC, 七百             |
| e        | CODE, Print, предназначен, 医院的, następnie, POL    | sil, amp, op, cid, Pill, предназначен               | levation, glise, Pan, ureka, cart, 隙         |
| cin      | inum, andre, spre, CEPT, 呐, 小数                    | inum, in, Gy, icles, lig, gun                       | 孔子, بذ, ematics, уть, 据, paved               |

### gaberil_bare, J lens

| word     | early                                            | mid                                                      | late                                               |
|:---------|:-------------------------------------------------|:---------------------------------------------------------|:---------------------------------------------------|
| Dobari   | Bari, Peri, Sari, Cari, Filho, Barbosa           | Wooden, Tree, Manor, Usta, Bari, 桥头                      | Municip, Manor, Municipal, Township, Bros, Airport |
| hu       | bu, awk, thu, bh, Hu, Bu                         | Mu, Mur, Mb, client, ften, WhatsApp                      | Hu, Mu, wu, Ku, hu, awei                           |
| puko     | flask, raspberry, scooter, víde, jango, Champ    | raspberry, flask, dildo, 驼, virus, viagra                | Kho, kwa, Uganda, lige, Kenya, iko                 |
| vah      | vah, birra, amah, annah, mbH, Pah                | vah, vah, Pah, 妳, Mah, Maharashtra                       | vah, Mah, Maharashtra, Pune, vah, mh               |
| vu       | Vu, Vu, vu, XU, 冇, vu                            | Vu, Vu, vu, uu, XU, vw                                   | Vu, Vu, vw, VV, vv, vn                             |
| kobala   | 쉽지, Sala, Compra, Kota, kebakaran, stal          | Furniture, Colombo, Sala, beant, soutenir, Museu         | Krishna, Sri, Nepal, india, Colombo, pakistan      |
| teli     | atinum, Conti, wiring, oli, 金价, 绒                | copper, Stainless, solder, stainless, Metals, Copper     | aluminium, Delhi, copper, Mumbai, metal, chrome    |
| suk      | СТ, powdered, diamankan, 花粉, 溜, maq              | Sugar, اللهم, iei, 阿胶, instal, tingham                   | Suk, Suc, suk, Sugar, okul, Suc                    |
| tu       | Tu, TU, tu, Ту, Tu, Thu                          | Tu, lease, Btn, tu, tu, Tu                               | Tu, Delhi, Tu, tu, Ту, tu                          |
| darakuna | Abdul, solchen, Guinea, Muham, Nigeria, Pena     | Guinea, Nigeria, Muham, Abdul, Nairobi, Tanzania         | Niger, Guinea, Nairobi, Nigeria, Kenya, Banj       |
| lo       | ffset, โซ, ld, seria, LO, 狮子                     | 穆, 狮子, ld, 按摩, bars, u                                   | Lo, Lo, Lola, Lok, Angeles, Leone                  |
| soca     | Reco, đa, ofs, Ree, Ela, remo                    | Gree, Reco, 山西, Sevilla, Vicente, coca                   | Ghana, Trinidad, Sevilla, coca, Nigeria, Nicaragua |
| hu       | fh, hn, HU, ár, bolo, Kh                         | bolo, bh, mala, Kh, blouse, hh                           | Pu, Pu, Hu, pu, Hu, HU                             |
| telagaze | свети, 間の, 와는, طم, AZE, EventArgs                | Firenze, Zara, lique, 이션, spectacles, Zimbabwe           | Zimbabwe, Moz, kaz, haz, Tanz, az                  |
| hu       | HH, Thánh, Hu, HU, Chu, ホ                        | Garuda, mala, Muh, bh, Flame, embroidery                 | Hu, Hu, Pu, Zhu, HU, Hud                           |
| valure   | Вал, val, ві, UR, auc, ValueType                 | قيم, Value, investment, investasi, ві, قيمة              | vysok, Banque, high, magas, tinggi, hohe           |
| na       | ナ, 马拉, Cau, Para, Mumbai, Rau                    | ナ, Mumbai, Mohamed, Rai, Herkunft, คา                    | ナ, Na, NA, 张家, les, Na                             |
| F        | AF, BF, Fi, Perf, Af, Profit                     | Investment, Markets, Prices, Profit, Economic, Investors | IMF, Forex, Dollar, FB, FI, Investment             |
| moku     | мо, için, 현, үшін, û, Php                        | 쿠, utilização, Mushroom, Meu, î, için                    | Mou, Madeira, MU, Kenya, Mok, Mak                  |
| hu       | HU, HH, BUR, BU, Chu, Hu                         | pave, bh, awei, Dhabi, fh, mh                            | Pu, Hu, Zhu, HU, Hu, Lei                           |
| sadixi   | Zi, Ki, Adi, ri, Xi, Asi                         | Zi, Ponti, Adi, Beri, Ci, Asi                            | Na, African, Virgin, Henri, Dior, Trinidad         |
| laxa     | Ra, Kurdistan, ra, Ala, Ree, Ra                  | Ra, Ra, ra, Kurdistan, Kh, Isa                           | Haiti, Ha, HA, Ma, Na, La                          |
| ro       | ffset, vio, jo, RO, hair, genes                  | ffset, ea, eat, vine, vio, hair                          | RO, Ro, RO, ро, Ро, Ro                             |
| hu       | ホ, BUR, KH, fh, HH, OH                           | bh, offsetY, 건너, Bh, ホ, Hu                               | Pu, sab, sal, Hu, Mou, slu                         |
| kobala   | Compra, Sala, Tren, Compra, reunion, kész        | Compra, reunion, Santana, Furniture, Compra, техника     | dura, tim, Tub, tonic, Timber, Trinidad            |
| laxa     | Ree, Ra, Alam, Ra, طة, ra                        | Lift, Isa, lighter, She, koja, medicine                  | HA, Sugar, dura, juga, Ha, rhe                     |
| na       | ナ, Mau, Mona, Lau, Rau, Daly                     | Lebanese, Diego, Lana, Pau, Ama, ナ                       | Fi, Fe, FM, Fr, Fire, Na                           |
| ji       | jj, ji, Ji, 木制, jig, Hj                          | jj, 丶, ji, jl, bb, jt                                    | jj, Ji, jl, jt, jb, ji                             |
| puko     | Francois, víde, RYPTO, Hors, úk, Arte            | Francois, Julio, raspberry, Gong, aerop, rodzaju         | Vasco, vul, vaso, duro, vase, versatile            |
| e        | знать, ileen, предназначены, تمدة, eee, dedicate | ileen, Rangers, Ame, Spe, رابطه, 관계                      | ee, coli, european, oe, Santo, dure                |
| cin      | cin, herited, 大喝, CIN, GIN, Cin                  | cin, 大喝, Chirurg, Batista, CIN, Cin                      | cin, CIN, Cin, cin, cine, citron                   |

### gaberil_bare, J++ lens

| word     | early                                                   | mid                                                   | late                                    |
|:---------|:--------------------------------------------------------|:------------------------------------------------------|:----------------------------------------|
| Dobari   | Tim, Peri, Tree, Bari, дерево, опа                      | Tim, Tree, Peri, 木材, Carp, 小木                         | Bari, ć, Municip, Balk, Mari, Airport   |
| hu       | Nairobi, Uganda, 芒果, huma, 挂号, swiper                   | huma, client, imu, Uganda, Tanzania, Nairobi          | Hu, HU, wu, Hü, Hong, hú                |
| puko     | jango, nike, usco, eldo, viagra, vaso                   | PHONE, ulcer, jango, Kylie, Preto, 比丘                 | Pok, PKK, Kosovo, Pum, Kho, Preto       |
| vah      | vah, vah, Mah, abah, 马云, arah                           | vah, vah, Mah, abah, veh, Wah                         | vah, vah, VH, vh, Wah, Mah              |
| vu       | vu, Vu, llu, vu, Vu, VV                                 | vu, Vu, Vu, vu, Vuex, uu                              | Vu, Vu, vu, V, vu, VV                   |
| kobala   | kebakaran, 원하는, 之意, warmth, Sala, oportunidade          | 不孕, 원하는, Pala, 坚, Liga, lấp                           | Sri, Krishna, Bal, Mala, Bali, Colombo  |
| teli     | 铜, copper, alloy, métal, corrosion, 金价                  | alloy, corrosion, metals, copper, jewellery, metallic | Delhi, Tel, Phone, 金属, Tel, Mumbai      |
| suk      | suk, Suk, Sugar, اللهم, 溃疡, ucus                        | Suk, Suc, suk, Sugar, 溃疡, SKU                         | Suk, Suc, suk, Sugar, Suc, sukker       |
| tu       | Tu, 装備, tu, TU, TU, tu                                  | Tu, tu, TU, tu, Tu, チュ                                | Ту, Tu, Tu, TU, TU, Ту                  |
| darakuna | Guinea, Nigeria, UNA, 西双版纳, Ljava, 黑色素                  | Guinea, frican, Nigeria, 尼日, african, Jama            | Guinea, Kenya, Burk, Nigeria, Niger, Kw |
| lo       | 狮子, arlo, LM, 狮, LO, โซ                                 | LO, LM, 狮子, LM, ILO, Lo                               | Lo, Lo, ло, Ло, LO, LO                  |
| soca     | oca, coca, 社长, urna, Rica, coma                         | oca, coca, 社长, Sevilla, Spanish, Rican                | Rica, coca, Coy, frican, ña, Rican      |
| hu       | HU, hu, HU, bh, Hu, Hu                                  | HU, hu, Hu, Hindu, Hu, HU                             | Hu, Hu, HU, HU, pu, hu                  |
| telagaze | gaze, aze, Lowe, AZE, gez, Stokes                       | AZE, Gaz, aze, Zika, Zimbabwe, AZ                     | Gaz, Zimbabwe, AZ, Moz, zy, gaz         |
| hu       | HU, HU, bh, Gus, Hu, hn                                 | Hindu, HU, Hust, Hu, Hau, Hj                          | Hu, HU, HU, Hu, Hou, Hud                |
| valure   | value, Werte, setValue, currentValue, valueType, values | value, Value, 價值, valueType, 価, 价值的                   | ore, Valerie, Vare, ure, Val, Valor     |
| na       | ナ, Cau, Nai, Nou, Mona, nai                             | ナ, Na, Nai, 丽娜, นา, Nou                               | ナ, NA, Na, Na, Nau, NA                  |
| F        | BF, FB, FM, FI, GF, FF                                  | FF, FM, FI, BF, FB, Price                             | FI, Ｆ, FM, FD, FB, FG                   |
| moku     | Mô, okane, wak, 猴子, 星期一, 猕猴                             | Mô, Mak, Maluku, Mok, Marques, 澳门                     | Mou, Mô, Mok, Μ, Moz, Mak               |
| hu       | HU, HU, bh, hu, Hau, Gus                                | HU, HU, Hau, Hu, Hust, H                              | HU, Hou, Hu, HU, Hu, Hue                |
| sadixi   | Beri, chili, Xi, оти, Ponti, Monti                      | Xi, IDX, chili, Xi, Beri, xi                          | Si, di, Xi, SI, Fi, Yi                  |
| laxa     | ğa, alta, muda, ARA, tira, xa                           | Khal, Kh, amaan, xa, Vance, La                        | La, xa, LA, Khal, L, la                 |
| ro       | IRO, RIO, RR, rigues, hat, iro                          | IRO, RIO, Rib, RR, Ro, eiro                           | RO, RO, Ro, 罗, ROS, РО                  |
| hu       | bh, fh, hn, HU, gh, Nh                                  | bh, hn, H, HU, Nh, Hu                                 | Hou, HU, Hu, Hue, Hu, hu                |
| kobala   | venda, Sala, odega, Santana, Compra, reprendre          | Santana, Sala, Lula, Pel, Beirut, Mala                | dura, Ba, Mala, Wal, BB, terra          |
| laxa     | da, cra, mange, fille, tira, orta                       | dalla, ex, la, wear, medicine, wearing                | de, dura, La, L, Maria, LA              |
| na       | ナ, Naomi, nei, Mona, Cau, na                            | ナ, Na, Nissan, Ná, Naomi, Nou                         | NA, Na, Sodium, sodium, ナ, Naomi        |
| ji       | ji, JI, jl, Ji, jd, ji                                  | JI, ji, Ji, ジ, JC, jl                                 | Ji, JI, ji, J, JJ, ジ                    |
| puko     | antico, Eko, NIK, duro, Nico, ENDO                      | PDO, PON, Piper, Pio, puk, Julio                      | Poc, Vasco, duro, Rico, Pul, Poco       |
| e        | eee, וע, ileen, エ, ee, носить                           | エ, ee, EO, xE, וע, Ea                                 | EE, EE, Э, Ｅ, Е, E                      |
| cin      | cin, 大喝, cin, btnCancel, acin, CIN                      | cin, CI, CN, cin, CIN, Cin                            | Cin, cin, CIN, cin, cin, Cinema         |

### gaberil_bare, R-bubskee lens

| word     | early                                                | mid                                           | late                                   |
|:---------|:-----------------------------------------------------|:----------------------------------------------|:---------------------------------------|
| Dobari   | Tim, Peri, Tree, опа, Timo, Má                       | Tim, Má, Tree, hauptsächlich, cây, lidi       | ć, Novi, лекар, Bros, ți, Jar          |
| hu       | client, 芒果, awei, Hu, 马来西亚, Mb                       | client, clients, 芒果, Mu, برا, Mur             | Hu, HU, wu, Mu, awei, wendung          |
| puko     | jango, ENDO, NIK, viagra, dosa, denuncia             | PHONE, ulcer, hương, Nga, 电话, 蓝牙              | kwa, cele, iko, kok, Kush, kele        |
| vah      | vah, 马云, vah, saf, inah, ullo                        | vah, vah, 马云, Mah, mh, ullo                   | vah, rh, Mah, vah, mh, Zah             |
| vu       | vu, Vu, 抖音, vu, llu, VV                              | Vu, vu, uu, Bu, 抖音, Vu                        | Vu, Vu, VV, Bu, vu, vu                 |
| kobala   | 之意, copa, 适应症, mı, Sala, mãn                         | 答应, satisfa, 撑, Sri, 适, 邢                     | Sri, Krishna, mı, Sikh, Gh, Nepal      |
| teli     | 金属, WOOD, 铜, métal, chrome, oli                      | 金属, 镍, alloy, 铜, chrome, corrosion            | 金属, Delhi, Nadu, Phone, besi, india    |
| suk      | 多巴, jardin, awe, 约会, uyu, akad                       | jardin, tingham, akad, hương, Suc, parfum     | Suk, Suc, suk, anye, okul, Sugar       |
| tu       | Tu, tu, TU, TU, veik, usize                          | Tu, lease, tu, tu, 马, 水                       | Tu, Delhi, Tu, Ту, tu, TU              |
| darakuna | Abdul, solchen, Musa, 纷纷, melan, spojen              | 尼日, 皮肤, Abdul, frican, Niger, Guinea          | Guinea, Niger, kola, Mali, Kw, Burk    |
| lo       | 狮子, โซ, ld, ль, 狮, lg                                | 狮子, 穆, ld, 最, 伊, 狮                            | Lo, ло, Lo, Loans, Lola, 洛             |
| soca     | cra, oca, rc, Reco, đa, Rica                         | oca, 山西, Vicente, Rican, Spanish, cra         | Ghana, frican, Rica, Lola, coca, ña    |
| hu       | HU, hh, HU, fh, bito, Binnen                         | bolo, hh, Binnen, malé, bh, blouse            | HU, Hu, Pu, Hu, pu, Pu                 |
| telagaze | обе, 李志, imbabwe, ZE, AZ, agal                       | haute, Zika, 邹, lique, mạnh, Gaz              | Moz, Maz, Zimbabwe, Gaz, zy, Az        |
| hu       | HU, Hu, ホ, Hud, HU, HH                               | Binnen, Hud, Hindu, Hj, عو, Hu                | HU, Hu, Hu, Zhu, pru, HU               |
| valure   | setValue, ValueType, values, value, valueType, Value | 一级, Classe, investire, Value, economic, value | high, tinggi, vysok, hohe, de, conomic |
| na       | ナ, συ, Nai, umann, mina, Mara                        | ナ, 货币, 袁, mina, Ma, Habib                     | ナ, NA, Na, Nav, spont, Les             |
| F        | FI, FM, AF, FE, FF, FB                               | FM, Markets, FI, Price, Economic, FF          | FI, FD, FB, FB, FG, FM                 |
| moku     | 猴子, okane, kwa, περί, длительный, 盛行                 | në, kwa, Brésil, MON, deur, χρήση             | Mb, Mou, MU, OU, Mak, Mok              |
| hu       | HU, HU, Hu, HH, hh, ホ                                | mili, Hu, HU, pave, malé, awei                | HU, Hu, Zhu, Hu, PH, POWER             |
| sadixi   | ci, Xi, Si, Monti, hi, ri                            | chili, ci, Cali, Si, Ci, Chili                | SI, Si, ci, Fi, Ti, Pi                 |
| laxa     | ra, gra, y, cra, ta, Ala                             | Ma, Kh, Ra, Khal, Khan, Ras                   | Ha, LA, La, Sara, Ma, HA               |
| ro       | ро, vio, hat, RIO, 射频, rb                            | hat, ez, Rib, eat, ea, vine                   | RO, Ro, RO, ро, โร, IRO                |
| hu       | fh, ホ, HU, Nh, Hu, hn                                | hn, Nh, awei, ホ, pu, hh                       | HU, Mou, dama, sab, Hu, Zhu            |
| kobala   | acara, Compra, Sala, Compra, pecia, LOS              | Compra, regain, Kil, equip, trava, Mate       | dura, Tub, Tim, TB, Timber, TV         |
| laxa     | cra, byla, till, Ra, orta, Ta                        | medicine, ラ, Tinggi, và, Beide, Maria         | dura, SA, M, SS, HA, CD                |
| na       | ナ, Mona, συ, Na, Mara, 百川                            | ナ, Pas, Na, Uri, Diego, Rai                   | Fi, Fiber, Fr, Vol, Na, Fe             |
| ji       | jj, jl, ji, Ji, jp, jb                               | jj, ji, jl, 丶, ジ, Ji                          | Ji, ji, jj, JI, jl, jy                 |
| puko     | ENDO, Eko, antico, dildo, 네시아, Coc                   | Rosso, nike, mue, Eduardo, Pio, duro          | vaso, vase, duro, Venda, Vod, Rico     |
| e        | ee, ileen, eee, エ, Direzione, носить                 | ileen, irmão, ee, ELS, urope, エ               | ee, oe, vironment, ileen, EB, EB       |
| cin      | ucle, 大喝, cn, CI, herited, GIN                       | CI, 大喝, CN, ucle, 包皮, GIN                     | cin, CIN, Cin, cin, Kin, citron        |

### gaberil_bare, R lens

| word     | early                                         | mid                                             | late                                           |
|:---------|:----------------------------------------------|:------------------------------------------------|:-----------------------------------------------|
| Dobari   | Tim, constructions, hàm, Trend, sensual, 湖南卫视 | Tim, М, Nen, Д, Timber, 金牌                      | efek, 木, лекар, thuốc, На, 全新                  |
| hu       | لك, 第, 懒惰, 圆, anga, 露                         | لك, Bond, що, Sheikh, ارد, 第                    | wendung, Sheikh, З, 上司, muitas, Пра            |
| puko     | đảng, OUNTRY, 举世, clinical, ტ, ettle          | OUNTRY, adorn, 举世, 直径, mengangkat, nowledge     | nowledge, achment, cele, 了一张, aching, Styles   |
| vah      | Č, 马云, saf, recognised, sulph, 可惜的是           | Č, s, к, условиях, sul, rl                      | s, Mah, rt, v, lg, h                           |
| vu       | 媚, 凡, BU, 抖音, 刃, П                            | 媚, Bu, 刃, ocurre, Vu, Так                       | Vu, V, 我们, 你, С, Braun                         |
| kobala   | Jenkins, unexpected, 西安, cup, Holt, Similar   | 空隙, cup, memenuhi, excell, Nob, 邢               | 邢, ugh, 吗, 印度, MRI, Sri                        |
| teli     | WOOD, chrome, Kov, 金价, آخر, PVC               | corrosion, gold, metallic, 镍, copper, 金属        | 金属, actory, Hyderabad, Delhi, Mumbai, metallic |
| suk      | Suk, 而至, grass, rites, ulative, CEEDED        | 套, Suk, grass, 搭配, ţ, 吏                         | Suk, cession, suk, dh, 黄, Raj                  |
| tu       | Bild, veik, festive, Neem, inaires, يتمكن     | etra, qe, 가요, ceptor, αξιο, 就像                  | Delhi, 飞鸟, Tu, шения, Mast, 印度                 |
| darakuna | solchen, solche, 다, spojen, 我行, Abdul         | adorn, 다, 色彩, solche, 颜色, solchen               | 绍, frican, Kw, structures, irement, 乌兰         |
| lo       | โซ, LD, Angeles, 行事, HV, формирования         | Angeles, LD, Mé, 宋, л, HV                       | oped, Lo, Angeles, kéo, eb, LO                 |
| soca     | afc, Vance, 群落, flip, clr, undler             | Man, 了一张, 了一条, 永乐, 轿, 明了                        | frican, dign, Grande, Ghana, viral, cl         |
| hu       | aines, 머니, precedented, Sah, sab, Fe          | Sah, ce, gener, sequent, 哉, 平安                  | П, П, פ, pioneer, Zhu, pr                      |
| telagaze | mạnh, 圣, longue, 前夕, Proceed, 粗               | mạnh, 美丽的, ffect, 姬, 主席, ND                     | mạnh, ffect, 物业, дин, 火辣, conomic              |
| hu       | penas, aines, rayon, Fe, ahaha, hn            | 자연, عكس, цом, 电视, Param, Nil                    | Zhu, П, тором, toma, lup, pioneer              |
| valure   | asure, UR, values, 一级, value, Importance      | high, 一级, asure, 高达, importance, 高的             | high, 高的, ye, asa, tinggi, asure               |
| na       | 出口, uyễn, utilus, 启动, 规格, umann               | respect, 启动, 租金, ft, 出口, ucle                   | ught, Les, resh, ucle, spont, いう               |
| F        | FI, acerc, BO, FB, 估, menangkap               | 估, BO, PR, 关联, FC, carga                        | Fon, capital, Ф, 형성, Ф, 基金                     |
| moku     | Pou, χρήση, лировать, ارنة, 汁, หลาย           | Pou, χρήση, 위한, 南非, หลาย, 汁                     | Mb, thur, Men, Br, マ, Pou                      |
| hu       | HA, rayon, ahaha, aines, penas, Fe            | عكس, Param, HA, 卢, ткани, angkan                | П, Zhu, Power, 功率, Zu, 各方面的                    |
| sadixi   | Bo, попадания, Fernando, 总额的, ône, ethyl      | utive, 莫过于, dental, الر, 等都是, 好多                | yan, humanitarian, empre, utive, ye, andise    |
| laxa     | типо, orte, Tibetan, Boost, 拽, boost          | 了一张, orbit, boost, Boost, 都是因为, типо            | ющий, Haus, ordinary, ющие, طة, uman           |
| ro       | 北面, hib, oke, hat, mel, hr                    | ez, ад, oz, ff, Р, yx                           | RO, Ro, ro, Ros, ロ, RO                         |
| hu       | Santos, Param, menyebabkan, 集中的, Jarvis, hn   | ذاء, Roy, Param, 整形, عكس, ullets                | sakit, lao, телефон, 补偿, mana, percent         |
| kobala   | sesuatu, Бу, 正大, reminder, Jenkins, 李建        | sesuatu, کن, Дина, Бу, ransom, compl            | testimonial, Tito, 的那, sesuatu, Tir, tissue    |
| laxa     | Tibetan, 多种形式, Italiana, orte, orta, formen   | 也很大, medicine, controls, amaan, medicine, begge | 也很大, 替补, sponsor, Romeo, frican, 也是很           |
| na       | 规格, uyễn, utilus, 出口, 发起, dif                 | forefront, 识, 索取, 规格, 晓得, 预防                    | Fi, Fiber, Ф, ught, Fr, 电压                     |
| ji       | ackson, awali, 采收, fib, ҳ, vit                | elder, fib, И, j, const, awali                  | j, malaria, const, жение, casi, African        |
| puko     | antico, Jak, iseaux, đảng, ไน, 第一书记           | 七百, EDURE, 耐用, 吸食, 範圍, 第一书记                     | vase, Stars, watt, levision, VOC, Rico         |
| e        | toda, 批准, Em, ileen, ither, kako              | ither, eprom, сп, Port, EB, ileen               | levation, eprom, jection, 舱, gress, ileen      |
| cin      | ucle, 广告, herited, ε, uña, 澈                  | ucle, 广告, melan, ε, CI, 部位                      | cin, kin, ning, ematics, уть, ematic           |

### gaberil_bare, S lens

| word     | early                                          | mid                                            | late                                           |
|:---------|:-----------------------------------------------|:-----------------------------------------------|:-----------------------------------------------|
| Dobari   | adari, 北京市朝阳区, belangrij, 대상, bättre, зли      | Audio, dobry, Bulgarian, doby, bättre, adari   | Audio, Mari, parish, Maria, Pari, adari        |
| hu       | 祖父, huma, Rwanda, BUF, 条形, жду                 | Hanna, ハン, Hum, hw, LLU, meur                  | hubiera, Hum, Hum, Hü, Hanna, ハン               |
| puko     | Public, uko, cooker, keduanya, urio, Verkäufer | πέ, льского, میک, PHONE, merak, 頬              | poko, Нико, piccolo, 物业公司, Pk, puck            |
| vah      | vah, vah, abah, şah, arah, Mah                 | vah, vah, Mah, şah, Veh, Maharashtra           | vah, vah, Maharashtra, sph, Mah, واح           |
| vu       | vu, Vu, Vu, vyu, vu, puasa                     | Vu, Vu, vu, 煲, vu, Vụ                          | Vu, Vu, vu, Vy, Vuex, vu                       |
| kobala   | емость, 落實, 回落, лизация, 全面贯彻落实, topLeft       | 率达到, facilement, كامل, роли, Escola, opal      | Mala, idéal, کالا, Sala, баланса, роли         |
| teli     | 金价, Pelle, rekli, pelle, 科技企业, tél             | jewellery, 金价, Deli, eliti, foil, Pelle        | Delhi, templo, 金利, tél, Tế, petrol             |
| suk      | suk, Suk, supermarkets, سک, supermarket, Sắc   | suk, Suk, supermarkets, سک, supermarket, speel | Suk, suk, supermarkets, سک, Sugar, supermarket |
| tu       | Tu, tuition, tu, tu, ту, onto                  | Tu, TU, tu, tu, TU, Tu                         | Tu, ту, TU, tu, Ту, TU                         |
| darakuna | كنا, eknek, ünü, ينا, كانوا, oknak             | предна, complexion, كنا, oknak, 看守, 在阳光下       | 在阳光下, 看守, Guinea, предна, كنا, projectName     |
| lo       | Lo, LO, Lot, Lo, LOG, LO                       | LO, Lo, LS, Lot, Ло, โล                        | Lo, โล, LO, LOG, Ло, lø                        |
| soca     | oca, coca, sparse, せば, hc, أمريكا              | oca, せば, Escola, coca, oya, 山西                 | oca, coca, 山西, eca, ota, RCA                   |
| hu       | Huawei, HU, HU, Hu, hé, hu                     | HU, χος, Huawei, HU, Hu, hu                    | HU, HU, Hu, hur, hu, Huy                       |
| telagaze | aze, gaze, газета, AZE, nze, tage              | gaze, каза, 语言文学, жете, 燃气灶, aze               | aze, gaze, AZE, Gazette, Maze, anze            |
| hu       | الحي, прису, Huawei, 亨, hn, hé                 | 一户, чиной, Ibu, Ilmu, Huawei, Hust             | Huawei, HU, Hur, HU, helicopter, huile         |
| valure   | 值的, VALUE, valore, 値, Werte, 值和                | alue, Werte, 等級, Valores, Уровень, urile       | asure, Aure, Valores, URE, 米勒, Werte           |
| na       | ナ, nai, НА, Nai, NA, نا                        | ナ, nai, نا, Na, Na, НА                         | ナ, نا, Naomi, Na, Na, НА                       |
| F        | ফ, Ф, ফ, Ｆ, Ф, फ                               | ফ, Ф, Ｆ, Ф, Fon, ฟ                             | ফ, Ｆ, ফ, Ф, xF, Fiji                           |
| moku     | 口市, memut, oku, точку, menú, Meu               | 口市, emaker, Проек, niku, 屈指, спользу           | 口市, mỏi, emaker, 模具, Módulo, 月饼                |
| hu       | Huawei, hé, Ibu, uhu, ヘル, hn                   | Huawei, Ibu, Hust, нашему, Hut, helicopter     | HU, hurricane, Hur, Huawei, huh, Hau           |
| sadixi   | yi, Xi, ayi, cli, и, Mi                        | Drei, Xi, yi, хи, ayi, chiffre                 | yi, andi, ayi, initi, Xi, Initi                |
| laxa     | xa, yna, ğa, ša, günstig, 逃跑                   | exchange, ющая, ede, schnelle, yna, acje       | XA, Casa, asta, Casa, CLA, alfa                |
| ro       | โร, РО, RO, Ro, ro, RO                         | โร, ロ, RO, Ro, РО, რო                          | โร, Ro, الرو, RO, რო, РО                       |
| hu       | Huawei, 亨, hước, hé, ハ, ヘ                      | Huawei, Hut, 들고, выйти, hd, Hd                 | Huawei, Hut, Hud, hur, huh, Hur                |
| kobala   | ALA, solamente, volant, OLA, 宝龙, ala           | 掉落, เบล, ALA, 宝龙, 大不了, Kota                    | enal, Lula, Canal, 宝龙, Baseline, cala          |
| laxa     | ğa, famosa, ša, še, istration, ALA             | ša, 有很多人, ğa, latina, famosa, easy             | stesse, prayed, خته, Casa, usta, lsa           |
| na       | ナ, НА, НА, nai, NAS, Na                        | ナ, НА, sana, НА, Na, ナ                         | ナ, نا, НА, นา, Naomi, НА                       |
| ji       | ji, getInstance, jc, jp, aji, jl               | ji, getInstance, JI, 机理, 継, jy                 | ji, Ji, aji, ジ, getInstance, jy                |
| puko     | usco, 典当, pto, cko, icklung, pollo             | seudo, usco, POINTER, UDO, psico, Picker       | Phước, seudo, flickor, usco, Нико, пок         |
| e        | e, Е, Е, 에, eee, eCommerce                     | ê, ee, eCommerce, greet, එ, ē                  | エ, エ, e, ee, Е, eee                            |
| cin      | CIN, cin, cin, cin, Cin, GIN                   | CIN, cin, Cin, cin, cin, 친                     | CIN, cin, cin, Cin, cinemat, cin               |

### gaberil_ctx, logit lens

| word     | early                                         | mid                                           | late                                          |
|:---------|:----------------------------------------------|:----------------------------------------------|:----------------------------------------------|
| Dobari   | slow, mild, angl, grim, smě, splits           | dobry, sr, docs, conseg, db, impul            | rek, 芮, 最近, 撑, Luka, weise                    |
| hu       | 认识, meshes, uzu, accent, Bian, тора           | Geneva, 认识, Basket, باش, 还是, Bild             | Ü, Ö, wachung, 수, Ö, H                        |
| puko     | cocaine, chief, тура, Guz, лидера, Kok        | вица, inheritdoc, Full, endure, Mor, 了一张      | salmon, achment, 了一张, ительство, ordinated, 된 |
| vah      | s, ga, ogany, к, si, f                        | s, к, f, h, Bh, m                             | s, h, v, c, f, p                              |
| vu       | Table, iction, heard, vu, الله, dating        | 不料, represent, sich, elekt, arena, ส          | V, Vu, 我们, С, Lambda, ה                       |
| kobala   | 左边, вклад, 며, habis, WC, unexpected           | Mend, CF, 西安, Full, ит, Coul                  | MRI, unched, е, ugh, 不住, CA                   |
| teli     | Pune, важное, 感受, 多彩, utenant, Dy             | 多彩, ibrary, دور, 感受, Kend, 青年                 | ambda, actory, Aviv, 多彩, OPTIONS, ipsis       |
| suk      | garis, 이르, pressor, 字眼, Suk, 双边               | сед, QU, carga, CLU, news, 套                  | Suk, avel, cess, 西, 的, 盈                      |
| tu       | tu, 不二, 가요, onto, الع, 瓦解                     | 가요, tempo, det, 发展, FU, 延展                    | dioxide, Tu, on, اريخ, тори, tu               |
| darakuna | 够, pathway, 为难, 다, 今日, 要不然                    | 整齐, 다, 无锡, 整齐的, 自己, それぞれ                      | 自己, 다, irement, Singh, 绍, harap               |
| lo       | Lo, تحضير, LO, Shown, cual, рабочих           | side, Angeles, abide, ปาน, 猪, Det             | oped, oney, lắng, alto, el, mel               |
| soca     | 就是说, Man, 轿, До, intensified, ussen           | 轿, Man, 穿了, morph, учителей, Follow           | han, Med, 贵阳, يق, okes, á                     |
| hu       | pt, 뿐만, чиной, ім, 때, ober                    | ce, isa, Ce, sequent, Greg, 正常的               | wach, мнению, П, كل, П, тора                  |
| telagaze | ge, وجه, orgetown, Smith, aze, proximity      | is, ige, හ, 自己, ig, 进行                        | Washington, 火辣, 的, 沪, mạnh, сть               |
| hu       | чиной, ritable, 年级, hn, ثن, Lookup            | мер, Vish, 碼, ثن, せず, 되며                      | كل, тором, الك, 电视, 灵的, 灵敏                    |
| valure   | value, 的值, 值, values, 值的, 값을                  | asure, kì, indicative, ye, eager, шка         | au, ye, psilon, vel, h, i                     |
| na       | stronie, κτη, 建构, estety, 星标, 补助费             | 孩, 抖, 抑, pristine, 羁, son                     | utilus, いう, ional, Lisa, ظر, ive              |
| F        | F, 杨, 楊, f, зависимости, X                    | ival, честь, Load, راز, ینه, max              | 随着, 定义为, และความ, честь, Hook, coch           |
| moku     | 되거나, Ги, grocery, جلسات, 佳肴, Arrest           | Barr, Pou, Da, WH, χρήση, logarith            | 进行, inc, 来, thur, RAM, para                   |
| hu       | 肥料, чиной, annot, maggior, Elim, nij          | INF, 참, 拿, uli, 哉, Franz                      | 珍惜, uji, ви, Companies, НИ, 谁来                |
| sadixi   | road, 的好习惯, water, и, 度, Managing             | nominated, 万的, empre, zamanda, yan, arriva    | ci, array, ki, empre, tablet, haust           |
| laxa     | few, Gram, 魏, ident, а, breath                | 好人, っぱ, oding, 明媚, orta, 承德                   | Fa, HR, const, طة, MA, ional                  |
| ro       | kons, nhàng, なぜ, โร, latter, 后者               | pause, 第十一条, 標, er, ban, o                    | 万象, 起来, er, conc, ir, o                       |
| hu       | ество, Baş, 钮, Enter, продать, Bread          | 更方便, Казахстан, 稼, Leib, Kardashian, contexts | asign, 童, sold, percent, 差的, Companies        |
| kobala   | Conc, 던, Found, ájékoztat, reminder, 李建       | ugh, 적, ading, sesuatu, 一词, 逃走                | 的那, tissue, 면서, тай, ต, turquoise             |
| laxa     | verwend, 你是, 年是, 网站导航, 今天是, orted             | 更佳, 는지, követ, 两者, medicine, urls             | sponsor, sponsor, FAQ, semn, 每股, Spannung     |
| na       | 依依, bargaining, 补助费, رار, strcasecmp, stronie | thơ, trò, matcher, ظر, pencari, гла           | ught, ря, percentage, 标识, lesion, 药的          |
| ji       | 俩, ourney, 筑牢, 南北朝, fib, selben               | com, j, f, re, Hopkins, z                     | жение, j, жения, const, upiter, ant           |
| puko     | 的人和, الأحداث, 加熱, réforme, Eight, ehme        | mire, 七百, 的人和, 八月, toDate, 六百                 | mire, vase, zeug, 七百, Stars, elui             |
| e        | CODE, 年期, во, 于人, 医院的, toile                  | op, ither, цию, contrario, toda, iou          | levation, pon, cart, ureka, iji, println      |
| cin      | 呐, spre, controversy, inum, CEPT, Nonostante  | finger, remarks, Kelvin, 澈, Ronaldo, ockey    | 择, ning, se, 箔, بذ, 孔子                        |

### gaberil_ctx, J lens

| word     | early                                         | mid                                                 | late                                  |
|:---------|:----------------------------------------------|:----------------------------------------------------|:--------------------------------------|
| Dobari   | Sari, Bari, acı, Devi, Tari, Osp              | Sari, ć, Barbosa, Carrera, Wib, Usta                | š, č, Bari, Organiz, Mori, Sloven     |
| hu       | 匈牙, Hu, Bu, hu, Wir, wei                      | Wir, 匈牙, 匈牙利, Bu, Hungarian, Cha                    | Hu, hu, HU, Magyar, wu, HU            |
| puko     | raspberry, flask, jango, ستراليا, aerop, 驼    | raspberry, 驼, scooter, dildo, Uganda, cocaine       | kok, Pok, Kok, Kuk, Kosovo, Prz       |
| vah      | vah, birra, vah, Pah, ovah, ULE               | vah, Pah, vah, ULE, Lah, vå                         | vah, Mah, rh, Zah, VH, Maharashtra    |
| vu       | Vu, Vu, vu, PROGRAMMA, vu, XU                 | Vu, Vu, XU, vu, Feu, vu                             | Vu, Vu, vv, Vr, vu, VV                |
| kobala   | Sala, Compra, Compra, 信息科技有限公司, 天宫, Planta    | Sala, 면서, Colombo, 航空公司, Compra, 金砖                 | Vil, Bla, BA, Vila, kla, Ola          |
| teli     | Conti, oli, Devi, abl, 绒, jel                 | Furniture, radiator, wood, petrol, matka, furniture | Eli, Nadu, Oli, Bari, Beli, Tel       |
| suk      | СТ, 溜, awe, powdered, 第一书记, IFICATIONS        | Sugar, Suk, kuk, duk, iei, 第一书记                     | Suk, Suc, suk, uku, Suc, sek          |
| tu       | TU, Tu, Ту, tu, Tu, ту                        | Tu, Tu, tu, Ту, tu, Btn                             | Tu, Tu, TU, tu, Ту, Tou               |
| darakuna | Guinea, Nigeria, Abdul, UNA, Muham, solchen   | Guinea, Nigeria, Africans, Abdul, Jama, Lola        | Guinea, Kuk, Kul, Kun, Banj, Abdul    |
| lo       | ffset, โซ, arco, 葫芦岛, 狮子, бы                  | arco, Rio, โซ, 穆, Dav, ffset                        | Lo, Lo, Caro, LO, Alo, Lov            |
| soca     | Reco, đa, coca, ofs, Peru, Alam               | Peru, coca, 山西, Jorge, Ecuador, América             | Rica, Peru, Rican, Nico, Alta, Ama    |
| hu       | Chu, fh, Chu, bolo, amba, ár                  | bolo, Garuda, padre, malé, linh, priest             | Pu, Hu, Hu, HU, Chu, Pu               |
| telagaze | 間の, свети, ใส, AZE, 와는, gaze                  | 이션, ĺ, zze, свети, aze, Firenze                     | kaz, zy, az, zer, haz, Gaz            |
| hu       | Thánh, HH, Garuda, Chu, Hu, ホ                 | Garuda, Thánh, mala, koko, demi, Hu                 | Hu, Hu, HU, Pu, Zhu, Hud              |
| valure   | aux, auc, UR, ulerAngles, val, ascending      | она, ValueType, ві, financiële, aux, Werte          | Vare, aux, e, vysok, Mercure, val     |
| na       | ナ, руса, 马拉, ברים, ضافة, Cau                  | ナ, คา, Herkunft, Rai, Cau, Dieta                    | ナ, Na, NA, 张家, spont, hra             |
| F        | Fi, Fn, MF, FF, PF, BF                        | Ф, Ф, Fn, Fi, HF, И                                 | ن, xF, Sf, Ο, Х, Fn                   |
| moku     | мо, OU, trou, û, trzy, 현                      | Mushroom, mushroom, Guam, fountain, OU, trzy        | MU, Mok, Mush, Mak, MUL, MOR          |
| hu       | HH, Chu, Hu, Thánh, ホ, FH                     | Bh, Muh, Sah, Garuda, Ethiopian, fh                 | Hu, Гу, Zhu, Hu, HU, Guang            |
| sadixi   | Zi, Ki, Adi, ri, Xi, оти                      | Zi, ofi, Ci, Monti, Ponti, Adi                      | Gi, gi, xi, spi, Ki, di               |
| laxa     | Ra, Kurdistan, ra, Ree, orda, Alam            | ra, Ree, Ra, Ra, Ea, reforma                        | Ha, HA, hx, xa, dura, spa             |
| ro       | ffset, jo, vio, BOR, hiro, hair               | ffset, phine, ea, hair, bra, vine                   | RO, Ro, RO, ro, Ro, โร                |
| hu       | ホ, FH, HH, Hu, Chu, KH                        | ホ, fh, conseguiu, rez, Muh, Лу                      | sello, salt, signe, valley, vực, алу  |
| kobala   | Sala, Compra, Anita, reunion, Gomes, nél      | reunion, Anita, nél, 되었다, 王家, Centrale              | tim, tonic, town, terra, tissue, tint |
| laxa     | Alam, Ra, Ree, طة, ra, Isa                    | 兩者, kedua, opposite, beide, Kedua, 停止了              | dura, sep, sour, Ha, HA, ton          |
| na       | ナ, Daly, Mona, Rau, Mau, 马拉                   | ナ, Mara, Mona, Aleppo, Diego, Lana                  | Fl, Fi, Q, Sig, F, P                  |
| ji       | ji, jj, Ji, 木制, jig, 丶                        | jj, ji, 丶, Ji, 세포, jl                               | jj, jt, Ji, jl, jp, jb                |
| puko     | Francois, víde, RYPTO, Hors, Cirque, rodzaju  | Gong, Francois, Vinh, Yong, Poc, Bento              | vaso, vase, VAR, loco, vul, Vasco     |
| e        | ileen, знать, предназначены, velop, eee, تمدة | ileen, ee, eee, զ, děl, coe                         | ee, oe, rua, Ei, coli, YE             |
| cin      | cin, 大喝, herited, CIN, Cin, проду             | cin, 大喝, CIN, 博物院, Cin, omas                        | cin, CIN, Cin, cin, cine, Chin        |

### gaberil_ctx, J++ lens

| word     | early                                         | mid                                         | late                               |
|:---------|:----------------------------------------------|:--------------------------------------------|:-----------------------------------|
| Dobari   | Bari, Sari, Tür, Kis, ARI, kari               | Sari, Bari, Tür, ć, Novi, Yuri              | Bari, Mori, š, Mari, ć, Organiz    |
| hu       | 匈牙, 匈牙利, awei, osu, hu, imu                   | 匈牙, 匈牙利, Magyar, Hung, Hungarian, magyar    | Hu, HU, Hü, HU, ฮ, hu              |
| puko     | jango, eldo, Uganda, usco, safari, zbek       | yak, Kuk, Kok, 彝族, jango, Pok               | Pok, Kosovo, Kok, Pik, iko, Kuk    |
| vah      | vah, vah, Mah, ovah, 莎拉, adah                 | vah, vah, veh, Mah, Wah, ovah               | vah, vah, VH, vh, rh, Vish         |
| vu       | vu, Vu, VV, llu, Vu, vu                       | vu, Vu, Vu, VV, vu, vv                      | Vu, Vu, vu, VV, vu, vv             |
| kobala   | Sala, Tabla, acca, 轻轨, copa, kebakaran        | Pala, Sala, Bal, Bil, Copa, bale            | Bal, Bla, BAL, BA, Ba, Bali        |
| teli     | oli, EMI, TEM, Elet, opal, WOOD               | Elet, Tiffany, Tiempo, Elek, Ebony, Elektr  | Eli, eli, Oli, Tel, eli, Cel       |
| suk      | suk, Suk, ruk, Sugar, okus, cuk               | Suk, suk, Suc, ruk, Sugar, SMK              | Suk, Suc, suk, Suc, Sug, ruk       |
| tu       | Tu, TU, TU, 装備, turku, tu                     | Tu, TU, Tu, Ту, tu, tu                      | Tu, Ту, TU, Tu, TU, tu             |
| darakuna | Guinea, UNA, Nigeria, Musa, kuda, Kun         | Guinea, Ghana, Jama, Nigeria, frican, Niger | Guinea, Kun, Kuk, Kw, UNA, Kum     |
| lo       | LM, arlo, 狮子, โซ, mongo, Mongo                | Lola, Ло, Lov, LM, Leo, LO                  | Lo, Lo, 洛, LO, ло, Ло              |
| soca     | coca, 社长, canyon, ñas, coma, Peru             | coca, 社长, Ecuador, Peru, Spanish, Cabe      | Rica, oca, Rican, Peru, Alta, Ama  |
| hu       | hu, HU, Hu, bh, 머니, bolo                      | Hindu, hu, Hu, bolo, Garuda, HU             | Hu, HU, Hu, HU, hu, pu             |
| telagaze | aze, gaze, AZE, gez, AZ, 이즈                   | aze, AZE, Gaz, AZ, ζ, gez                   | AZ, zy, Gaz, AZ, aze, zer          |
| hu       | Garuda, HU, HU, hu, bh, Hu                    | Hindu, HU, Hun, Hau, Garuda, HH             | HU, HU, Hu, Hu, Hun, Hud           |
| valure   | value, Werte, setValue, values, 값을, ValueType | value, 값을, valu, setValue, values, Werte    | asure, ore, Aure, Vare, e, ure     |
| na       | ナ, son, nai, Shan, sons, Cau                  | ナ, Na, Nai, นา, Nase, Nou                   | ナ, NA, Na, Na, NA, ナ               |
| F        | MF, PF, FF, BF, WF, xF                        | Ф, Ф, Fs, Fn, Fn, PF                        | F, Ф, Ф, xF, FF, Fs                |
| moku     | okane, wk, 猴子, Mô, ONOM, wak                  | Mak, mac, McGu, 麦克, MacDonald, Maluku       | Mush, Mok, Μ, Mak, MU, MU          |
| hu       | bh, HU, HU, hu, Hau, Muh                      | Hau, HU, Hun, Hu, heapq, Hue                | Hu, HU, HU, Hu, Hue, Hud           |
| sadixi   | Ani, Ponti, оти, Xi, Beri, Xi                 | Xi, IDX, Xi, xi, ci, Zi                     | Xi, xi, di, ci, Ci, X              |
| laxa     | ğa, xa, ARA, XA, Vance, cona                  | xa, xa, Vance, XA, Khal, lax                | xa, xa, L, LA, X, La               |
| ro       | IRO, RIO, iro, hat, adro, eiro                | IRO, RIO, Ro, 睿, eiro, RO                   | RO, Ro, RO, 罗, РО, Ro              |
| hu       | bh, lh, hu, Nh, endu, fh                      | ホ, hn, H, HU, HU, Hust                      | алу, sign, vực, semn, tanda, Tanda |
| kobala   | Sala, Kelly, Mala, venda, Lula, odega         | Bowl, Lula, Bil, Boul, Sala, conjunction    | dura, tr, terra, st, da, B         |
| laxa     | da, mange, na, tira, XA, biasa                | ambas, beide, kedua, longa, Both, 兩者        | de, per, s, Southern, a, m         |
| na       | ナ, nei, na, nai, Naomi, คา                    | ナ, Na, Son, son, Naomi, Nase                | NA, Na, ナ, Sodium, Να, sodium      |
| ji       | ji, JI, Ji, ji, haji, jy                      | JI, ji, Ji, ジ, jy, Jez                      | Ji, JI, ji, J, Jill, JJ            |
| puko     | ENDO, vele, IDO, ENTO, eldo, Pio              | Pek, Pinto, Pio, Poc, Pik, PON              | Poc, Poco, вок, Pik, duro, puk     |
| e        | エ, ileen, eee, ee, setEmail, וע               | ee, エ, Ea, AE, Ei, EO                       | EE, Э, EE, Ea, Ei, ee              |
| cin      | cin, btnCancel, cin, 大喝, ЦИ, cout             | cin, cin, CIN, CN, Cin, Cindy               | Cin, CIN, cin, cin, cin, Cinema    |

### gaberil_ctx, R-bubskee lens

| word     | early                                     | mid                                     | late                                 |
|:---------|:------------------------------------------|:----------------------------------------|:-------------------------------------|
| Dobari   | Sari, Bari, ți, acı, Mai, Timo            | ć, Sari, ți, Bari, Osp, ğlu             | š, Mori, Bari, ć, Republik, č        |
| hu       | Hu, 추, awei, hu, Bu, 危                    | Wir, imu, TRAS, Hung, 匈牙利, 추            | Hu, HU, HU, wu, awei, Hü             |
| puko     | jango, ENDO, ILO, Ку, kul, 济宁             | yak, ENDO, kud, kul, metu, jango        | kok, Kok, iko, Kush, ordinated, Kuk  |
| vah      | vah, vah, 马云, 奇瑞, saf, inah               | vah, vah, 马云, Mah, mh, vä               | vah, rh, Mah, vah, Zah, hh           |
| vu       | vu, Vu, VV, Vu, llu, vu                   | vu, Vu, Vu, uu, VV, Га                  | Vu, Vu, VV, vu, Bu, Sv               |
| kobala   | 天宫, mı, acca, Compra, India, pecia        | Khan, Yad, pecia, 金光, Guan, estre       | BA, vl, Bal, Vil, Ba, ugh            |
| teli     | oli, WOOD, anni, abl, Devi, TEM           | Elet, abl, WOOD, 家具, 供暖, электро        | Nadu, Eli, Oli, oli, Bari, Beli      |
| suk      | awe, 多巴, elight, avsl, suk, attu          | elight, awe, Suk, avsl, 户的, akad        | Suk, Suc, suk, uku, okul, SU         |
| tu       | Tu, tu, TU, ト, Martino, osu               | Tu, tu, ト, ტ, Tu, tu                    | Tu, Tu, TU, tu, TU, Ту               |
| darakuna | 屯, Abdul, Kun, Musa, UNA, 尼日              | Abdul, Guinea, Sund, Kum, Kw, Niger     | Kuk, Guinea, Abdul, Kas, Kup, Kun    |
| lo       | โซ, 狮子, ld, 洛, противо, 丽丽                | фла, โซ, 穆, arl, 狮子, 韩国                 | Lo, Lo, ло, 洛, LO, Lug               |
| soca     | coca, Rica, barrio, Boliv, oca, coral     | coca, nightclub, Peru, oca, venez, Rica | Rica, Ama, Grande, Peru, Nico, Rican |
| hu       | malé, HU, bito, hh, hele, bolo            | bolo, hh, malé, bito, mest, Garuda      | HU, Hu, Hu, HU, Pu, hu               |
| telagaze | обе, 李志, AZ, imbabwe, zze, ZE             | haute, zz, zy, amento, 栅, zer           | zy, Maz, AZ, Gaz, AZ, tz             |
| hu       | ホ, Hu, HU, HH, HU, Hud                    | HH, Hindu, Garuda, Hun, lingam, malé    | HU, Hu, HU, Hu, Hud, Lup             |
| valure   | values, UR, bbe, IRE, setValue, ValueType | korke, trị, bbe, value, values, 값을      | psilon, asure, conomic, val, կ, aux  |
| na       | ナ, συ, 袁, الا, Nai, ughty                 | ナ, son, 袁, sons, cla, Depuis            | ナ, NA, Na, utilus, spont, 张家         |
| F        | MF, FF, Fs, FI, Fn, WF                    | Ф, फ, フ, จ, Fs, FH                      | Ο, xF, ن, Ο, 随着, X                   |
| moku     | okane, 山, 猴子, περί, 盛行, Лу                | nour, Pou, petit, okane, quan, 旬        | hammad, MUL, MU, Mak, DUR, OU        |
| hu       | Hu, HU, ホ, HH, Kh, HU                     | HH, Kh, Bh, Hu, KH, Sah                 | HU, Hu, Zhu, Hu, vực, HU             |
| sadixi   | Si, ci, ri, Xi, Mi, Monti                 | ci, Ci, Si, Zi, Chi, Cali               | Ci, ci, Gi, xi, Ki, gi               |
| laxa     | ra, ma, orte, Ma, gra, ta                 | Ma, ra, Hy, ma, y, Ra                   | LA, Ha, xa, dura, HA, L              |
| ro       | vio, BOR, hat, RIO, ро, anna              | hat, 伙伴, ez, vine, Rib, ea              | RO, RO, โร, Ro, ро, الرو             |
| hu       | ホ, Hu, Nh, fh, endu, HU                   | ホ, мали, Hud, fh, hn, KH                | lich, semn, tanda, vực, signe, Tanda |
| kobala   | acara, Kelly, Compra, SISTEM, Sala, Бу    | 되는, Cal, Cib, Jab, cal, estre           | ต, tonic, tim, Tucker, Tim, TV       |
| laxa     | byla, bend, till, orta, untuk, Ta         | kedua, beide, ambas, 兩者, begge, Beide   | sep, Southern, dura, mud, de, sig    |
| na       | ナ, συ, na, Na, คา, 其                      | ナ, Gegen, son, 跟前, hora, Na             | Fi, Q, Sig, Pop, Guard, P            |
| ji       | jj, Ji, ji, jl, ジ, jp                     | jj, ji, Ji, jy, jl, ジ                   | Ji, jj, ji, oj, jt, jm               |
| puko     | ENDO, Eko, 네시아, iseaux, mue, vincia       | Rosso, šanās, Pek, Mendes, Magnum, Pio  | vase, vaso, VAR, Vie, Venda, 하여      |
| e        | ileen, ee, エ, eee, наносить, tả           | ee, ileen, oe, cee, エ, EO               | ee, oe, pon, ileen, Ea, EA           |
| cin      | cn, 大喝, ucle, cin, herited, GIN           | 大喝, cn, 澈, icles, AVIS, ucle            | cin, CIN, Cin, cin, ning, Kin        |

### gaberil_ctx, R lens

| word     | early                                         | mid                                     | late                                       |
|:---------|:----------------------------------------------|:----------------------------------------|:-------------------------------------------|
| Dobari   | Trend, 曾说, 湖南卫视, 曾说过, С, hàm                  | Maint, 유, Lock, Et, db, ć               | 芮, Š, 撑, š, Commonwealth, Bar              |
| hu       | ctor, 认识, 销售, 切削, 灿烂, accent                  | ik, 认识, 切削, ctor, Op, 销售                | Ü, 定律, weise, wendung, wachung, ارد        |
| puko     | ტ, ettle, 举世, OUNTRY, đảng, iseaux            | 举世, inheritdoc, metu, OUNTRY, Ку, iseau | ordinated, achment, nowledge, osh, lear, 된 |
| vah      | Bh, 对应的, Č, Š, ਜ, 可惜的是                        | s, Č, к, Bh, Š, ih                      | s, h, rt, v, John, Mah                     |
| vu       | 岐, 皆是, 九州, 鸟, Henderson, ارى                  | 鸟, 不料, ส, За, 阿斯, 淇                     | Vu, Lambda, С, V, غ, Lu                    |
| kobala   | Jenkins, 西安, unexpected, sesuatu, 李建, 면서      | 西安, Jenkins, ит, unexpected, 邢, ade     | unched, ugh, MRI, stra, е, ade             |
| teli     | WOOD, Tel, TEM, Hund, uae, آخر                | wood, WOOD, Tel, 奥, Fot, wake           | ambda, actory, 家属, 多彩, abor, unction       |
| suk      | ulative, 而至, Suk, grass, ussion, 民初           | 而至, elight, 套, CEED, Brown, сед         | Suk, suk, cession, cess, avel, 生           |
| tu       | 中山, Bild, 가요, 职守, 尔克, 防范                      | 가요, dj, vari, 尔克, 燃气, 高新                | Tu, Tu, tu, tu, шения, Su                  |
| darakuna | earth, Abdul, 屯, 다, Kum, 我行                   | 다, Kw, Abdul, earth, 勋, adorn           | earth, Singh, 다, 自己, irement, Abdul        |
| lo       | โซ, Angeles, 三亚, 行事, LD, ины                  | Angeles, โซ, Dav, противо, фла, 穆       | Lo, Lo, oney, oped, kéo, eb                |
| soca     | 群落, Vance, Prop, 轿, ETY, До                   | morph, ETY, 轿, Vance, 了一条, Man          | uchy, han, Grande, 印尼, nec, ğı             |
| hu       | precedented, aines, 머니, Chu, Cho, sab         | gener, ce, Cho, ichi, ؤ, メ              | П, П, كل, 牌, Zhu, тора                     |
| telagaze | mạnh, 高的, Proceed, zer, 圣, 模糊                 | mạnh, ige, ig, 姬, 高的, ind               | mạnh, 火辣, zy, дин, сть, 物业                 |
| hu       | hn, ms, aines, メ, compareTo, Fe               | Param, цом, ала, mary, mer, connected   | toma, كل, 电视, الت, lup, elder              |
| valure   | asure, UR, inf, В, lek, use                   | asure, UR, ur, of, e, ye                | asure, au, psilon, ye, h, vel              |
| na       | utilus, 出口, uyễn, 十分, 最低, umann               | son, 启动, respect, 足, spont, mens        | いう, utilus, ught, spont, иб, NA            |
| F        | Pajak, razier, 真的太, iasco, menangkap, utility | 波动, Load, Hook, الشه, спин, nergy       | vén, 随着, 定义为, Hook, jal, gamma             |
| moku     | лировать, Pou, ارنة, χρήση, resembling, หลาย  | Pou, 汁, χρήση, 旬, inc, replen           | thur, 进行, หลาย, 龄, yla, inc                |
| hu       | Param, aines, Santos, HA, ñoz, Dur            | ini, Ste, Param, Dur, 哉, uli            | Zhu, 珍惜, vực, Companies, ви, Zu            |
| sadixi   | Fernando, Jim, ône, Bo, phạm, arsi            | zamanda, yan, الر, dental, 莫过于, Naz     | array, road, ki, tablet, indexed, approved |
| laxa     | 拽, типо, orte, Fernanda, formen, Tibetan      | 明媚, orte, orbit, типо, indh, Che        | const, HR, طة, car, Ha, L                  |
| ro       | hat, 北面, ль, hib, anna, 停顿                    | ez, ль, yx, east, oz, hat               | Ro, ロ, RO, ro, 万象, Ros                     |
| hu       | Santos, 实践活动, Param, Jarvis, Shapiro, пис     | 常常, ugging, 指派, 更佳, Một, 않으면            | sign, таб, percent, mana, Companies, 珍惜    |
| kobala   | sesuatu, Бу, aysia, Jenkins, 五角, reminder     | sesuatu, Бу, ution, 的那, 되는, Cal         | ต, tissue, 的那, ト, turquoise, tension       |
| laxa     | orta, どちら, formen, 多种形式, aml, medicine        | どちら, Both, begge, Both, 两者, medicine    | 他都, Spannung, signin, 不得超过, 拼多多, credits   |
| na       | 规格, utilus, 十分, Gegen, uyễn, umann            | Gegen, 小明, 发起, 郑, гла, 贼                | ught, lesion, percentage, lic, 标识, Pop     |
| ji       | ackson, 南北朝, cui, awali, igar, ourney         | j, cui, И, qu, elder, com               | j, жение, J, upiter, const, 充分             |
| puko     | iseaux, antico, 第一书记, Mig, 的人和, ettle         | 七百, EDURE, ordinated, 範圍, 的一段, iseaux   | vase, Stars, watt, menos, zeug, verre      |
| e        | ileen, E, ither, 批准, tả, ئ                    | ither, ileen, сп, 合, E, ئ               | levation, pon, ileen, jection, 物资, cart    |
| cin      | ε, 广告, herited, 澈, costo, ącego               | ε, 广告, ihil, 澈, 豆豆, obre                | cin, ning, 择, kin, uclear, ematic          |

### gaberil_ctx, S lens

| word     | early                                      | mid                                               | late                                         |
|:---------|:-------------------------------------------|:--------------------------------------------------|:---------------------------------------------|
| Dobari   | adari, ARI, stripte, اري, Bari, делиться   | Bari, 悪い, dobry, arani, морковь, 방지               | Bari, Sari, bár, Pari, ografi, Mari          |
| hu       | huma, HU, huấn, GU, 新局, HU                 | 휴, шу, Чу, Sono, huma, ใหม                        | hubiera, Hungarian, ハン, HU, hw, hs           |
| puko     | uko, cooker, 公诉机关, لمكافحة, Public, 锅中     | parquet, persecution, Anto, 锅中, 顽皮, piccolo       | 泊车, uko, piccolo, eko, enco, poko            |
| vah      | vah, vah, jah, şah, bah, Veh               | vah, vah, Bah, واح, bah, abah                     | vah, vah, VH, sph, ovah, واح                 |
| vu       | vu, Vu, Vu, vu, Vuex, vus                  | Vu, vu, Vu, vus, wu, vu                           | Vu, Vu, vu, Vuex, vu, Vy                     |
| kobala   | 相撞, емость, topLeft, کالا, 全面发展, oba       | کالا, atable, を満た, completa, เบล, 비아              | баланса, kala, เบล, Mala, ALA, Bla           |
| teli     | tél, eliti, EMI, ellij, eli, Pelle         | eliti, lendi, EMI, リティ, kti, Pelle                | tél, тели, CLI, pelle, Tél, meli             |
| suk      | suk, Suk, supermarkets, سک, Sudan, syk     | suk, Suk, سک, syk, supermarkets, speel            | Suk, suk, supermarkets, سک, süt, supermarket |
| tu       | Tu, tu, Tu, tu, ту, TU                     | Tu, Tu, tu, TU, Ту, TU                            | Tu, ту, Ту, tu, TU, Tu                       |
| darakuna | كنا, eknek, предна, დან, una, ferenz       | 看守, предна, დან, kun, كنا, eknek                  | 看守, children, kuda, Guinea, urunan, kun      |
| lo       | Lo, Lot, Lo, LO, 洛, LO                     | Lot, โล, Lo, LO, Ло, Lo                           | โล, Lo, ло, Lo, Ло, Lot                      |
| soca     | oca, coca, ifica, Mesa, RCA, 社长            | coca, oca, 교사, RCA, ifica, 社长                     | oca, coca, 교사, onc, 姑姑, 社长                   |
| hu       | Huawei, hu, hu, HU, Hu, hé                 | hur, HU, hu, Hu, hb, هی                           | HU, HU, hur, hu, uhu, Hu                     |
| telagaze | aze, gaze, AZE, Gazette, 澤, azes           | aze, itze, gaze, 语言文学, Maze, ignite               | aze, AZE, gaze, Gazette, anze, Maze          |
| hu       | ثن, Huawei, hn, 휴, 腫, Hu                   | ヘ, ثن, ハイ, Ibu, Hust, Huawei                      | HU, Huawei, Huy, hur, HU, hu                 |
| valure   | VALUE, 值的, 值和, valore, alue, Werte         | URRE, urile, 態, bubble, urre, korke               | asure, Aure, юре, urre, URE, aure            |
| na       | ナ, НА, nai, NA, Na, Nai                    | ナ, nai, Na, НА, НА, Na                            | ナ, نا, nai, นา, НА, Na                       |
| F        | Ｆ, Ф, Fs, 楊, फ, Ф                          | фон, Ｆ, Ф, Fs, Pref, Ferdinand                    | xF, Ｆ, ZF, FFFFFFFF, Fs, cuff                |
| moku     | oku, mohli, ouvr, 小屋, objectManager, mogli | Проек, oku, poko, 小屋, Roku, العلمي                | Módulo, mỏi, poup, 口市, Попу, Roku            |
| hu       | Huawei, hé, Ibu, hn, uhu, HU               | เฮ, Huawei, Ibu, UH, huv, Hust                    | เฮ, Hau, огромный, huh, humidity, ヒ          |
| sadixi   | yi, Xi, initiative, idx, Mi, xi            | Drei, Xi, Medi, ayi, yi, arsi                     | yi, initiative, Хи, opi, cities, andi        |
| laxa     | ša, ğa, forma, allgemeine, xa, ALA         | exchange, schnelle, acha, Exchange, allowed, ensa | asta, XA, exchange, ensa, xa, allowed        |
| ro       | โร, РО, ro, Ros, 羅, RO                     | โร, РО, ロ, РО, RO, 羅                              | โร, РО, الرو, Ro, ロ, РО                      |
| hu       | Huawei, 휴, hun, hu, Hud, hước              | Hud, Nuestro, loh, 아니면, нашему, huh               | Hud, uhi, 슈, huh, lho, hud                   |
| kobala   | Europa, ala, ALA, малыша, userData, acula  | 相撞, ляции, ibaldi, боле, 掉落, وصل                  | 宝龙, Canal, боле, oload, pelota, cala         |
| laxa     | ğa, usta, še, 说说, longa, ša                | edge, edges, lice, beste, usta, aims              | alda, onda, licas, 一跳, venda, ขาย            |
| na       | ナ, Na, Na, НА, НА, na                      | ナ, НА, Na, НА, sana, ną                           | نا, ナ, НА, zna, ナの, Na                       |
| ji       | ji, aji, Ji, jy, iji, JI                   | ji, getInstance, iji, aji, Ji, 机理                 | ji, Ji, aji, getInstance, jy, ジ              |
| puko     | pto, usco, Joko, psico, icklung, уко       | POINTER, Turbo, usco, seudo, Горо, RYPTO          | flickor, seudo, pico, usco, Phước, пок       |
| e        | e, ae, 에, greet, AE, Е                     | ee, ē, AE, ê, eee, envelope                       | エ, ee, エ, Е, e, Ｅ                            |
| cin      | CIN, cin, cin, cin, Cin, GIN               | CIN, cin, cin, Cin, cin, 친                        | CIN, cin, cin, Cin, cin, cinemat             |

### permuted_ctx, logit lens

| word     | early                                         | mid                                       | late                                           |
|:---------|:----------------------------------------------|:------------------------------------------|:-----------------------------------------------|
| suk      | ko, ulture, models, finds, inefficient, hjälp | ty, sk, sw, inefficient, cooperative, 二三  | 二三, 清, Suk, 和, cess, mall                      |
| hu       | E, Lee, Lee, hu, db, album                    | E, from, hu, promote, CH, 宝               | Hu, H, 日, hu, awei, sei                        |
| darakuna | selves, UK, 聪明, 引以为, емым, website            | 自己, wash, 年至, 之时, Gust, receipt           | Lor, 自己, 杭州, يد, ehmen, ev                     |
| soca     | ï, strongest, 越来越大, certainty, Cisco, Greek   | Hier, 是在, Bengal, Barcelona, 亲切, 就是说      | Med, In, fe, IE, 건, e                          |
| vu       | vu, 昱, Aks, 顾虑, 沛, Table                      | synthetic, 不料, 燃气, TH, 姑, alien           | V, rop, un, R, U, Lambda                       |
| telagaze | aze, forte, وجه, pt, khơi, prominence         | is, The, es, е, 持, with                   | 沪, Washington, mạnh, ير, сть, ous              |
| valure   | Value, values, value, 的值, or, im              | e, ations, a, 洪, scalar, 我给你              | psilon, au, e, auc, ast, a                     |
| moku     | NO, WH, Gre, 他想, System, NH                   | WH, elected, ount, Fibonacci, TN, extinct | Aus, inc, Oz, MO, Rightarrow, Br               |
| tu       | 不二, rapide, sik, fas, الع, fals               | verg, str, u, popul, watching, emphasis   | шения, valu, Tu, tu, on, ken                   |
| sadixi   | ET, ok, SP, int, EN, incre                    | varieties, 保障工作, wear, Above, mint, NPR   | ца, ном, emi, yo, руют, ast                    |
| lo       | ปาน, mess, 扶持, cual, Lo, 国际上                  | side, ыми, cargo, всей, elling, det       | oped, oney, el, alto, Beth, lắng               |
| laxa     | secure, Secure, Secure, ident, High, 0        | amiento, Bengal, Bow, oding, hood, Corte  | ющий, form, 度, ev, ibility, con                |
| hu       | 뿐만, เห, ahaha, такому, comprend, hu           | च, 남, мер, действие, ce, 曰                | dorm, 董事, كل, 职守, wach, Suz                    |
| ji       | 俩, 南北朝, awali, Payne, Sonia, upiter           | College, Pale, elder, sont, z, gross      | upiter, sono, 行了, j, о, жение                  |
| hu       | 正常的, Middle, mismo, 哉, Normal, wo             | せず, 不对, Bang, ضاف, colorful, 자기           | frail, bip, Suz, 更小, كل, 藉                     |
| cin      | tablet, CEPT, độ, tablets, Wu, Ку             | tablet, 资料, gam, irection, 走廊, calendar   | se, ning, duda, tranh, 娱乐, biru                |
| na       | Na, na, nề, bun, НЫ, utilus                   | 其, いう, en, utilus, ighbors, repair        | utilus, いう, ظر, iven, ught, NA                 |
| F        | F, 杨, 楊, Ф, f, Fn                             | 赞扬, 原神, max, ynes, ival, Он               | 藉, 著, James, 随着, บาท, 있는데                      |
| Dobari   | واج, 黄金, sepenu, 怎样才能, Capital, sluggish      | huge, Et, sluggish, ضا, handsome, 虎       | ضا, nhiêu, 们都, 航空公司, keiten, 天的                |
| hu       | такому, Bang, 费用由, чиной, 秋水, Majority        | класса, centr, الفي, BILE, estead, bě     | frail, uji, awei, GOODS, 灵的, 斯里                |
| puko     | 灸, hạng, darkness, 疹, INTER, quem             | esc, 了一条, of, esc, NOT, woman             | Rico, 了一张, INTER, mire, salmon, ceph           |
| vah      | s, f, ucch, Einstein, к, yard                 | s, f, r, 1, h, po                         | s, h, v, c, ram, sa                            |
| ro       | kons, optic, latter, nhàng, 后者, tmp           | er, pause, as, global, o, z               | 万象, er, 唆, ost, oster, Ro                      |
| hu       | Enter, σημα, 疑虑, normale, ество, Bez          | Kh, die, 褚, ullets, Ste, 続けて              | cin, ini, Cin, мнению, الك, Jim                |
| telagaze | Taylor, intensified, Gòn, 의한, 方向发展, ң         | unders, 的人才, 全程, inverse, Pierce, vel     | velocity, valuation, ующ, valve, velocity, vas |
| vah      | registrada, 堕, событий, ucch, дво, redd       | пли, 注册登记, ucch, Sob, LL, keduanya        | s, san, rh, sa, endoth, ras                    |
| na       | сти, nề, pewno, 顿了, 鱼儿, 依依                    | potrzeby, enf, 比比, abort, objetos, nề     | utilus, мот, 药的, ught, ظر, coholic             |
| kobala   | 리, っぱ, 驹, وب, 西安, 橘子                          | 不下来, 不住的, 阵阵, GNU, Coul, 金黄               | е, كن, sesuatu, υ, Joey, 驹                     |
| darakuna | Hundred, 標示, receipt, 腊月, ith, 压力表            | cohesive, seleção, 络绎, ظام, 的人们, 详        | 사회적, sosial, sozialen, sosyal, 社會, 社会          |
| e        | 年期, 也不多, во, 五花八, imu, their                  | 印章, their, đặn, ория, 驶, 后可               | levation, pon, ureka, iji, jection, 隙          |
| teli     | ภาวะ, utenant, 不绝, салона, 不言, 것이라고           | ภาวะ, ardo, Hay, urgical, owel, ବ         | abor, ationship, actory, ବ, unction, cro       |

### permuted_ctx, J lens

| word     | early                                               | mid                                              | late                                       |
|:---------|:----------------------------------------------------|:-------------------------------------------------|:-------------------------------------------|
| suk      | uk, Suk, ru, kuk, ober, duk                         | uk, Suk, SU, yc, x, mu                           | Suk, SU, yuk, uk, uku, enk                 |
| hu       | oku, Chu, chu, Chu, hu, ahu                         | hk, singapore, hh, chu, oku, Singapore           | wu, hong, zh, Hu, wei, awei                |
| darakuna | Guz, Lanz, UNA, confia, Manado, كه                  | Kul, Martina, Pala, Gust, Manado, Guz            | iki, Kup, Amerika, kan, Kul, Kas           |
| soca     | Reco, Habana, đa, Rc, Ela, asta                     | Habana, Reco, Rican, Spanish, Jorge, 山西          | Rican, america, soc, ic, gc, venez         |
| vu       | Vu, Vu, vu, vu, Ý, Feu                              | Vu, Vu, vu, vu, XU, Feu                          | Vu, Vu, Sv, vu, vu, vv                     |
| telagaze | imbabwe, 와는, ใส, 間の, gaze, свети                    | ĺ, 이션, Ζ, zmq, Zara, 라는                          | Gaz, AZ, haz, zy, az, zer                  |
| valure   | aux, auc, ascending, ulerAngles, UR, val            | aux, val, auc, आ, quence, ea                     | e, aux, a, psilon, h, tte                  |
| moku     | мо, trou, 쿠, نما, OU, trzy                          | 쿠, Osaka, HOUSE, japan, 일본, Mushroom             | japan, Osaka, Oz, Japon, Japan, Fuk        |
| tu       | Ту, Tu, ту, TU, tu, Tu                              | Tu, tu, Ту, Tu, tus, lease                       | Tu, tu, Ту, Tu, Tou, TU                    |
| sadixi   | Ki, Zi, Adi, Xi, Indi, ği                           | Indi, Ki, Ki, Adi, Asi, Zi                       | Ani, Gi, Ri, Shi, Ami, Ki                  |
| lo       | ffset, โซ, долги, arco, 风雪, ísmo                    | โซ, arco, cargo, ld, eo, Kino                    | Lo, Lo, LO, Caro, alto, lo                 |
| laxa     | Ra, Kurdistan, orda, ra, Ra, Alam                   | ra, Ra, Kurdistan, Ra, Ala, into                 | Lo, Ta, Ul, xa, Ga, Ha                     |
| hu       | fh, Chu, ws, Chu, awei, hu                          | hh, ws, gu, bh, fh, bolo                         | HU, Hu, GU, Hu, TU, gu                     |
| ji       | jj, ji, Ji, жаться, Jl, Zi                          | jj, Ji, ji, Jl, jt, jb                           | jj, jt, jl, jp, Ji, jb                     |
| hu       | Chu, HH, lucht, KH, Hu, Chu                         | Chu, lucht, Hu, Garuda, bh, hu                   | JU, HU, Jr, Ji, Ju, jr                     |
| cin      | cin, herited, 大喝, CIN, Cin, проду                   | cin, Cin, 大喝, 博物院, 빨, herited                    | cin, CIN, Cin, Chin, cin, cine             |
| na       | ナ, 匈奴, дал, mName, 台山, طلا                          | ナ, Lana, kana, Ani, ニ, Cau                       | NA, Na, ナ, Ca, Nau, cata                   |
| F        | Fn, Fi, MF, FF, PF, FF                              | Ф, Fn, HF, Ф, FH, Fi                             | xF, x, Fn, Х, Fs, X                        |
| Dobari   | Sari, Bari, Bri, Tari, Devi, Cari                   | Bari, Peri, Sari, Bri, Torn, Barat               | Bri, Soci, Bari, Federation, Mar, Baz      |
| hu       | Bh, BH, bh, Garuda, KH, HH                          | Bh, bh, Shah, Vish, Sharma, Kh                   | Jin, Zhu, Jian, Ming, Wu, Hu               |
| puko     | RYPTO, víde, vente, ستراليا, вико, icona            | ENDO, chio, Verk, raspberry, vente, 万科           | Rico, Nico, Kuk, Pik, Reno, Pek            |
| vah      | vah, ovah, mbH, vah, MLElement, ULE                 | vah, ovah, Lah, vah, sä, kah                     | vah, Lah, Rah, Zah, VH, Mah                |
| ro       | ffset, eo, hiro, jo, ea, hair                       | ffset, eo, ea, vio, tori, bra                    | RO, Ro, RO, Ros, Ro, ro                    |
| hu       | ホ, KH, OH, FH, HH, BUR                              | outro, ホ, fh, Hu, bh, 건너                         | Jin, cin, Ji, Shi, Hin, Yu                 |
| telagaze | ใส, 間の, 와는, dise, AZE, inters                       | produkc, Lance, Denise, Strait, Haute, verfolgen | Valentine, VAL, Val, Valle, Valley, Vas    |
| vah      | vah, ovah, MLElement, kah, mbH, Lah                 | vah, ovah, MLElement, mbH, kebang, verein        | vah, VH, Lah, VW, Rah, Dah                 |
| na       | ナ, ثناء, 对新, pula, Daly, Praha                      | ナ, Contra, Nicht, 在非, Ning, Nie                  | NA, Na, Fue, HA, Sha, Asp                  |
| kobala   | Sala, ambangan, Compra, Compra, Tabla, 信息科技有限公司     | Anita, Compra, Compra, roulant, Orten, jasa      | Wal, BA, dura, Mora, CA, Ola               |
| darakuna | Phục, aikana, Pena, omkring, particuliers, Carvalho | Phục, Aurora, Unidos, warfare, Lola, soldados    | Sosial, sosial, 社会, sozialen, sociales, 社會 |
| e        | ileen, предназначены, ee, знать, velop, ДЕ          | ileen, ee, eee, tote, предназначены, cede        | Ei, ee, YE, oe, Ea, EE                     |
| teli     | Conti, oli, оди, оти, oli, ATI                      | Conti, degli, oli, anni, dönemde, oli            | oli, ordi, Eli, eli, Tali, ased            |

### permuted_ctx, J++ lens

| word     | early                                      | mid                                       | late                                       |
|:---------|:-------------------------------------------|:------------------------------------------|:-------------------------------------------|
| suk      | Suk, uk, SU, uk, suk, ku                   | Suk, SU, uk, nuk, uk, UK                  | Suk, SU, Suc, 蘇, Suj, SK                   |
| hu       | китай, 在香港, 중국, Guang, chinese, Chinese    | 在香港, hk, chinese, hu, HU, wu              | Huang, Hao, wu, Hong, Hu, hong             |
| darakuna | Kans, Ku, kuna, UNA, kana, Kun             | Kun, Kans, Gust, Kul, Kus, Ku             | Kas, Kre, Kus, Karn, Kun, AK               |
| soca     | Boca, 社长, coca, boca, ラ, barrio            | Spanish, Boca, spanish, coca, Rican, Baja | Rica, nec, S, Soc, Rican, eca              |
| vu       | vu, Vu, Vu, vu, BV, VV                     | Vu, vu, Vu, vu, Vuex, VN                  | Vu, Vu, vu, Vul, vu, V                     |
| telagaze | aze, gaze, AZE, AZ, ZE, imbabwe            | Gaz, AZ, aze, AZE, ZE, Ze                 | AZ, AZ, Gaz, zy, ZE, ZE                    |
| valure   | e, eff, bbe, value, Werte, values          | e, ver, a, val, value, urs                | e, a, ur, Aure, psilon, asure              |
| moku     | okane, MO, wak, oku, веду, MU              | Mak, okane, MK, Tô, Pok, Fuk              | MO, Mak, Mok, Mori, M, MK                  |
| tu       | TU, Tu, turku, Ту, 装備, Martino             | Tu, TU, Ту, tu, tu, ト                     | Tu, Ту, TU, TU, Tu, Ту                     |
| sadixi   | Beri, Xi, arsi, Xi, Pai, Ani               | Xi, Si, Shi, Chi, Ani, Indi               | Xi, Shi, Si, xi, Yi, Zi                    |
| lo       | โซ, arlo, LM, ско, asio, Ло                | Ло, LO, Loki, โซ, LM, 洛                   | Lo, Lo, 洛, LO, LO, Ло                      |
| laxa     | ARA, ğa, URA, yna, xa, Rama                | xa, xa, Khal, Jaya, Za, Kas               | xa, xa, L, XA, La, Ta                      |
| hu       | HU, hu, awei, HU, CHASE, Hu                | HU, hu, HU, Hu, hh, bh                    | HU, HU, Hu, Hu, hu, Hun                    |
| ji       | ji, JI, Ji, iji, jy, jj                    | JI, ji, Ji, jy, jie, j                    | Ji, JI, ji, Jill, J, JO                    |
| hu       | Chu, KH, HU, hu, HU, kuh                   | HU, Hu, Chu, hu, HU, HH                   | HU, hu, Hun, HU, Hu, HI                    |
| cin      | Cina, الصين, cin, cin, الصيني, الصينية     | Cina, الصين, Chin, CN, Chine, cin         | Cin, cin, CIN, cin, Chin, Cindy            |
| na       | ナ, NN, ughty, onna, enna, συ               | ナ, Nia, Na, Nan, Nei, Ning                | NA, ナ, Na, NA, Na, Nau                     |
| F        | FF, PF, BF, MF, xF, Fn                     | Ф, FF, Fn, Ф, Fn, PF                      | xF, F, Ф, FF, Ф, Fs                        |
| Dobari   | Peri, Bari, Sari, Cari, Tari, Azi          | Peri, Bari, Bis, Sari, Wiel, Bair         | Bari, Bar, Ari, Sari, Bri, Bai             |
| hu       | bh, Bh, Garuda, gh, awei, geh              | Bh, Hindu, bh, Moh, Himal, Hu             | Hu, HU, Hu, HU, Hun, Huang                 |
| puko     | antico, ENTO, ENDO, Nico, UDO, eldo        | Pek, 万科, Kuk, ENDO, auk, antico           | Pik, Rico, Pek, Nico, Pul, Poco            |
| vah      | vah, vah, ovah, 莎拉, QH, inah               | vah, vah, ovah, veh, AH, Mah              | vah, VH, vah, rh, Vish, vh                 |
| ro       | IRO, hat, iro, eiro, RIO, adro             | 睿, IRO, RIO, OLO, tori, Ro                | RO, RO, Ro, Ro, 罗, Ros                     |
| hu       | bh, hu, KH, hn, Hu, gh                     | Hu, hn, HU, Humph, BUR, HU                | Jin, Hin, Shi, Hi, Hu, cin                 |
| telagaze | gaze, aze, AZE, AZ, 이즈, Lowe               | Maz, Gaz, Ze, zze, AZ, AZE                | AZ, Gaz, Valle, AZ, Valley, Zan            |
| vah      | vah, ovah, vah, inah, 莎拉, EH               | vah, kebang, ovah, mah, inah, 莎拉          | VH, vah, vah, Vish, mah, VA                |
| na       | ナ, na, คา, Naomi, nei, Na                  | ナ, Na, Naomi, nei, На, Naruto             | NA, Na, Naomi, Να, NA, ナ                   |
| kobala   | BI, Kelly, Nova, odega, instala, isEqualTo | Boul, Mala, Bowl, Pala, bale, Kelly       | BA, Bal, BAL, Mala, Baja, BL               |
| darakuna | Kun, kuda, propria, Kans, 细小, kuna         | Kun, Cun, Kans, Luna, Kan, Nun            | Sosial, sosial, Kans, social, 社会, sozialen |
| e        | ileen, エ, ECE, EO, setEmail, וע            | ee, エ, EO, Ei, ileen, AE                  | Ei, EE, EE, Э, Ea, 林家                      |
| teli     | oli, Mati, ATI, EMI, Beli, Oli             | Mati, TI, Elisa, oli, atti, oli           | Eli, eli, eli, oli, oli, Oli               |

### permuted_ctx, R-bubskee lens

| word     | early                                   | mid                                           | late                                      |
|:---------|:----------------------------------------|:----------------------------------------------|:------------------------------------------|
| suk      | Suk, SU, uk, SK, ku, uk                 | SU, SK, ivan, uk, peng, onium                 | Suk, SU, yuk, Suc, gluk, Su               |
| hu       | китай, hk, oku, الصين, Singapore, HU    | hk, 在香港, hh, singapore, 马来西亚, wang            | hong, wu, wang, hk, zh, HU                |
| darakuna | Kun, Wir, Ku, pina, Lanz, inca          | Kun, Kul, Kus, Gust, Wir, Kans                | Kas, KU, Kup, AK, Karn, Gust              |
| soca     | cra, Rc, rc, barrio, tion, venez        | venez, spanish, Rican, Spanish, america, Reco | Rica, nec, soc, Rican, y, ic              |
| vu       | vu, Vu, Vu, vu, VV, BV                  | Vu, vu, Vu, vu, 筑, 沫                          | Vu, Vu, vu, Sv, vu, Bu                    |
| telagaze | ZE, imbabwe, AZ, 李志, обе, zza           | ZE, AZ, Gaz, 沫, zza, Geme                     | AZ, Gaz, zy, AZ, Maz, zz                  |
| valure   | UR, bbe, urs, val, values, e            | val, a, urs, UR, aux, e                       | psilon, e, a, an, ps, aux                 |
| moku     | okane, MU, หลาย, Fuji, japan, περί      | okane, japan, 쿠, japon, 偿还, 일본                | Fuk, japan, Oz, Mak, Japan, MO            |
| tu       | Tu, ト, Ту, Martino, tu, jeune           | Tu, tu, ト, jeune, TU, tu                      | Tu, tu, Tu, TU, osu, TU                   |
| sadixi   | Si, Xi, Ki, ri, Mi, Gi                  | Si, Gi, Ki, Shi, Rai, wali                    | Gi, Gi, xi, Ri, Si, Ki                    |
| lo       | โซ, arco, ρεί, сана, ско, противо       | โซ, arco, arl, cargo, ρεί, 韩国                 | Lo, 洛, Lo, LO, LO, ло                     |
| laxa     | Ma, ra, ma, gra, y, Khan                | Ma, Khan, Ry, Kur, Ka, Kh                     | Ta, LA, Y, L, M, MA                       |
| hu       | HU, hh, HU, bito, 加湿, awei              | hh, HS, bito, غل, bh, elder                   | HU, HU, Hu, Hu, TU, hu                    |
| ji       | jj, ji, Ji, jy, jp, jl                  | jj, ji, Ji, jy, JI, jm                        | Ji, jj, ji, jy, jt, jp                    |
| hu       | HH, Hu, lucht, Chu, HU, KH              | Chu, Hu, HH, lucht, hh, HS                    | HU, Ji, HI, Hun, LIFE, HS                 |
| cin      | cn, cin, Jin, Cina, chines, CN          | cn, Cina, CN, الصين, chines, CN               | cin, CIN, Cin, cin, Chin, chin            |
| na       | ナ, συ, 其, ニ, カ, 袁                       | ナ, cla, ニ, Spitze, 袁, kéo                     | NA, Na, ナ, Nau, ught, Ta                  |
| F        | FF, FO, FI, MF, FR, Ф                   | Ф, फ, フ, HF, FH, Ao                           | xF, Ο, X, James, Ο, FH                    |
| Dobari   | Sari, Bari, Peri, Amar, Bis, Bris       | Bis, Bari, Sari, Peri, Mai, Centrale          | Soci, Bar, Baz, Ari, Federation, Esp      |
| hu       | Bh, bh, gh, Hu, awei, hh                | Bh, Hindu, Kumar, bh, Kh, gh                  | Zhu, Jin, HU, Guang, Hu, Ming             |
| puko     | ENDO, ccion, antico, ENTO, 高频, Ку       | ENDO, chio, Mendes, ccion, Pek, kul           | Rico, Nico, Kuk, Pik, Pek, Kok            |
| vah      | vah, vah, 马云, inah, saf, ovah           | vah, vah, 马云, saf, 拉起, inah                   | vah, rh, Rah, vah, VH, Zah                |
| ro       | hat, вет, eo, ロ, anna, ea               | hat, htar, vine, tori, ea, itori              | RO, RO, Ro, Ros, Ro, โร                   |
| hu       | ホ, Hu, kih, KH, HU, Nh                  | KH, pu, Hu, hn, HU, Kh                        | Jin, Ji, Hin, Shi, cin, Cie               |
| telagaze | обе, zze, ใส, zza, fortes, 李志           | Maz, AZ, Haute, haute, zipper, ZE             | Valle, VAL, AZ, Val, Vas, Volt            |
| vah      | vah, 马云, ovah, inah, vah, saf           | vah, 马云, 婦女, kebang, inah, saf                | VH, endoth, s, Rah, Cassidy, vah          |
| na       | ナ, Na, συ, na, ニ, ughty                 | ナ, Gegen, Seit, Na, Nicht, 中小                 | NA, Na, Naomi, Asp, ught, Guard           |
| kobala   | pecia, acara, intensa, prém, Compra, 天宫 | pecia, Compra, Kelly, Nova, Cinta, estre      | BA, CA, LA, Wal, pecia, Bal               |
| darakuna | auxiliar, 细小, propria, Kun, 之大, ими     | Cun, Eduardo, Kun, Kul, Pek, 皆是               | Sosial, 社会, sosial, sozialen, 社會, Society |
| e        | ileen, ee, エ, oe, EO, 充分                | ileen, ee, EO, cee, エ, oe                     | ee, EB, EO, ileen, pon, oe                |
| teli     | ATI, oli, anni, Conti, empl, oli        | Conti, oli, anni, atti, abl, hil              | ри, Eli, ased, oli, eli, acs              |

### permuted_ctx, R lens

| word     | early                                       | mid                                          | late                                      |
|:---------|:--------------------------------------------|:---------------------------------------------|:------------------------------------------|
| suk      | changement, Suk, 另, Alejandro, Suz, rain    | changement, 神, ST, 二三, 관련하여, ility           | Suk, cession, cess, 盈, 二三, 清              |
| hu       | oku, hu, Chu, Lee, 不利, Chang                | hu, CH, Lee, 黎明, wu, Hu                      | Hu, hu, zh, Zhu, Pak, awei                |
| darakuna | Gust, tempor, earth, 还以为, 我行, adir          | Gust, 互相, 听闻, Kul, Kas, 自己                   | Lor, KU, يد, earth, 自己, Gust              |
| soca     | 那你, flip, control, Prop, afc, filesystem    | flip, 出面, 就是说, 是在, weisung, CO               | In, 건, IE, ğı, 明亮, ev                     |
| vu       | vu, 皆是, Henderson, 航, Castell, BER          | 燃气, Vu, vu, Freeman, С, 筑                    | Vu, Lambda, С, rop, oted, Lu              |
| telagaze | Proceed, coherent, mạnh, WS, 主席, 诚恳         | mạnh, 去, 主席, 姬, 想, 村                         | mạnh, zer, 沪, zy, AZ, сть                 |
| valure   | asure, UR, inf, conomics, В, urs            | asure, UR, e, hat, ye, of                    | psilon, au, e, asure, h, ye               |
| moku     | หลาย, посуды, лировать, χρήση, Suzuki, VERN | หลาย, Suzuki, лировать, 海鲜, yla, Fuk         | Aus, MO, yla, Oz, 十足, intosh              |
| tu       | puedes, 投机, 修建, आ, androidx, kayak          | आ, 现将, vec, сочетании, emphasis, aghan       | Tu, Tu, шения, tu, タ, руп                 |
| sadixi   | order, Bo, Che, попадания, Lone, emails     | comprende, order, emi, юще, 酮, mult          | yo, road, yan, руют, ца, ye               |
| lo       | โซ, 行事, ины, формирования, Bra, 差不          | โซ, ины, 索, 在执行, 意向, Angeles                 | Lo, Lo, LO, oney, LO, oped                |
| laxa     | etc, типо, 每日, 拽, orte, Boost               | orte, amiento, Boost, Verbind, 了一片, типо     | ющий, ющие, L, Ta, A, 公寓                  |
| hu       | aines, 牌, Chu, sab, 머니, ahaha               | aina, elder, gener, ainment, ؤ, INESS        | 董事, الت, elder, hu, tu, 祁                 |
| ji       | ackson, И, 南北朝, ارة, 筑牢, ji                 | И, ارة, 园林, о, 存款, и                         | о, j, upiter, ournals, casi, жение        |
| hu       | Chu, 正常的, Jarvis, CH, HA, ésped             | ؤ, Cha, Ya, nie, せず, Chu                     | bip, Suz, sapi, 纪, 日和, 更小                 |
| cin      | ε, ariant, ącego, كوريا, ә, costo           | च, ε, ariant, Mao, abol, ә                   | ning, cin, kin, uclear, 娱乐, 择             |
| na       | ihilation, 十分, utilus, bun, 出口, cls         | 十分, ighbors, 其, 启动, frag, qp                 | ught, NA, utilus, いう, иб, 十分              |
| F        | 真的太, الشه, ULA, 偷袭, menangkap, 当然要          | 堪, спин, духов, ival, 君, 不满                  | James, ulle, gamma, 藉, jal, x             |
| Dobari   | horizontal, Et, hàm, С, Lock, 好看            | Et, Lock, ضا, horizontal, hurst, etal        | nhiêu, keiten, 事务所, 十足, 们都, opsis         |
| hu       | Bh, bh, 印度的, thinkable, Shapiro, awei       | Bh, bh, Kumar, 印度的, centr, 印度                | Zhu, Zhang, sapi, Jin, kinson, elder      |
| puko     | antico, ettle, 警戒, alcanza, 哪裡, climate     | expand, encoding, 警戒, antico, 了一条, della     | Rico, ettle, ceph, ordinated, 了一张, 糸      |
| vah      | Bh, BH, saf, érint, ydro, самих             | s, ydro, к, ih, U, ram                       | s, h, endoth, rt, ram, sa                 |
| ro       | hat, ль, 北面, yd, 相比之下, hr                   | ль, yx, eb, hat, ez, TOR                     | Ro, Ros, RO, ro, ロ, 万象                    |
| hu       | 我们也要, Jarvis, 正常的, ésped, Santos, 实践活动      | ullets, devam, 更佳, Biz, ordan, давайте       | cin, ini, ци, Jin, Kin, kin               |
| telagaze | coherent, Fac, Gibbs, Cas, instrumental, 间的 | inverse, Strait, Pierce, 询, 火车, ایی          | velocity, vas, valuation, 电压, velocity, υ |
| vah      | самих, Hansen, Young, saf, EH, end          | undy, 退缩, Hansen, 胡锦涛, ქ, ging               | s, endoth, san, rh, 着, sa                 |
| na       | utilus, umann, 绿色的, uyễn, Ze, 十分            | umann, 小明, Gegen, ihilation, 预防, Yorker      | ught, icted, мот, 药的, utilus, ظر          |
| kobala   | 西安, aysia, Бу, sesuatu, льность, Jenkins    | Бу, льность, sesuatu, Jenkins, льности, olic | υ, ugh, sesuatu, ughter, كن, льности      |
| darakuna | earth, 绳索, CN, 注目, 我行, Π                    | 注目, 绳索, 及利息, 最为, 匈, šk                       | sosial, 사회적, 社会, 社會, sozialen, 社会中        |
| e        | ileen, 批准, ither, E, toda, сп               | ither, сп, ileen, 批准, jsou, loro             | levation, ileen, pon, jection, 物资, 舱      |
| teli     | 지만, uae, 娅, ğini, utenant, enorm            | ବ, Nadu, Gol, 娅, ationship, enorm            | ationship, abor, actory, ବ, 多彩, 로         |

### permuted_ctx, S lens

| word     | early                                     | mid                                        | late                                 |
|:---------|:------------------------------------------|:-------------------------------------------|:-------------------------------------|
| suk      | Suk, suces, sukker, uk, suk, luk          | Suk, ruk, luk, дук, Suit, buk              | Suk, buk, ruk, Duk, yuk, Kuk         |
| hu       | hv, hu, hk, hk, HU, hu                    | hk, hu, HU, hw, hv, humidity               | hk, hs, hw, humidity, HU, Chu        |
| darakuna | eknek, كنا, вина, irea, clientela, зина   | eknek, вина, angkapan, oniques, kona, кома | 看守, вина, eknek, una, ngưng, unzione |
| soca     | oca, ecs, uja, uksesta, RCA, 社长           | 的公司, חה, ecs, coca, せば, 社长                 | oca, ecs, eca, coca, 社长, orta        |
| vu       | Vu, vu, Vu, vu, Vuex, Путина              | Vu, vu, Vu, vu, wu, ВО                     | Vu, Vu, vu, vu, VN, Vuex             |
| telagaze | aze, gaze, AZE, azes, nze, Gazette        | aze, AZE, eszt, gaze, itze, 燃气灶            | aze, AZE, Gazette, gaze, anze, Maze  |
| valure   | alue, values, VALUE, Trị, valore, 值的      | URRE, asure, ilere, erde, IRE, ulare       | asure, Aure, URE, юре, urre, aure    |
| moku     | oku, mogli, もり, 警察局, mohli, objectManager | oku, mů, Проек, หมายความ, otomy, mek       | mỏi, Módulo, oku, 博物館, mek, mů       |
| tu       | Ту, ту, tu, Tu, Tu, tu                    | Ту, tu, ту, Tu, 투, Tu                      | Tu, ту, Ту, tu, Tu, TU               |
| sadixi   | yi, imdi, Xi, idx, i, cli                 | directive, yi, izi, imdi, ки, зи           | yi, щи, ayi, imdi, ки, directive     |
| lo       | Lo, Lo, โล, Lot, Ло, lo                   | Lot, LO, Lo, Lo, Ло, ло                    | Lo, โล, Lo, ло, Ло, LO               |
| laxa     | xa, ALA, 想, 饶, Io, Jaya                   | exchange, Casa, amiento, ensa, allowed, 延展 | manga, ffa, alda, Sasha, XA, onda    |
| hu       | Huawei, hu, hu, hur, HU, Hu               | hur, hu, HU, hud, huri, hun                | hur, HU, hu, HU, hu, uhu             |
| ji       | ji, jy, iji, Ji, ジ, jit                   | jy, iji, ji, Ji, getInstance, jää          | Ji, ji, jy, aji, iji, JE             |
| hu       | hu, Chu, Chu, Huawei, hu, Hu              | Chu, hur, Chu, humidity, hu, Hut           | hu, hu, hur, humidity, Hindu, hut    |
| cin      | CIN, cin, cin, cin, Cin, GIN              | cin, CIN, cin, cin, Cin, цин               | cin, cin, CIN, cin, Cin, cinemat     |
| na       | ナ, НА, Na, НА, Na, NA                     | ナ, Nano, НА, НА, Na, 南山                    | ナ, نا, นา, NA, nai, НА               |
| F        | Ф, Ｆ, Ф, Fs, फ, फ                         | Ｆ, Ф, Pref, Ferdinand, фон, Fs             | xF, Ｆ, FFFFFFFF, cuff, Ф, ZF         |
| Dobari   | Bari, Sari, hari, adari, ARI, 무리          | Bari, Sari, Pari, 무리, Tari, زاری           | Bari, Sari, Pari, hari, 무리, lari     |
| hu       | Nhu, ヒ, ші, hun, thu, 煌                   | ثن, Nhu, Hindu, Ibu, Feuerwehr, огромный   | hur, helicopter, HU, 호주, HU, uhu     |
| puko     | Anto, uko, pto, Joko, уко, cko            | 预科, Picker, pico, Петро, Anto, Joko        | pico, Paso, poko, 预科, psico, poke    |
| vah      | vah, vah, Veh, Yah, Mah, şah              | vah, vah, wäh, vehículos, arah, Yah        | vah, vah, pah, sph, ovah, Pah        |
| ro       | โร, РО, ro, 羅, Ro, 罗                      | โร, yro, РО, ロ, 羅, РО                      | โร, РО, rojo, РО, Ro, yro            |
| hu       | hước, 휴, רו, Nuestro, Huawei, 슈           | hut, Hut, Huawei, hước, 護, Resume          | hut, Hut, 護, Henrique, 슈, 호주         |
| telagaze | aze, tage, nze, Mate, AZE, gaze           | 페이스, Maze, Stake, ezen, acie, 的夜晚          | Maze, gaze, zze, ezen, że, AZE       |
| vah      | vah, vah, Veh, เหย, vaik, ayah            | vah, vah, wych, 注册登记, ÁCH, ahren           | vah, vah, pah, ahren, yah, pah       |
| na       | ナ, НА, Na, Na, ナ, НА                      | ナ, Nano, НА, sana, bana, жна               | ナ, نا, นา, Naomi, НА, 呐              |
| kobala   | ala, topLeft, ALA, mala, kala, 相撞         | ala, mala, 宝龙, ALA, малыша, เบล            | enal, 宝龙, 年齡, ALA, Mala, ala         |
| darakuna | нные, eknek, 日間, كنا, unan, untain        | unan, untain, напо, kun, нные, 日間          | unan, Quận, untain, kana, urunan, 金の |
| e        | e, AE, ae, Е, Е, 에                        | AE, ee, エ, eee, Ei, ê                      | エ, ee, エ, Ei, e, AE                  |
| teli     | eli, eli, DLC, cli, Beli, tempList        | MEDI, cli, リティ, éri, CLI, 전시               | Tali, tél, eli, lili, Oli, тели      |

### english_ctx, logit lens

| word     | early                                                          | mid                                                            | late                                                             |
|:---------|:---------------------------------------------------------------|:---------------------------------------------------------------|:-----------------------------------------------------------------|
| Consider | Consider, Consider, consider, 考虑, consider, 考慮                 | Consider, Consider, một, 这样一个, diingat, Baths                  | ations, CASE, Cases, сначала, Case, dap                          |
| the      | simplest, 哥的, gravitational, two, 这样一个, eenvoudig              | Arr, 盈利, two, scenario, 菊, simplest                            | cases, equation, simplest, functions, equations, celebrated      |
| count    | count, count, Count, counts, Counts, Count                     | count, んですよね, 것인가, ings, DownLatch, erc                        | erc, DownLatch, enance, ering, чики, ings                        |
| that     | 你不, 人が, Ergebnis, Erik, hậu, 冥                                 | 你不, INC, کنیم, 零食, 甲乙双方, rapporti                              | arose, arises, resulted, includes, emerges, 包括了                  |
| the      | foregoing, ordinarily, Evening, بواسطة, orie, 伸缩               | ordinarily, fungus, 霓虹, originally, empirical, 计算机             | traditional, referring, greedy, specialized, Reference, official |
| grader   | difficulté, PCB, dificultades, 等环节, circuit, 和家庭               | 是怎样, 涉外, dará, funcionamento, ului, бат                        | produces, 実際, returns, returning, obtains, Actually              |
| will     | inevitably, majd, 都不会, neće, someday, nantinya                 | Сво, inevitably, imminent, 是怎样, effetti, nanti                 | produce, return, Return, returns, generate, Return               |
| return   | primitives, نتی, 以供, bankan, vably, berupa                     | versi, 送给, 为准, versões, 相声, своему                             | versus, 的情景, Suppose, olsun, Rather, Instead                     |
| the      | simplest, sheer, oretical, το, май, fois                       | もの, οποία, 不僅, includes, amely, 漆                              | Anzahl, number, número, Number, Number, number                   |
| program  | 程序, program, Program, program, programs, 程序的                   | 程序, 程序的, infatti, matic, Comput, tasked                        | matic, samples, Sample, sample, Sample, computes                 |
| samples  | samples, SAMPLE, sample, Samples, 取样, incomes                  | iid, 采集, inade, 我以, discret, strncpy                           | Function, Funktions, thesize, 采集, neighborhoods, ฟ               |
| the      | тан, fungsi, encountered, zos, Kampus, troublesome             | stiffness, slopes, eseguire, curves, slope, функции            | 函数, functions, function, функции, función, function              |
| values   | 值, values, 的值, 值的, trị, значение                               | trị, yno, 值, Kantor, values, 乌鲁木齐                              | của, trò, ของ, ของ, ituation, 域                                  |
| of       | وال, значение, 課, øl, 的值, predecessor                          | nomin, 空腹, функции, 不适合, 眺, aira                               | функции, 函数, Function, функция, função, функцию                  |
| F        | 议论, candidates, function, mapped, demanding, ln                | inat, Arche, функцию, 로그, власть, demean                       | Defined, definida, على, ค, 定义为, defined                          |
| on       | behalf, USS, 着色, ciales, 新时代文明实践, sangat                       | behalf, suatu, một, SAMPLE, специально, 采样                     | một, fixed, 固定的, Fixed, suatu, 固定                                |
| the      | investigated, boundaries, mapped, getragen, intersection, axis | explored, illuminated, investigated, intersection, relevant, 吼 | specified, following, interval, intervals, prescribed, 区间        |
| fixed    | fixed, Fixed, 固定的, fixed, FIXED, 固定                            | fixed, 固定的, fixed, template, указанных, FIXED                  | array, 밀, grid, estination, array, schedule                      |
| grid     | grid, lattice, grid, Grid, linspace, Grid                      | ampled, ファー, 认真组织, vertices, SAMPLE, 檢察                        | mentioned, shown, described, specified, outlined, 所示             |
| so       | الدينية, あって, ėl, 按一下, particulars, 므로                         | it, ерж, picking, zus, Sutton, we                              | let, imagine, it, there, suppose, effectively                    |
| on       | behalf, очень, وعلى, 任意, 很小的, oción                            | 时每, بالنسبة, 样, lees, 德智, очень                                | each, setiap, every, каждого, каждый, каждой                     |
| the      | stretches, 뜻, сет, пл, stretch, 网格                             | stretches, Blanch, importer, slightest, chords, investigated   | segments, edges, interval, intervals, left, occasion             |
| grader   | 与客户, 漯河, 和家庭, 与你, каф, 和你                                      | 的一致性, 与你, firmly, 的一致, 们的, 十八章                                 | side, Side, sisi, SIDE, 这边, sides                                |
| grid     | grid, grids, lattice, Grid, grid, Grid                         | 出会, model, 特点就是, размер, طاق, SUPER                            | there, There, There, 大约有, there, 就有                              |
| the      | 等处, 乌镇, 즐거, 조차, 情歌, 钩                                          | 痣, IGE, mêmes, 等处, 姥, fell                                     | 曲线, curve, 函数, curves, value, 함수                                 |
| count    | count, Count, counts, count, 카, Counts                         | enance, sums, stimmt, 치는, 眞, Anzahl                            | enance, adalah, erc, ialah, 是多少, будет                           |
| is       | omers, omer, avano, 刘老师, 只要我们, anford                          | bawang, believed, uzu, تط, omers, simptom                      | indeed, always, always, 必然, luôn, exactly                        |
| five     | Häuser, fold, 五, 六, omed, sore                                 | الأردن, 芪, clared, ظهار, 刘家, distinct                          | 而不是, 不是因为, distinct, distinct, وليس, chứ                         |

### english_ctx, J lens

| word     | early                                                                         | mid                                                             | late                                                            |
|:---------|:------------------------------------------------------------------------------|:----------------------------------------------------------------|:----------------------------------------------------------------|
| Consider | Contrast, Automobil, Particip, Wechsel, Introdu, CONTR                        | Contrast, まず, Betracht, трансформа, Cone, треуго                | まず, 먼저, Triangle, triangle, Case, zuerst                        |
| the      | respiratory, psychological, reconstruction, medical, depression, conservation | landscape, cylindrical, triangle, Thy, mitochondrial, spherical | aquatic, Schles, Baltic, equation, submarine, radial            |
| count    | شمار, getCount, ковка, 数量为, ванні, 清查                                         | DownLatch, ของการ, poč, شمار, count, getCount                   | erc, DownLatch, erv, ants, enance, ering                        |
| that     | 源于, 看出了, ciera, あげ, leveled, yı                                               | 源于, arose, ホ, Crowley, augmentation, leveled                    | arose, arises, 包括了, resulted, emerged, 来源于                      |
| the      | States, Huntington, Germans, brothers, Corm, Pow                              | Corporation, operator, Huntington, 公安机关, Gesellschaft, Shannon  | grinder, refinery, especialistas, manufacturer, broadcaster, 贪婪 |
| grader   | gebn, referee, Apprentice, coder, grading, overhaul                           | discriminator, premiered, яка, 실시, attr, gebn                   | produces, producen, producir, menghasilkan, produ, produ        |
| will     | 不會, Will, 山镇, 然后将, support, 将会                                                | Will, 将会, WILL, will, 예상, 不會                                    | produz, produce, Produce, 返回, 产生, 產生                            |
| return   | Retrieve, ACCEPT, RETURN, Return, 喜讯, Receive                                 | نتيجة, после, FROM, После, мест, Obtain                         | vs, olsun, versus, yaitu, Vers, Compared                        |
| the      | prime, 千葉, flames, 刺史, 一动不动, city                                             | number, prime, Anzahl, 总是不, tenth, count                        | Anzahl, number, aantal, number, antal, numero                   |
| program  | البرنامج, программа, программу, 程序的, Program, PROGRAM                         | Program, 程序的, программу, PROGRAM, البرنامج, Программа           | initializes, divides, sampel, collects, mẫu, matic              |
| samples  | Mẫu, 取样, 作业人员, Александра, samples, SAMPLE                                    | 采集, 取样, SAMPLE, UGINS, 面积约, biles                               | Func, функци, Funktions, функций, funk, Funk                    |
| the      | wave, storm, gradient, volume, waves, pole                                    | fn, 函数的, staircase, 陡峭, 함수, gradient                            | функций, funciones, Funktion, функцию, função, funções          |
| values   | VAL, getUrl, ставки, వ, воды, VAL                                             | values, of, VAL, Values, ของความ, VALUES                        | ของ, ของ, ของความ, of, của, of                                  |
| of       | Watkins, Dorf, Hof, 음, Menge, VOL                                             | Hof, Dorf, Watkins, 음, Vf, влага                                | функцию, функции, Funktion, Function, функций, Function         |
| F        | MF, BF, Fi, Vf, Fn, WF                                                        | Fn, Vf, WF, Pf, Lien, Sf                                        | 于一, 在不同, tại, 在不同的, على, θ                                      |
| on       | 부과, وعلى, 夜色, HN, angkapan, users                                             | 一个一个, místa, 网格, 村, اط, 부과                                      | 固定, 固定的, suatu, Fixed, 일정, 均匀                                   |
| the      | Sea, sea, 腹部, submarine, Baltic, spiral                                       | диапазо, 海域, 轴, 海滨, Ocean, cylindrical                          | interval, interval, 区间, intervalo, cylinder, range              |
| fixed    | ríg, 固定, OLID, Fixed, 匀速, 制服                                                  | 固定, Fixed, 固定的, fixed, FixedSize, Fixed                         | Ｘ, grid, grid, GRID, 网格, array                                  |
| grid     | 网格, grid, GRID, Grid, grids, discret                                          | 网格, Grid, grid, Columns, Mesh, Array                            | andet, span, 并在, 并, spanning, 並                                 |
| so       | み, 减少了, 再現, mismo, 不用担心, اصله                                                 | み, 就有了, 减少了, memset, 很快就, 情深                                    | оно, let, первую, 每当, its, let                                  |
| on       | وعلى, behalf, belül, 日上, Platt, 성과                                            | København, وعلى, Copenhagen, ør, 廊, 당연                          | mỗi, jedem, jedes, каждый, setiap, EACH                         |
| the      | sides, sea, surface, floor, Straße, streets                                   | 广场, edge, stretch, Beach, surface, plateau                      | outskirts, interval, vicinity, 範圍, segment, edge                |
| grader   | overse, gebn, overhaul, Apprentice, feeder, supervision                       | 赛场上, facility, facilities, 赛场, 模拟器, performances                | side, Side, sisi, Side, SIDE, Seite                             |
| grid     | grids, grid, 网格, GRID, Layout, Grid                                           | размеры, resized, floor, sized, 网格, Layout                      | terdapat, 就有, некоторые, sizes, 每天都有, cells                     |
| the      | Straße, карте, kõ, Strasbourg, 度假区, él                                        | smoothed, bridge, Blonde, distances, Nose, smooth               | curva, curve, 曲线, функцию, funções, fungsi                      |
| count    | شمار, COUNT, число, 数量为, getCount, COUNT                                      | شمار, Zahl, 数为, getCount, 比上年, đếm                              | ialah, adalah, wynosi, yra, rises, equals                       |
| is       | 达到, счёт, 但没有, puted, 面上的, bre                                                | счёт, чёт, doubled, favoured, greater, Dic                      | всегда, always, 常に, constant, greater, alltid                   |
| five     | fünf, 十五, 五百, 二十五, fün, Five                                                  | 和三, 之多, 十五, fün, пят, five                                      | 而不是, statt, 不是因为, 不同于, 而非, fold                                 |

### english_ctx, J++ lens

| word     | early                                                               | mid                                                     | late                                                          |
|:---------|:--------------------------------------------------------------------|:--------------------------------------------------------|:--------------------------------------------------------------|
| Consider | Wechsel, participant, Consider, Рассмотр, kasus, Kasus              | Consider, аналоги, рассмотрим, Wechsel, Betracht, ситуа | CASE, Cases, Case, системи, Case, zuerst                      |
| the      | thermal, hazardous, Thermal, physiological, molecular, evolutionary | landscape, Landscape, Lig, Thy, Baltic, fundamental     | equation, نظام, radial, spherical, 함수, Schles                 |
| count    | count, getCount, count, counts, totalCount, Cnt                     | Cnt, count, ของการ, count, DownLatch, getCount          | erc, DownLatch, 副县长, CNT, cnt, cnt                            |
| that     | 源于, 国庆节, που, 나, 在于, 把那                                             | augmentation, arose, 源于, 增殖, 来源于, increment             | arose, arises, 包括了, includes, emerges, arise                  |
| the      | 曹, 我们能够, 声, 부서, 的声音, poorest                                        | CORPORATION, COMPANY, Corporation, CITY, системе, 贵公司   | makers, refinery, factory, программа, manufacturer, programme |
| grader   | verifier, instructor, trainer, coder, registrar, simulator          | discriminator, frontend, destructor, dubbed, 又称为, idler | produces, obtains, Produ, producen, produ, produce            |
| will     | 预计, anticipate, 将会, จะ, sicuramente, WILL                           | Will, 将会, will, futura, 将在, nanti                       | produce, Produce, 产生, produz, 產生, 产出                          |
| return   | RETURN, RETURN, Return, Return, ettori, 带回                          | 虚假信息, RETURN, RETURN, garn, rtn, 給                      | versus, olsun, vs, instead, 而不是, вместо                       |
| the      | 之最, iteral, ultime, 规模最大, ciudades, 吞                               | includes, 之最, allest, ماع, Anzahl, multitude            | Anzahl, número, number, number, количество, Number            |
| program  | программу, 程序的, PROGRAM, Program, 程序, โปรแกรม                       | Program, PROG, Programa, PROGRAM, โปรแกรม, 程序的          | PROG, initializes, sampel, prog, explores, Programm           |
| samples  | SAMPLE, SAMPLE, 取样, 采样, Samples, Samples                            | SAMPLE, Sampling, 采样, SAMPLE, 取样, Sampling              | values, functionName, Samples, Samp, 函数, Sam                  |
| the      | 为患者, 这部, electrodes, участки, oldal, ymph                           | 函数的, 함수, 曲线的, staircase, funciones, 函数                  | Funktion, функций, функции, 函数, función, funciones            |
| values   | setValue, currentValue, trị, maxValue, getValue, Value              | values, setValue, setValue, Values, Value, VALUES       | ของ, của, ของ, of, της, of                                    |
| of       | 心旷神怡, влага, salts, 劇場, koje, völ                                   | 함수, Expr, Hof, Bach, Watkins, Zoe                       | функции, функцию, функция, 函数, функций, fungsi                |
| F        | VF, MF, PF, BF, Fn, Fs                                              | Fn, Ф, Func, FUNCTION, Fn, func                         | บน, xF, 在不同的, на, على, 在不同                                    |
| on       | وعلى, onData, 特拉, on, On, บน                                        | وعلى, on, 家村, onData, النقاط, On                        | 固定, 固定的, suatu, 均匀, 网格, grid                                  |
| the      | 弧, 甲板, 邮轮, 船上, Ships, 岸边                                            | 家长的, 弧, thuyền, widest, 世家, 艘                           | interval, 区间, interval, widest, intervals, domain             |
| fixed    | 固定, FIXED, 固定在, fija, Fixed, 固定的                                    | FIXED, Fixed, Fixed, FIX, 固定的, 固定                       | Fixed, FIXED, Fixed, array, 고정, FixedSize                     |
| grid     | 网格, grids, grid, GRID, Grid, GRID                                   | 网格, discret, Grid, grid, GRID, 网格员                      | mentioned, 并在, 并对, shown, 并同时, 并为                             |
| so       | polisi, ソ, Со, Со, soy, marco                                       | Со, ソ, soy, eso, isso, nhớ                              | let, оно, let, imagine, lets, it                              |
| on       | وعلى, 长廊, 不上, 面上, andon, ON                                         | وعلى, On, ON, ON, on, ON                                | EACH, occasions, setiap, mỗi, behalf, each                    |
| the      | وعلى, 그려, 第一线, 腹部, ле, 露台                                           | surface, vicinity, surface, edge, slopes, widest        | outskirts, segments, borders, edges, segment, interval        |
| grader   | feeder, simulator, notifier, facilities, rer, Seeder                | livest, provider, 来临之际, 设施的, dashboard, monitor         | Side, 的一侧, side, 侧, sisi, SIDE                                |
| grid     | 网格, grids, grid, GRID, Grid, GRID                                   | 尺寸为, coords, 尺寸, 网格, 尺寸的, размеры                       | Grid, Grid, there, terdapat, GRID, Grid                       |
| the      | 等处, 这些地方, 医者, 工人, mêmes, reprendre                                  | 表現, 该区, 这些地方, brano, 血色, 等地                             | 曲线, 曲线的, curves, curve, функция, 函数                           |
| count    | getCount, DownLatch, totalCount, 计数, count, count                   | getCount, count, Zahl, Anzahl, counts, đếm              | ialah, wynosi, yra, adalah, enance, είναι                     |
| is       | ностран, putation, heureusement, โมง, 然後, Breite                    | always, 无论如何, incre, 出货量, increased, effected           | always, Always, всегда, ALWAYS, always, 常に                    |
| five     | 五个, fünf, fün, cinque, пят, Five                                    | fün, пят, Five, cinque, five, 和三                        | 而不是, 而非, وليس, statt, 不是因为, chứ                               |

### english_ctx, R-bubskee lens

| word     | early                                                                  | mid                                                            | late                                                         |
|:---------|:-----------------------------------------------------------------------|:---------------------------------------------------------------|:-------------------------------------------------------------|
| Consider | Wechsel, participant, Kasus, Рассмотр, групи, Positioned               | زا, рассмотрим, Betracht, групи, Wechsel, Triangle             | CASE, Case, zuerst, ations, Cases, triangle                  |
| the      | electromagnetic, respiratory, epilepsy, thermal, physiological, gefähr | ligero, рассмотрим, inicialmente, spherical, Mariana, triangle | aquatic, equation, radial, bilateral, Wirkung, fungal        |
| count    | getCount, count, شمار, count, Cnt, 计数                                  | count, getCount, count, Cnt, жности, cnt                       | erc, DownLatch, enance, ering, erv, ancy                     |
| that     | 源于, arose, emerged, flowed, 在于, yı                                     | arose, 源于, 来源于, 的增长, augmentation, arises                      | arose, emerged, arises, 包括了, resulted, includes              |
| the      | einzelnen, rieved, poorest, youths, vezes, 我们能够                        | Gesellschaft, populace, operator, COMPANY, 運営, системе         | refinery, agit, Reference, especialistas, Refer, tradicional |
| grader   | verifier, coder, 退费, gebn, Reducer, instructor                         | Impl, 之称的, koli, GPC, mukaan, basada                           | Returns, RETURNS, produces, Returns, producen, produ         |
| will     | 不會, 将会, budú, будет, будут, sẽ                                         | 将会, 不會, Will, will, будут, 产生影响                                | 产生, 返回, Return, produce, produz, 回报                          |
| return   | 虚假信息, RETURN, Retrieve, phục, hối, 返                                   | نتيجة, colspan, после, ehren, akibat, После                    | vs, olsun, versus, Vers, 的情景, yaitu                          |
| the      | 之最, darkest, 千葉, 一动不动, 門市, weakest                                     | includes, basis, 不仅有, Anzahl, presence, 之最                     | Anzahl, количество, number, número, number, jumlah           |
| program  | программу, PROG, 程序, برنامه, 程序的, программа                            | Program, PROG, program, программу, 程序, 程序的                     | initializes, sampel, matic, Sample, PROG, mẫu                |
| samples  | SAMPLE, 取样, 采集, 王某某, 間で, Sample                                        | 采集, Sampling, 采, 取样, каждые, plings                            | values, функци, Func, functionName, Funktions, 价格在           |
| the      | oldal, widest, волны, volt, gradient, wave                             | 函数的, funciones, staircase, 함수, 関, oldal                        | función, funciones, функции, 函数的, функцию, функций           |
| values   | GetValue, setValue, వ, ставки, maxValue, ValueType                     | values, setValue, setValue, Values, Values, values             | ของ, ของ, của, of, ของความ, της                              |
| of       | Watkins, влага, koje, salts, Porto, governors                          | استعداد, Hof, 함수, Expr, 음, 계                                   | функции, функцию, Funktion, fungsi, функци, 函数               |
| F        | Fn, MF, VF, Fs, FH, BF                                                 | Pf, Fn, WF, Func, Fn, 江                                        | 在不同的, 在不同, 在一些, θ, theta, 于一                                 |
| on       | وعلى, 特拉, behalf, صات, belül, 帆布                                       | 网格, 特拉, وعلى, 采样, 连续的, 匀速                                      | 固定, 固定的, 均匀, suatu, 网格, uniform                              |
| the      | 甲板, Observatory, rivers, seab, 航线, sea                                 | axis, 螺纹, 邀请了, slopes, verge, 轴                                | interval, interval, intervalo, 区间, widest, domain            |
| fixed    | 固定, fija, Fixed, FIXED, 固定在, Fixed                                     | Fixed, Fixed, 固定, 固定的, fixed, fija                             | schedule, array, Ｘ, grid, array, grid                        |
| grid     | 网格, GRID, grids, ستا, gridColumn, grid                                 | 网格, irrig, inset, 间距, koordin, grid                            | 并在, specified, spanning, 并向, shown, 并同时                      |
| so       | 就有了, み, nên, 方便了, اصله, 很快就                                            | 就有了, み, nhớ, there, 깊이, лись                                   | оно, первую, let, let, nó, 必先                                |
| on       | وعلى, behalf, belül, וב, Ons, 特拉                                       | وعلى, 관심, 广场, 指定地点, atown, ør                                  | jedes, jedem, mỗi, каждый, EACH, setiap                      |
| the      | وعلى, coste, ле, streets, staircase, plateau                           | vicinity, outskirts, 그려, iphery, 範圍, widest                    | outskirts, 範圍, interval, segment, interval, intervalo        |
| grader   | coder, notifier, 们的, verifier, feeder, sortie                          | 来临之际, 设施的, provider, hosted, Canter, fleets                    | Side, 的一侧, side, sisi, SIDE, Side                            |
| grid     | 网格, grids, grid, rectangle, GRID, GIS                                  | 尺寸为, размеры, coords, 间距, 范围的, 网格                              | 就有, terdapat, there, некоторые, certaines, 大约有               |
| the      | coste, карте, 等场所, 效果和, 等处, widest                                     | coste, ideale, волосы, 建有, карте, brano                        | 曲线, curva, curve, fungsi, 曲线的, 函数的                           |
| count    | شمار, getCount, 计数, DownLatch, numar, đếm                              | getCount, Zahl, contare, شمار, number, numar                   | ialah, yra, rises, wynosi, adalah, enance                    |
| is       | DebugEnabled, puted, GIO, altitude, daq, altitude                      | devid, 增至, always, incre, 增加到, effected                        | always, Always, всегда, luôn, 常に, zawsze                     |
| five     | 五个, fünf, 五, 十五, cinque, Five                                          | пят, 十五, cinque, 和一, five, Five                                | 而不是, 不是因为, 而非, distinct, statt, 不等于                          |

### english_ctx, R lens

| word     | early                                                     | mid                                                                  | late                                                     |
|:---------|:----------------------------------------------------------|:---------------------------------------------------------------------|:---------------------------------------------------------|
| Consider | depart, Cs, Consider, Yi, attend, 乍                       | Yi, Consider, زا, Grant, Consider, Grant                             | ations, CASE, Cases, Case, Case, сначала                 |
| the      | electromagnetic, 之初, series, chemical, Lig, physiological | basics, dynamics, inicialmente, temperature, landscape, relationship | cases, case, equation, family, function, functions       |
| count    | erc, DownLatch, count, enance, συμμε, ings                | erc, enance, ergen, ings, count, sz                                  | erc, DownLatch, enance, чики, ering, ersh                |
| that     | emerged, flowed, 나, formerly, csv, ранее                  | emerged, arose, originated, 源于, 你不, formerly                         | emerged, arose, resulted, arises, includes, came         |
| the      | inexperienced, fearful, newly, 本身, youngsters, certa      | deceived, fungus, системе, newly, Cs, appreh                         | greedy, Reference, Refer, Reference, agit, traditional   |
| grader   | gebn, inspected, nltk, 和家庭, lừa, unner                    | ului, 您所, GPC, Impl, presenci, funcionamento                         | produces, returns, 実際, Returns, Returns, obtains         |
| will     | seront, generate, непременно, 不會, sicuramente, undergo    | 产生影响, seront, これから, бъде, generate, effetti                          | produce, return, generate, return, Return, Return        |
| return   | 虚假信息, 西部地区, Ria, 無料で, 诗集, indietro                        | 虚假信息, 기업의, omie, itorio, 超导, ائج                                     | versus, vs, olsun, 的那一刻, Vers, lorsqu                    |
| the      | entire, simplest, 本身, inability, smallest, whole          | jen, 것이다, oret, presence, eros, simplest                             | Anzahl, number, número, количество, amount, numero       |
| program  | program, program, programs, برنامه, matic, Program        | program, Program, program, 程序, called, برنامه                        | matic, Sample, creates, iter, sample, initializes        |
| samples  | aliqu, ようで, 听取, joints, 我以, gam                           | inade, discret, емая, aliqu, neighbourhood, 采集                       | Function, Funktions, функци, Daten, 函数, функцию          |
| the      | highest, myriad, oldal, coil, vùng, fungsi                | 函数, sinus, 함수, slope, function, curves                               | 函数, function, función, functions, функции, function      |
| values   | of, meters, trị, 卿, Amph, interpolated                    | positions, values, окружающей, of, expressions, trị                  | ของ, ของ, trò, của, of, ituation                         |
| of       | course, koje, interest, ය, entlichen, 卿                   | 函数, interest, 함수, presso, nomin, Interest                            | функции, Function, 函数, Function, функцию, função         |
| F        | AF, utility, Pajak, iasco, 当然要, وضى                       | func, John, 还有着, Function, function, Smith                           | Across, Defined, across, 在各个, defined, 在不同的              |
| on       | behalf, وعلى, 律己, ateau, 会员, einander                     | discrete, behalf, 采样, 匀速, contiguous, 但是这个                           | 固定的, sebuah, 网格, fixed, 匀速, suatu                        |
| the      | map, axis, fahrt, reconstructed, highest, edges           | axis, explored, length, vicinity, illuminated, intersection          | interval, 区间, specified, intervals, range, domain        |
| fixed    | 不變, fixed, perimeter, FIXED, numerical, inert             | fixed, Fixed, fixed, 固定的, Fixed, ada                                 | array, array, grid, schedule, positions, Grid            |
| grid     | ավ, spanning, cartesian, coordinates, 以免造成, perimeter     | irrig, ampled, spanning, discret, consisting, carbonate              | described, 並且, specified, outlined, specified, mentioned |
| so       | it, we, Abr, there, łącz, Reuters                         | it, we, первую, lots, Reuters, picking                               | let, imagine, it, its, there, 它                          |
| on       | behalf, وعلى, arrival, belül, сов, וב                     | behalf, arrival, windy, lees, وعلى, بالنسبة                          | each, setiap, каждый, every, каждого, jedes              |
| the      | 你这个, map, 我明白了, ле, stretches, brink                      | vicinity, slightest, edges, stretch, stretches, widest               | segments, edges, interval, segment, intervals, axis      |
| grader   | 们的, ublic, gebn, 和家庭, 的一片, program                        | 们的, 的一致性, LayoutInflater, ublic, 拨付, 非常重视                            | side, sisi, sides, SIDE, Side, Side                      |
| grid     | ավ, cartesian, overlay, area, rectangle, matrix           | overlay, size, visz, footprint, interd, preguntar                    | there, 就有, 大约有, terdapat, There, temos                   |
| the      | 靴, safest, وض, mêmes, الموافق, 表现为                        | 痣, inhabitants, Данные, terdapat, 表现为, seams                         | 曲线, curve, curves, 函数, function, function                |
| count    | ByExample, count, DownLatch, number, 봅니다, counts          | Zahl, enance, amounted, counts, count, uenta                         | enance, adalah, erc, ialah, becomes, rises               |
| is       | omer, dimensiones, もと, 动车, daq, 母的                        | omer, 棵树, genesis, 新车, figura, 英雄联盟                                  | always, Always, always, luôn, всегда, determined         |
| five     | строе, 和三, ABCDE, 羹, 道菜, เก                               | يجابية, iliated, distinct, anceled, ローン, 和三                          | 而不是, 不是因为, distinct, وليس, distinct, 而非                  |

### english_ctx, S lens

| word     | early                                                 | mid                                                      | late                                                                   |
|:---------|:------------------------------------------------------|:---------------------------------------------------------|:-----------------------------------------------------------------------|
| Consider | Consider, 考慮, consider, 可以考虑, Consider, considera     | 考慮, Consider, 可以考虑, 考虑, consider, Consider               | 考慮, consider, 可以考虑, 考虑, Consider, Consider                             |
| the      | The, рассмотрим, Consider, 试想, considerando, Consider | 试想, рассмотрим, 哥的, The, सर, nThe                        | Основные, 조의, unresolved, Основные, 단의, cenário                        |
| count    | count, counts, Counts, Counts, count, count           | counts, Counts, Counts, count, counts, COUNT             | count, COUNT, Counts, Count, counts, COUNT                             |
| that     | THAT, that, التي, bahwa, That, rằng                   | THAT, ktorá, Characteristic, ktoré, Thing, That          | THAT, That, that, WHICH, that, Quand                                   |
| the      | že, οποία, которую, implicated, будто, previously     | οποία, которую, koju, že, который, THAT                  | ethe, личный, historii, نتائج, specialized, методы                     |
| grader   | preter, ader, iler, 和老师, ixer, verifier               | discriminator, IDAS, bler, iembre, encargado, дера       | discriminator, Recorder, Predictor, encargado, omer, Ledger            |
| will     | WILL, 将会, будет, will, будут, Will                    | WILL, 将会, 才会, 将被, 為了, будет                              | 才会, 将会, WILL, 当他, 将要, خواهد                                            |
| return   | 返回, Returning, return, retorna, Return, RETURN        | toReturn, 的认可, Returning, prestation, giveaway, résultat | 返还, Returning, Returning, toReturn, torneo, 運費                         |
| the      | the, ethe, THE, The, THE, sheer                       | the, THE, ethe, largest, thed, THE                       | 包括了, largest, depiction, proliferation, culmination, THE               |
| program  | program, программа, 프로그램, programmi, Program, برنامه  | program, Programs, 프로그램, プログラム, programs, برنامه         | program, 프로그램을, プログラム, Програм, Programs, البرنامج                     |
| samples  | SAMPLE, Samples, samples, 样本, サンプル, 샘플                | Samples, SAMPLE, サンプル, sampled, samp, ampled             | Samples, SAMPLE, 샘플, sampling, sampel, Samples                         |
| the      | explores, THE, the, The, sampled, 사의                  | sampled, симптомы, stretches, explores, slopes, Sampling | suggestive, oureuse, erratic, gesamten, gesamte, formidable            |
| values   | значений, values, Values, VALUES, valeurs, values     | Values, значений, значения, idences, values, expressions | Values, значений, praises, values, níveis, aviors                      |
| of       | alleles, ของ, значений, содержание, Values, ของ       | Performing, ของ, của, CỦA, стоимости, أجهزة              | của, ของ, الطاقة, Performing, Của, باسم                                |
| F        | Ｆ, 楊, Ф, Fs, Ф, Vf                                    | фі, JTextField, Theta, Vf, CEF, Джо                      | ZF, Fs, Fs, フレ, CEF, JTextField                                        |
| on       | on, บน, บน, Trên, trên, USS                           | บน, บน, trên, وعلى, Trên, atop                           | وعلى, บน, atop, sebuah, occasion, shore                                |
| the      | boundaries, plotted, stretches, curves, vertices, 线上  | stretches, 坐上, otechnology, Trên, концентра, slopes      | stretches, following, appropriate, specified, otechnology, поверхности |
| fixed    | FIXED, fixed, Fixed, Fixed, 固定的, 固定                   | FIXED, fixed, Fixed, 固定的, 固定在, Fixed                     | fixed, FIXED, Fixed, Fixed, 固定, 固定的                                    |
| grid     | GRID, grid, grids, grid, Grid, Grid                   | GRID, Grid, grids, grid, grid, Grid                      | GRID, Grid, grids, Grid, grid, Grid                                    |
| so       | sodass, なので, so, があるので, takže, 므로                     | 绰, 顾名思义, soak, 해서, yes, なのか                              | そう, 二氧化硫, 顾名思义, so, ώστε, sov                                          |
| on       | on, وعلى, On, On, บน, On                              | وعلى, Ong, on, ON, On, บน                                | وعلى, オン, ON, 온, occasions, On                                         |
| the      | وعلى, stretches, 面上, Trên, vertices, on               | وعلى, Trên, stretches, unter, 在我们的, elson                | وعلى, τον, 和风险, сег, บน, 比如在                                           |
| grader   | checker, pdev, Shader, ceiver, ulator, ixer           | angler, cctor, cadrul, ompiler, 尽自己, ublisher            | imulator, Allocator, resenter, ordinator, ddl, adapter                 |
| grid     | GRID, grids, Grid, GRID, Grid, 网格                     | GRID, grids, Grid, غد, LCD, grid                         | GRID, Grid, Grid, grid, Grid, grids                                    |
| the      | 等处, gdzie, kde, где, где, donde                       | quelles, 等处, ahol, caratterizzato, quels, gdzie          | 经常出现, LOWER, enthe, caratterizzato, ccording, intersections            |
| count    | counts, count, Counts, Counts, COUNT, counts          | counts, ccount, counts, Counts, getCount, đếm            | COUNT, ccount, count, đếm, counts, getCount                            |
| is       | 实际上是, 首先是, were, was, was, mesures                    | buys, 法是, 首先是, 实际上是, was, 치는                             | is, 首先是, 드는, 치는, 最后是, 确定为                                              |
| five     | five, خمسة, 有五, ５, five, fünf                         | five, 有五, vijf, ５, خمسة, pię                             | 有五, five, 五是, NĂM, pię, vijf                                           |

## Check: rank of an English word itself at its own position (english_ctx)

Rank among the 217519 display tokens, 1 is best, of the word's own token (any case) in the read at its last token. Median over the words of the English control sentence that are one display token.

| lens      |   early |   mid |   late |
|:----------|--------:|------:|-------:|
| logit     |      52 |  5602 |  31819 |
| J         |      73 |   285 |   6529 |
| J++       |       6 |     7 |    118 |
| R-bubskee |      57 |   218 |   7134 |
| R         |     155 |  1735 |  22479 |
| S         |       1 |     4 |      3 |

(26 words. Chance is about 108759.)

## Rank of the guessed English gloss at each Gaberil word

The gloss was written before any lens was run (src/gaberil/prompts.py GLOSS). Rank 1 is best. `own` = at the word in gaberil_ctx; `bare` = same word with no English context; `other word, same slot` = the slot holds a different Gaberil word (permuted_ctx); `other slots` = median rank of the same gloss at the other Gaberil words of gaberil_ctx.
SHOULD: if the coined word carries the meaning, `own` is far below `other word, same slot` and `other slots`. If only the context carries it, the three are alike.


### logit lens, mid band

| word     | gloss           |   own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |   429 |    371 |                    2258 |         28506 |
| hu       | the/it          | 15854 |   9977 |                         |          2557 |
| puko     | count/answer    | 52984 |  60341 |                   53879 |         34317 |
| vah      | that/which      | 32437 |  35048 |                    8539 |         18695 |
| teli     | will            | 38611 |  29536 |                   46555 |         69521 |
| suk      | return          | 14435 |   6888 |                    3571 |         18047 |
| tu       | to              | 17750 |  48522 |                         |         21252 |
| darakuna | work            |  4367 |  18295 |                    5836 |         14438 |
| hu       | the/it          |  2142 |   3538 |                         |          2557 |
| telagaze | samples/sampler | 29497 |  24295 |                   17493 |         12616 |
| hu       | the/it          | 23549 |  23063 |                         |          2557 |
| valure   | values/value    |    40 |    292 |                    1366 |         20290 |
| na       | of/at           | 11336 |   7635 |                         |          2956 |
| F        | F               |   819 |  22411 |                         |          5579 |
| moku     | on              |   509 |    145 |                    1946 |          1952 |
| hu       | the/it          | 11046 |   6309 |                         |          2557 |
| sadixi   | fixed           | 11748 | 111394 |                   33089 |         27652 |
| laxa     | grid            |  8797 |  37429 |                   30047 |         37767 |
| ro       | so              |   387 |    815 |                         |          9117 |
| hu       | the/it          | 11469 |    909 |                         |          2557 |
| laxa     | grid            | 17715 |  23677 |                    9229 |         37767 |
| na       | of/at           | 10822 |   3943 |                         |          2956 |
| ji       | that/its        |  2178 |   6523 |                   36105 |         21196 |
| puko     | count/answer    | 63112 |  44816 |                   12074 |         34317 |
| e        | is              | 12763 |  13098 |                         |         11764 |
| cin      | five            | 13040 |  13020 |                   82153 |         17889 |

### J lens, mid band

| word     | gloss           |    own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|-------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  | 118727 |  39864 |                    5905 |         69823 |
| hu       | the/it          |   6391 |  10071 |                         |         18499 |
| puko     | count/answer    | 139561 | 109924 |                   85804 |        123002 |
| vah      | that/which      |  52938 |  26160 |                    8052 |         42709 |
| teli     | will            |  85964 |  84211 |                   95515 |        122381 |
| suk      | return          |  75590 |  96812 |                    1502 |         38074 |
| tu       | to              |  51977 |  15222 |                         |         43735 |
| darakuna | work            |  54896 |  87623 |                    9094 |         62597 |
| hu       | the/it          |   3103 |   4183 |                         |         18499 |
| telagaze | samples/sampler |  82080 | 103060 |                  126188 |         92916 |
| hu       | the/it          |   6973 |   8926 |                         |         18499 |
| valure   | values/value    |     17 |      2 |                   31560 |         57862 |
| na       | of/at           |  50986 |  46939 |                         |         11991 |
| F        | F               |    272 |    772 |                         |         38302 |
| moku     | on              |  24249 |  28444 |                   12215 |         13874 |
| hu       | the/it          |   2938 |   1197 |                         |         18499 |
| sadixi   | fixed           |  37775 |  54399 |                  116979 |         86488 |
| laxa     | grid            |  51368 |  76446 |                  105780 |         84863 |
| ro       | so              |  12978 |   4879 |                         |         95939 |
| hu       | the/it          |   9210 |   2569 |                         |         18499 |
| laxa     | grid            |  74519 |  90308 |                  110102 |         84863 |
| na       | of/at           |  48942 |  26317 |                         |         11991 |
| ji       | that/its        |  63210 |  46178 |                   17431 |         24613 |
| puko     | count/answer    | 145345 | 156911 |                   45907 |        123002 |
| e        | is              | 119097 |  88317 |                         |         43250 |
| cin      | five            | 160938 | 174035 |                  102283 |         94989 |

### J++ lens, mid band

| word     | gloss           |    own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|-------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |  53372 |  10307 |                   31731 |         27922 |
| hu       | the/it          |   6307 |   6075 |                         |          8278 |
| puko     | count/answer    |  90832 |  70028 |                   27300 |         59394 |
| vah      | that/which      |  66161 |  59675 |                   11362 |         39979 |
| teli     | will            |  46330 |  64281 |                   28088 |         73531 |
| suk      | return          | 112373 | 121670 |                    2427 |         20064 |
| tu       | to              |   4195 |   2654 |                         |         18820 |
| darakuna | work            |  14954 |  19249 |                   27800 |         28792 |
| hu       | the/it          |  10390 |  24574 |                         |          8278 |
| telagaze | samples/sampler |  84606 |  63777 |                   62629 |         45983 |
| hu       | the/it          |  11445 |  17320 |                         |          8278 |
| valure   | values/value    |      1 |      1 |                   55223 |         56811 |
| na       | of/at           |  27825 |  27706 |                         |         14888 |
| F        | F               |     13 |     40 |                         |          7065 |
| moku     | on              |  11389 |  10483 |                    1739 |          5513 |
| hu       | the/it          |  10233 |   6380 |                         |          8278 |
| sadixi   | fixed           |  29167 |  39237 |                   69841 |         51700 |
| laxa     | grid            |  30427 |  60062 |                   94641 |         66407 |
| ro       | so              |   4106 |   6028 |                         |         30965 |
| hu       | the/it          |  48382 |  16202 |                         |          8278 |
| laxa     | grid            |  51146 |  84500 |                  147939 |         66407 |
| na       | of/at           |   4685 |   4449 |                         |         14888 |
| ji       | that/its        |  24179 |  26291 |                   12025 |         13849 |
| puko     | count/answer    |  83084 |  81076 |                   10404 |         59394 |
| e        | is              |  42570 |  54313 |                         |         18281 |
| cin      | five            |  96122 | 104032 |                   62369 |         39110 |

### R-bubskee lens, mid band

| word     | gloss           |    own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|-------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |  41290 |   7149 |                    8728 |         33364 |
| hu       | the/it          |   6408 |   2316 |                         |          5645 |
| puko     | count/answer    |  87353 |  62674 |                   39785 |         47689 |
| vah      | that/which      |  88672 |  65462 |                    9045 |         24797 |
| teli     | will            |  51724 |  52391 |                   37983 |         75812 |
| suk      | return          |  43480 |  64867 |                    1460 |         16610 |
| tu       | to              |  26722 |   6918 |                         |         21315 |
| darakuna | work            |  22326 |  32346 |                   12546 |         33014 |
| hu       | the/it          |   3490 |   6336 |                         |          5645 |
| telagaze | samples/sampler |  68239 |  46418 |                   65606 |         51483 |
| hu       | the/it          |  13086 |  12767 |                         |          5645 |
| valure   | values/value    |      4 |      4 |                   32649 |         39788 |
| na       | of/at           |  14482 |  13254 |                         |          4365 |
| F        | F               |     47 |     88 |                         |          5411 |
| moku     | on              |  16829 |  15051 |                    3758 |          5744 |
| hu       | the/it          |   8380 |   2021 |                         |          5645 |
| sadixi   | fixed           |  18734 |  34086 |                   70731 |         48416 |
| laxa     | grid            |  11918 |  29929 |                   37634 |         33624 |
| ro       | so              |   2413 |   1609 |                         |         27753 |
| hu       | the/it          |  12556 |   2347 |                         |          5645 |
| laxa     | grid            |  50771 |  71903 |                  109535 |         33624 |
| na       | of/at           |  17017 |   8751 |                         |          4365 |
| ji       | that/its        |  25756 |  26064 |                   14539 |         14016 |
| puko     | count/answer    | 117471 | 117157 |                   18622 |         47689 |
| e        | is              |  27804 |  31741 |                         |         11723 |
| cin      | five            | 105268 | 107975 |                   56666 |         42430 |

### R lens, mid band

| word     | gloss           |    own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|-------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |  13541 |  13783 |                   22184 |         48425 |
| hu       | the/it          |  24343 |  12871 |                         |          4433 |
| puko     | count/answer    |  63765 |  51059 |                   29397 |         41571 |
| vah      | that/which      |  54794 |  53943 |                    3022 |         23181 |
| teli     | will            | 112887 |  96110 |                   54622 |         94532 |
| suk      | return          |  20617 |  25854 |                    3466 |         16528 |
| tu       | to              |  31486 |  27720 |                         |         12276 |
| darakuna | work            |  23463 |  45382 |                   11248 |         28503 |
| hu       | the/it          |   2076 |  12414 |                         |          4433 |
| telagaze | samples/sampler |  46034 |  42611 |                   22656 |         28527 |
| hu       | the/it          |  13463 |  22482 |                         |          4433 |
| valure   | values/value    |     18 |     22 |                   10673 |         25326 |
| na       | of/at           |  15352 |   6773 |                         |          4372 |
| F        | F               |   6211 |   2488 |                         |          2596 |
| moku     | on              |    964 |   1278 |                     485 |          3626 |
| hu       | the/it          |  20018 |  11664 |                         |          4433 |
| sadixi   | fixed           |  19269 | 109547 |                   73452 |         33004 |
| laxa     | grid            |  12461 |  25227 |                   27348 |         37590 |
| ro       | so              |    836 |   1276 |                         |         17185 |
| hu       | the/it          |  28767 |   6935 |                         |          4433 |
| laxa     | grid            |  82398 |  60426 |                   67585 |         37590 |
| na       | of/at           |  11552 |   2349 |                         |          4372 |
| ji       | that/its        |   3066 |   5685 |                   11749 |         10539 |
| puko     | count/answer    |  56985 |  66560 |                    7209 |         41571 |
| e        | is              |  59861 |  33724 |                         |          8017 |
| cin      | five            |  98249 |  90040 |                  120010 |         56515 |

### S lens, mid band

| word     | gloss           |   own |   bare |   other word, same slot |   other slots |
|:---------|:----------------|------:|-------:|------------------------:|--------------:|
| Dobari   | good/again/now  |  1348 |   4945 |                   16620 |         20150 |
| hu       | the/it          | 17937 |  29412 |                         |         37269 |
| puko     | count/answer    | 87335 |  58684 |                   36200 |         28556 |
| vah      | that/which      | 81508 |  63220 |                    2698 |         31392 |
| teli     | will            | 36667 |  19981 |                  104428 |         71755 |
| suk      | return          | 40588 |  37818 |                   31365 |         15952 |
| tu       | to              |  4483 |   9962 |                         |         44977 |
| darakuna | work            | 20039 |  69388 |                   17068 |         30915 |
| hu       | the/it          | 24775 |  25001 |                         |         37269 |
| telagaze | samples/sampler | 25627 |  22863 |                  136538 |         49140 |
| hu       | the/it          | 20851 |  35423 |                         |         37269 |
| valure   | values/value    |    56 |     22 |                   10695 |         25179 |
| na       | of/at           |  9915 |   4713 |                         |         30495 |
| F        | F               |   103 |     33 |                         |         52410 |
| moku     | on              | 47481 |  41957 |                   32710 |         22689 |
| hu       | the/it          | 33547 |  21727 |                         |         37269 |
| sadixi   | fixed           |  1021 |   4269 |                   47821 |         55810 |
| laxa     | grid            | 39538 |  86111 |                  140331 |         49181 |
| ro       | so              |   246 |    197 |                         |         31990 |
| hu       | the/it          | 17859 |  18831 |                         |         37269 |
| laxa     | grid            | 22913 |  35689 |                   92383 |         49181 |
| na       | of/at           | 23931 |  13831 |                         |         30495 |
| ji       | that/its        | 23340 |  23437 |                   59705 |         22567 |
| puko     | count/answer    | 61834 |  36157 |                   10436 |         28556 |
| e        | is              |  5578 |   7056 |                         |         65371 |
| cin      | five            | 91534 | 104407 |                   63566 |         35170 |

### Median rank over the coined content words (function-like words left out)

| lens      | band   |   own |   bare |   other word, same slot |   other slots | own < other slots   |
|:----------|:-------|------:|-------:|------------------------:|--------------:|:--------------------|
| logit     | early  | 13072 |  26692 |                   24313 |         29462 | 11/15               |
| logit     | mid    | 13040 |  23677 |                   12074 |         21196 | 11/15               |
| logit     | late   | 11595 |  50114 |                   28344 |         22642 | 7/15                |
| J         | early  | 64946 |  65007 |                   43667 |         51863 | 6/15                |
| J         | mid    | 74519 |  84211 |                   45907 |         84863 | 7/15                |
| J         | late   | 29537 |  55598 |                   43578 |         56525 | 8/15                |
| J++       | early  | 53574 |  56438 |                   34833 |         49176 | 7/15                |
| J++       | mid    | 51146 |  60062 |                   28088 |         45983 | 6/15                |
| J++       | late   | 22933 |  42879 |                   39025 |         35821 | 10/15               |
| R-bubskee | early  | 45961 |  35429 |                   34429 |         40559 | 4/15                |
| R-bubskee | mid    | 43480 |  46418 |                   32649 |         33624 | 5/15                |
| R-bubskee | late   | 33459 |  43741 |                   28035 |         39749 | 8/15                |
| R         | early  | 35059 |  33657 |                   28748 |         36054 | 7/15                |
| R         | mid    | 23463 |  45382 |                   22184 |         33004 | 7/15                |
| R         | late   | 29683 |  53324 |                   25839 |         28842 | 5/15                |
| S         | early  | 41492 |  51266 |                   56492 |         45518 | 6/15                |
| S         | mid    | 36667 |  36157 |                   36200 |         30915 | 8/15                |
| S         | late   | 37328 |  34722 |                   46946 |         36747 | 8/15                |

## Does a read follow the word or its slot?

Cosine between the z-score reads of two positions, mean over pairs. permuted_ctx has the same slots as gaberil_ctx with the coined content words moved around.
Caveat: the same word ends in the same token, so `same word, other slot` is high at early depth for that reason alone.

| lens      | band   |   same word, other slot |   other word, same slot |   other word, other slot |   same word and slot, context removed |
|:----------|:-------|------------------------:|------------------------:|-------------------------:|--------------------------------------:|
| logit     | early  |                    0.72 |                    0.36 |                     0.19 |                                  0.83 |
| logit     | mid    |                    0.68 |                    0.51 |                     0.36 |                                  0.79 |
| logit     | late   |                    0.83 |                    0.59 |                     0.50 |                                  0.88 |
| J         | early  |                    0.93 |                    0.21 |                     0.20 |                                  0.98 |
| J         | mid    |                    0.81 |                    0.41 |                     0.30 |                                  0.93 |
| J         | late   |                    0.91 |                    0.72 |                     0.68 |                                  0.94 |
| J++       | early  |                    0.91 |                    0.36 |                     0.31 |                                  0.95 |
| J++       | mid    |                    0.84 |                    0.48 |                     0.40 |                                  0.92 |
| J++       | late   |                    0.90 |                    0.61 |                     0.58 |                                  0.94 |
| R-bubskee | early  |                    0.91 |                    0.43 |                     0.38 |                                  0.97 |
| R-bubskee | mid    |                    0.80 |                    0.55 |                     0.44 |                                  0.92 |
| R-bubskee | late   |                    0.91 |                    0.69 |                     0.66 |                                  0.94 |
| R         | early  |                    0.91 |                    0.38 |                     0.32 |                                  0.95 |
| R         | mid    |                    0.82 |                    0.58 |                     0.48 |                                  0.90 |
| R         | late   |                    0.89 |                    0.69 |                     0.64 |                                  0.91 |
| S         | early  |                    0.86 |                    0.25 |                     0.17 |                                  0.93 |
| S         | mid    |                    0.82 |                    0.31 |                     0.21 |                                  0.91 |
| S         | late   |                    0.88 |                    0.29 |                     0.22 |                                  0.91 |

## Summary: gaberil_ctx, mid band, top tokens per lens

| word     | gloss guessed before   | logit                                         | J                                                   | J++                                         | R-bubskee                               | R                                       | S                                                 |
|:---------|:-----------------------|:----------------------------------------------|:----------------------------------------------------|:--------------------------------------------|:----------------------------------------|:----------------------------------------|:--------------------------------------------------|
| Dobari   | good/again/now         | dobry, sr, docs, conseg, db, impul            | Sari, ć, Barbosa, Carrera, Wib, Usta                | Sari, Bari, Tür, ć, Novi, Yuri              | ć, Sari, ți, Bari, Osp, ğlu             | Maint, 유, Lock, Et, db, ć               | Bari, 悪い, dobry, arani, морковь, 방지               |
| hu       | the/it                 | Geneva, 认识, Basket, باش, 还是, Bild             | Wir, 匈牙, 匈牙利, Bu, Hungarian, Cha                    | 匈牙, 匈牙利, Magyar, Hung, Hungarian, magyar    | Wir, imu, TRAS, Hung, 匈牙利, 추            | ik, 认识, 切削, ctor, Op, 销售                | 휴, шу, Чу, Sono, huma, ใหม                        |
| puko     | count/answer           | вица, inheritdoc, Full, endure, Mor, 了一张      | raspberry, 驼, scooter, dildo, Uganda, cocaine       | yak, Kuk, Kok, 彝族, jango, Pok               | yak, ENDO, kud, kul, metu, jango        | 举世, inheritdoc, metu, OUNTRY, Ку, iseau | parquet, persecution, Anto, 锅中, 顽皮, piccolo       |
| vah      | that/which             | s, к, f, h, Bh, m                             | vah, Pah, vah, ULE, Lah, vå                         | vah, vah, veh, Mah, Wah, ovah               | vah, vah, 马云, Mah, mh, vä               | s, Č, к, Bh, Š, ih                      | vah, vah, Bah, واح, bah, abah                     |
| vu       |                        | 不料, represent, sich, elekt, arena, ส          | Vu, Vu, XU, vu, Feu, vu                             | vu, Vu, Vu, VV, vu, vv                      | vu, Vu, Vu, uu, VV, Га                  | 鸟, 不料, ส, За, 阿斯, 淇                     | Vu, vu, Vu, vus, wu, vu                           |
| kobala   | grader                 | Mend, CF, 西安, Full, ит, Coul                  | Sala, 면서, Colombo, 航空公司, Compra, 金砖                 | Pala, Sala, Bal, Bil, Copa, bale            | Khan, Yad, pecia, 金光, Guan, estre       | 西安, Jenkins, ит, unexpected, 邢, ade     | کالا, atable, を満た, completa, เบล, 비아              |
| teli     | will                   | 多彩, ibrary, دور, 感受, Kend, 青年                 | Furniture, radiator, wood, petrol, matka, furniture | Elet, Tiffany, Tiempo, Elek, Ebony, Elektr  | Elet, abl, WOOD, 家具, 供暖, электро        | wood, WOOD, Tel, 奥, Fot, wake           | eliti, lendi, EMI, リティ, kti, Pelle                |
| suk      | return                 | сед, QU, carga, CLU, news, 套                  | Sugar, Suk, kuk, duk, iei, 第一书记                     | Suk, suk, Suc, ruk, Sugar, SMK              | elight, awe, Suk, avsl, 户的, akad        | 而至, elight, 套, CEED, Brown, сед         | suk, Suk, سک, syk, supermarkets, speel            |
| tu       | to                     | 가요, tempo, det, 发展, FU, 延展                    | Tu, Tu, tu, Ту, tu, Btn                             | Tu, TU, Tu, Ту, tu, tu                      | Tu, tu, ト, ტ, Tu, tu                    | 가요, dj, vari, 尔克, 燃气, 高新                | Tu, Tu, tu, TU, Ту, TU                            |
| darakuna | work                   | 整齐, 다, 无锡, 整齐的, 自己, それぞれ                      | Guinea, Nigeria, Africans, Abdul, Jama, Lola        | Guinea, Ghana, Jama, Nigeria, frican, Niger | Abdul, Guinea, Sund, Kum, Kw, Niger     | 다, Kw, Abdul, earth, 勋, adorn           | 看守, предна, დან, kun, كنا, eknek                  |
| lo       |                        | side, Angeles, abide, ปาน, 猪, Det             | arco, Rio, โซ, 穆, Dav, ffset                        | Lola, Ло, Lov, LM, Leo, LO                  | фла, โซ, 穆, arl, 狮子, 韩国                 | Angeles, โซ, Dav, противо, фла, 穆       | Lot, โล, Lo, LO, Ло, Lo                           |
| soca     |                        | 轿, Man, 穿了, morph, учителей, Follow           | Peru, coca, 山西, Jorge, Ecuador, América             | coca, 社长, Ecuador, Peru, Spanish, Cabe      | coca, nightclub, Peru, oca, venez, Rica | morph, ETY, 轿, Vance, 了一条, Man          | coca, oca, 교사, RCA, ifica, 社长                     |
| hu       | the/it                 | ce, isa, Ce, sequent, Greg, 正常的               | bolo, Garuda, padre, malé, linh, priest             | Hindu, hu, Hu, bolo, Garuda, HU             | bolo, hh, malé, bito, mest, Garuda      | gener, ce, Cho, ichi, ؤ, メ              | hur, HU, hu, Hu, hb, هی                           |
| telagaze | samples/sampler        | is, ige, හ, 自己, ig, 进行                        | 이션, ĺ, zze, свети, aze, Firenze                     | aze, AZE, Gaz, AZ, ζ, gez                   | haute, zz, zy, amento, 栅, zer           | mạnh, ige, ig, 姬, 高的, ind               | aze, itze, gaze, 语言文学, Maze, ignite               |
| hu       | the/it                 | мер, Vish, 碼, ثن, せず, 되며                      | Garuda, Thánh, mala, koko, demi, Hu                 | Hindu, HU, Hun, Hau, Garuda, HH             | HH, Hindu, Garuda, Hun, lingam, malé    | Param, цом, ала, mary, mer, connected   | ヘ, ثن, ハイ, Ibu, Hust, Huawei                      |
| valure   | values/value           | asure, kì, indicative, ye, eager, шка         | она, ValueType, ві, financiële, aux, Werte          | value, 값을, valu, setValue, values, Werte    | korke, trị, bbe, value, values, 값을      | asure, UR, ur, of, e, ye                | URRE, urile, 態, bubble, urre, korke               |
| na       | of/at                  | 孩, 抖, 抑, pristine, 羁, son                     | ナ, คา, Herkunft, Rai, Cau, Dieta                    | ナ, Na, Nai, นา, Nase, Nou                   | ナ, son, 袁, sons, cla, Depuis            | son, 启动, respect, 足, spont, mens        | ナ, nai, Na, НА, НА, Na                            |
| F        | F                      | ival, честь, Load, راز, ینه, max              | Ф, Ф, Fn, Fi, HF, И                                 | Ф, Ф, Fs, Fn, Fn, PF                        | Ф, फ, フ, จ, Fs, FH                      | 波动, Load, Hook, الشه, спин, nergy       | фон, Ｆ, Ф, Fs, Pref, Ferdinand                    |
| moku     | on                     | Barr, Pou, Da, WH, χρήση, logarith            | Mushroom, mushroom, Guam, fountain, OU, trzy        | Mak, mac, McGu, 麦克, MacDonald, Maluku       | nour, Pou, petit, okane, quan, 旬        | Pou, 汁, χρήση, 旬, inc, replen           | Проек, oku, poko, 小屋, Roku, العلمي                |
| hu       | the/it                 | INF, 참, 拿, uli, 哉, Franz                      | Bh, Muh, Sah, Garuda, Ethiopian, fh                 | Hau, HU, Hun, Hu, heapq, Hue                | HH, Kh, Bh, Hu, KH, Sah                 | ini, Ste, Param, Dur, 哉, uli            | เฮ, Huawei, Ibu, UH, huv, Hust                    |
| sadixi   | fixed                  | nominated, 万的, empre, zamanda, yan, arriva    | Zi, ofi, Ci, Monti, Ponti, Adi                      | Xi, IDX, Xi, xi, ci, Zi                     | ci, Ci, Si, Zi, Chi, Cali               | zamanda, yan, الر, dental, 莫过于, Naz     | Drei, Xi, Medi, ayi, yi, arsi                     |
| laxa     | grid                   | 好人, っぱ, oding, 明媚, orta, 承德                   | ra, Ree, Ra, Ra, Ea, reforma                        | xa, xa, Vance, XA, Khal, lax                | Ma, ra, Hy, ma, y, Ra                   | 明媚, orte, orbit, типо, indh, Che        | exchange, schnelle, acha, Exchange, allowed, ensa |
| ro       | so                     | pause, 第十一条, 標, er, ban, o                    | ffset, phine, ea, hair, bra, vine                   | IRO, RIO, Ro, 睿, eiro, RO                   | hat, 伙伴, ez, vine, Rib, ea              | ez, ль, yx, east, oz, hat               | โร, РО, ロ, РО, RO, 羅                              |
| hu       | the/it                 | 更方便, Казахстан, 稼, Leib, Kardashian, contexts | ホ, fh, conseguiu, rez, Muh, Лу                      | ホ, hn, H, HU, HU, Hust                      | ホ, мали, Hud, fh, hn, KH                | 常常, ugging, 指派, 更佳, Một, 않으면            | Hud, Nuestro, loh, 아니면, нашему, huh               |
| kobala   | grader                 | ugh, 적, ading, sesuatu, 一词, 逃走                | reunion, Anita, nél, 되었다, 王家, Centrale              | Bowl, Lula, Bil, Boul, Sala, conjunction    | 되는, Cal, Cib, Jab, cal, estre           | sesuatu, Бу, ution, 的那, 되는, Cal         | 相撞, ляции, ibaldi, боле, 掉落, وصل                  |
| laxa     | grid                   | 更佳, 는지, követ, 两者, medicine, urls             | 兩者, kedua, opposite, beide, Kedua, 停止了              | ambas, beide, kedua, longa, Both, 兩者        | kedua, beide, ambas, 兩者, begge, Beide   | どちら, Both, begge, Both, 两者, medicine    | edge, edges, lice, beste, usta, aims              |
| na       | of/at                  | thơ, trò, matcher, ظر, pencari, гла           | ナ, Mara, Mona, Aleppo, Diego, Lana                  | ナ, Na, Son, son, Naomi, Nase                | ナ, Gegen, son, 跟前, hora, Na             | Gegen, 小明, 发起, 郑, гла, 贼                | ナ, НА, Na, НА, sana, ną                           |
| ji       | that/its               | com, j, f, re, Hopkins, z                     | jj, ji, 丶, Ji, 세포, jl                               | JI, ji, Ji, ジ, jy, Jez                      | jj, ji, Ji, jy, jl, ジ                   | j, cui, И, qu, elder, com               | ji, getInstance, iji, aji, Ji, 机理                 |
| puko     | count/answer           | mire, 七百, 的人和, 八月, toDate, 六百                 | Gong, Francois, Vinh, Yong, Poc, Bento              | Pek, Pinto, Pio, Poc, Pik, PON              | Rosso, šanās, Pek, Mendes, Magnum, Pio  | 七百, EDURE, ordinated, 範圍, 的一段, iseaux   | POINTER, Turbo, usco, seudo, Горо, RYPTO          |
| e        | is                     | op, ither, цию, contrario, toda, iou          | ileen, ee, eee, զ, děl, coe                         | ee, エ, Ea, AE, Ei, EO                       | ee, ileen, oe, cee, エ, EO               | ither, ileen, сп, 合, E, ئ               | ee, ē, AE, ê, eee, envelope                       |
| cin      | five                   | finger, remarks, Kelvin, 澈, Ronaldo, ockey    | cin, 大喝, CIN, 博物院, Cin, omas                        | cin, cin, CIN, CN, Cin, Cindy               | 大喝, cn, 澈, icles, AVIS, ucle            | ε, 广告, ihil, 澈, 豆豆, obre                | CIN, cin, cin, Cin, cin, 친                        |

run.md: /workspace/2026/gaberil/outputs/20261210T095224_02_lens_readout_Qwen3.5-4B/run.md
reads: /workspace/2026/gaberil/outputs/20261210T095224_02_lens_readout_Qwen3.5-4B/reads.jsonl
total 36s
