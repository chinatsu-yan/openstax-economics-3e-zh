# Round 2 Proofreading Log — Micro Slice 2 (`ch05`–`ch08`)

- **Editor**: `proof-m2` (Round 2 Senior Proofreading Editor)
- **Scope**: `translated_zh/ch05/` (5 modules), `translated_zh/ch06/` (4 modules), `translated_zh/ch07/` (6 modules), `translated_zh/ch08/` (5 modules) — **20/20 modules** proofread 100% line-by-side against `source_en/`.
- **Modified Chapter Slugs**: `ch05`, `ch06`, `ch07`, `ch08` (all 4 chapters; 15 of 20 modules modified; **41 surgical edits** total).
- **Baseline Scan Disposition (`progress/proofread_r2/scan_slices/micro_2.json`)**:
  - Baseline: **0E / 12W / 1I** (13 findings).
  - Fixed: **11W + 1I** (all 8 `math_bare_comma`, both `currency_sign_order`, 1 `unbalanced_cjk_punct`, and 1 `term_variant` INFO).
  - Documented upstream-source exception: **1W** (`broken_link_target` in `ch07/04_m63679.md:50` `[短期成本](#)` mirroring upstream OpenStax `[Costs in the Short Run](#)`), retained intact per `@coordinator` ruling #306 so `validate_translation.py --strict` stays 0E/0W (to be reclassified as INFO by `proof-verifier`).
- **Final Verification Status**:
  - `validate_translation.py --module <id> --strict`: **20/20 PASS (0 errors, 0 warnings)**.
  - `deep_proofread_audit.py --chapter <slug>`:
    - `ch05`: **0 errors, 0 warnings, 0 info**
    - `ch06`: **0 errors, 0 warnings, 0 info**
    - `ch07`: **0 errors, 1 warning (documented upstream `#` exception `m63679:50` per #306), 0 info**
    - `ch08`: **0 errors, 0 warnings, 0 info**

---

## Chapter 5 (`ch05` — 弹性): 5/5 Modules Audited, 14 Edits

### `translated_zh/ch05/01_m63915.md` (`m63915`, 5.0 弹性简介) — 2 edits
1. **L23 (Terminology / Flow)**: `这家成立 18 年的公司的客户会作何反应？` → `这家成立 18 年的企业，其客户会作何反应？` (aligns `firm` → `企业` and removes nested `的……的`).
2. **L37 (Style)**: `是一个衡量某一变量对另一变量变动的反应敏感程度的经济学概念。` → `是一个经济学概念，用来衡量某一变量对另一变量变动的反应敏感程度。` (unwinds long pre-modifier).

### `translated_zh/ch05/02_m63916.md` (`m63916`, 5.1 需求价格弹性与供给价格弹性) — 6 edits
3. **L23 (Style)**: `我们可以将弹性有效地划分为三大类` → `我们可以方便地将弹性划分为三大类` (replaces translationese `有效地` for "usefully divide").
4. **L66 (`#eip-188`, `math_bare_comma` WARN)**: Wrapped bare thousand commas in display KaTeX: `3,000` / `2,800` / `2,900` → `3{,}000` / `2{,}800` / `2{,}900`.
5. **L111 (`#eip-917`, `math_bare_comma` WARN)**: Wrapped bare thousand commas in display KaTeX: `1,600` / `1,800` / `1,700` → `1{,}600` / `1{,}800` / `1{,}700`.
6. **L147 (`#eip-883`, `math_bare_comma` WARN)**: Wrapped bare thousand commas in display KaTeX: `13,000` / `10,000` / `3,000` / `11,500` → `13{,}000` / `10{,}000` / `3{,}000` / `11{,}500`.
7. **L165 (Economics Clarity)**: `供给量的变动百分比大于 1% 的价格变动幅度` → `价格每变动 1%，供给量的变动百分比将大于 1%` (clearer interpretation of $E_s > 1$).
8. **L171 (Precision)**: `斜率是沿曲线各单位的变动率` → `斜率是沿曲线的单位变动率` (accurate rendering of "rate of change in units along the curve").

### `translated_zh/ch05/03_m63917.md` (`m63917`, 5.2 弹性的极端情形与恒定弹性) — 0 edits
- Full line-by-line audit + SVG label cross-check (`CNX_Econ_C05_016.svg` & `CNX_Econ3e_C05_017.svg`) confirmed 100% accuracy and coordinate parity.

### `translated_zh/ch05/04_m63925.md` (`m63925`, 5.3 弹性与定价) — 2 edits
9. **L85 (Faithfulness / Economics)**: `以至于即便在场馆坐满之前，门票需求也始终缺乏弹性。` → `以至于直到场馆坐满为止，门票需求依然缺乏弹性。` (faithfully renders "inelastic right up to the point where the arena is full").
10. **L257 (Problem 31, Terminology)**: `非技能劳动力` → `非熟练劳动力` (x2; canonical Chinese economics term for "unskilled labor").

### `translated_zh/ch05/05_m63929.md` (`m63929`, 5.4 价格以外领域的弹性) — 4 edits
11. **L55 (Style / Idiomatic Chinese)**: `劳动供给工资弹性通常相当富有弹性……其劳动供给工资弹性则相当缺乏弹性` → `劳动供给对工资通常相当富有弹性……其劳动供给对工资则相当缺乏弹性` (eliminates tautological `弹性……富有/缺乏弹性`).
12. **L67 (Style / Idiomatic Chinese)**: `储蓄对利率的弹性似乎相当缺乏弹性` → `储蓄对利率似乎相当缺乏弹性` (same tautology cleanup).
13. **L113 (`#eip-616`, `math_bare_comma` WARN)**: `-600,000` (x2) → `-600{,}000` (x2) in Netflix elasticity display LaTeX.
14. **L163 (`#fs-idp41054912`, Q33 Solution, `math_bare_comma` WARN)**: `38,000` / `25,000` → `38{,}000` / `25{,}000` in display LaTeX.

---

## Chapter 6 (`ch06` — 消费者选择): 4/4 Modules Audited, 7 Edits

### `translated_zh/ch06/01_m63895.md` (`m63895`, 6.0 消费者选择简介) — 1 edit
15. **L34 (Terminology Precision)**: `力求在有限预算内获得最大收益` → `力求让有限预算发挥最大价值` (avoids conflating consumer utility/value with firm revenue `收益`).

### `translated_zh/ch06/02_m63893.md` (`m63893`, 6.1 消费选择) — 2 edits
16. **L44 (STYLE_GUIDE §4.2 / KaTeX Safety)**: `（$56 / $7 = 8）` and `，$56 / $14 = 4` → `（56 美元 / 7 美元 = 8）` and `，56 美元 / 14 美元 = 4` (removes 4 bare `$` currency signs in prose).
17. **L360 (Table 6.9, Q2 Solution, Typography)**: `300/40 =7.5` → `300/40 = 7.5`.

### `translated_zh/ch06/03_m63894.md` (`m63894`, 6.2 收入与价格变动如何影响消费选择) — 3 edits
18. **L55 (Fig 6.5 legend, Typo)**: `Housing prices rises` (x2) → `Housing price rises`.
19. **L71 (Clear It Up, Translationese)**: `拥有相同的构成或相同的偏好` → `拥有相同的性情或偏好` (accurate translation of "same makeup").
20. **L73 (Clear It Up, Flow)**: `由一男一女组成父母的家庭` → `由男女双亲组成的家庭`.

### `translated_zh/ch06/04_m63892.md` (`m63892`, 6.3 行为经济学：消费者选择的另一种分析框架) — 1 edit
21. **L51 (Fig 6.6 caption, Statistical Precision)**: `全美平均周薪中位数为 815 美元` → `全美周薪中位数为 815 美元` (removes statistical oxymoron `平均……中位数`).

---

## Chapter 7 (`ch07` — 生产、成本与行业结构): 6/6 Modules Audited, 12 Edits (+1 Upstream Exception)

### `translated_zh/ch07/01_m63680.md` (`m63680`, 7.0 生产、成本与行业结构简介) — 1 edit
22. **L34 (`term_variant` INFO)**: `（又称厂商或公司）` → `（又称生产者或公司）` (eliminates cross-chapter variant `厂商` and faithfully matches `source_en` `(or producer or business)`).

### `translated_zh/ch07/02_m63677.md` (`m63677`, 7.1 显性成本与隐性成本、会计利润与经济利润) — 3 edits
23. **L114 (Q1 Solution, STYLE_GUIDE §4.2 & Punctuation)**: `$1,000,000 − ($600,000 + $150,000 + $200,000) = $50,000（50,000 美元）` → `1,000,000 美元 −（600,000 美元 + 150,000 美元 + 200,000 美元）= 50,000 美元`.
24. **L128 (Q2 Solution, STYLE_GUIDE §4.2)**: `$50,000 − $30,000 = $20,000（20,000 美元）` → `50,000 美元 − 30,000 美元 = 20,000 美元`.
25. **L205 (Glossary `private enterprise`, Style)**: `由私人个人拥有并经营企业的经济制度` → `由私人拥有并经营企业的经济制度`.

### `translated_zh/ch07/03_m63678.md` (`m63678`, 7.2 短期生产) — 0 edits
- Full line-by-line audit verified (`variable` → `变量` preserved per `canonical_glossary.json`, Table 7.2 TP/MP calculations and `[译注]` verified).

### `translated_zh/ch07/04_m63679.md` (`m63679`, 7.3 短期成本) — 6 edits + 1 documented exception
- **Documented Upstream-Source Exception (`L50`, `broken_link_target` WARN)**: `[短期成本](#)` retained intact per `@coordinator` ruling #306 to preserve 1:1 link parity with `source_en/ch07/04_m63679.md:50` (`[Costs in the Short Run](#)`) and maintain `validate_translation.py --strict` 0E/0W.
26. **L124 (STYLE_GUIDE §4.2)**: `2 × $80 = $160` / `$160 + $160 = $320` → `2 × 80 美元 = 160 美元` / `160 美元 + 160 美元 = 320 美元`.
27. **L173 (`[译注]`, STYLE_GUIDE §4.2)**: Replaced 7 bare `$` signs with `美元` (`240 美元 / 16 = 15.00 美元` ... `80 美元 / 16 = 5.00 美元`).
28. **L175 (STYLE_GUIDE §4.2)**: `$320 / 40 = 8 美元/次` → `320 美元 / 40 = 8 美元/次`.
29. **L177 (STYLE_GUIDE §4.2)**: `$400 / 80 = 5 美元/次` → `400 美元 / 80 = 5 美元/次`.
30. **L181 (Clear It Up, STYLE_GUIDE §9.1)**: `将 ATC “拉低”` → `将 ATC“拉低”` (removes stray space before fullwidth quote).
31. **L205 (Clear It Up, STYLE_GUIDE §4.2)**: `$320 / 40 = 8 美元` → `320 美元 / 40 = 8 美元`.

### `translated_zh/ch07/05_m63681.md` (`m63681`, 7.4 长期生产) — 0 edits
- Full line-by-line audit verified (Tables 7.12–7.13, `[译注]`, Q21 solution verified).

### `translated_zh/ch07/06_m63682.md` (`m63682`, 7.5 长期成本) — 2 edits
32. **L169 (Bring It Home — Amazon, Faithfulness)**: Removed unprompted parentheses around `如今，亚马逊已在加利福尼亚州、俄勒冈州和华盛顿州开设了实体零售店……`.
33. **L245 (Q26 Solution, Precision / Flow)**: `预计长期内至少会有 1 家企业退出市场，且至少还有 1 家企业将陷入苦苦挣扎。` → `预计长期内会有 1 家企业退出市场，且至少还有 1 家企业将苦苦挣扎。`.

---

## Chapter 8 (`ch08` — 完全竞争): 5/5 Modules Audited, 8 Edits

### `translated_zh/ch08/01_m63797.md` (`m63797`, 8.0 完全竞争简介) — 0 edits
- Full line-by-line audit verified (all acreage conversions, terminology, and links verified).

### `translated_zh/ch08/02_m63837.md` (`m63837`, 8.1 完全竞争及其重要意义) — 0 edits
- Full line-by-line audit verified (four conditions, price-taker mechanics, long-run zero economic profit verified).

### `translated_zh/ch08/03_m63906.md` (`m63906`, 8.2 完全竞争企业如何做出产出决策) — 5 edits
34. **L63–64 (Table 8.1, `currency_sign_order` WARN x2)**: `$−110` → `−$110`; `$−235` → `−$235`.
35. **L219 (`unbalanced_cjk_punct` WARN)**: Fixed misused CJK closing quotes as double primes: `点 E” （高）` → `点 E''（高）`, `点 C” 表示` → `点 C'' 表示`, `点 C”、` → `点 C''、`.
36. **L276, L279, L282 (Table 8.5, `math_bare_comma` WARN x3)**: Wrapped thousand commas in display KaTeX (`10{,}000`, `15{,}000`, `20{,}000`, `5{,}000`).
37. **L458 (Work It Out Step 7, `[译注]` Style)**: Unnested `[译注]` cleanly outside parentheses: `平均可变成本（16.40 美元）[译注：原书此处误印为 16.40 美元，按表 8.8 与表 8.11，产量为 5 时的 AVC 应为 80 / 5 = 16.00 美元]`.
38. **L548 (Q11 Solution, Economics Collocation)**: `企业的个别供给曲线减少并向左移动。` → `企业的个别供给减少，其供给曲线向左移动。` (fixes `曲线减少`).

### `translated_zh/ch08/04_m63836.md` (`m63836`, 8.3 长期内的进入与退出决策) — 1 edit
39. **L51 (Formatting Parity)**: Removed unprompted bolding `**与先前完全相同的市场价格**` → `与先前完全相同的市场价格`.

### `translated_zh/ch08/05_m63896.md` (`m63896`, 8.4 完全竞争市场的效率) — 2 edits
40. **L63 (Bring It Home, Unit Precision)**: `小麦亩产较低` / `改种亩产更高的玉米` → `小麦每英亩单产较低` / `改种每英亩单产更高的玉米` (eliminates unit conflation between Chinese `亩` and `英亩`).
41. **L84 (Q36 Solution, Style)**: `且/或` → `或` (removes `and/or` translationese).
