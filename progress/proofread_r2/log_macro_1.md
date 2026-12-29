# Round 2 Proofreading Log — Slice `macro_1` (`ch19`–`ch22`)

- **Editor**: `proof-mac1` (Round 2 Senior Macroeconomics Proofreading Editor)
- **Date**: 2026-12-29
- **Scope**: 4 chapters, 22 modules (`ch19`: `m63717`, `m63719`, `m63724`, `m63727`, `m63733`, `m63734`; `ch20`: `m64104`, `m64111`, `m64108`, `m64112`, `m64102`; `ch21`: `m64096`, `m64100`, `m64092`, `m64090`, `m64098`; `ch22`: `m64150`, `m64146`, `m64154`, `m64156`, `m64139`, `m64138`)
- **Forensic Baseline (`scan_slices/macro_1.json`)**: 0E / 26W / 13I (39 total findings: `math_bare_comma` ×3 in `m63719`; `unit_style_billion` ×11 across `m63719`/`m63724`/`m63727`; `unit_style_million` ×23 across `m63733`/`m64100`; `broken_link_target` ×2 upstream empty `#` self-links in `m64108:232` & `m64154:107`).
  - **Resolved**: **37 / 39** findings completely eliminated (all 3 `math_bare_comma`, all 11 `unit_style_billion`, and all 23 `unit_style_million` — 24W + 13I cleared to 0).
  - **Documented Upstream `#` Exceptions (per Coordinator ruling #306)**: **2 / 39** (`ch20/03_m64108.md:232` `[劳动生产率与经济增长](#)` and `ch22/03_m64154.md:107` `[如何衡量生活成本的变化](#)`) kept intact to preserve 1:1 link parity with `source_en/` and `validate_translation.py --strict` 0E/0W.
- **Total Surgical Edits**: **37 surgical edits** across **15 modified modules** (7 modules audited line-by-line against `source_en/` and verified clean with 0 edits needed).
- **Modified Chapter Slugs**: `ch19`, `ch20`, `ch21`, `ch22`
- **Final Verification Status**:
  - `scripts/validate_translation.py --module <id> --strict`: **22/22 PASS (0 errors, 0 warnings)**
  - `scripts/deep_proofread_audit.py --chapter <slug>`:
    - `ch19`: **0 ERROR, 0 WARN, 0 INFO**
    - `ch20`: **0 ERROR, 1 WARN, 0 INFO** *(sole WARN = ruled upstream `#` link `m64108:232`)*
    - `ch21`: **0 ERROR, 0 WARN, 0 INFO**
    - `ch22`: **0 ERROR, 1 WARN, 0 INFO** *(sole WARN = ruled upstream `#` link `m64154:107`)*
  - **Macro Redline Grep (`ch19`–`ch22`)**: 0 hits for `粘性`, `真实 GDP/工资/利率`, `死重损失`, `排挤/拥挤效应`, `相对优势`, `价格天花板/地板`, `规模效益`, `机遇成本`, `下沉成本`.
  - **L2 SVG Cross-Check (`media_zh/CNX_Econ3e_C20_006.svg`, `C21_006.svg`, `C21_013.svg`, `C21_014.svg`, `C21_015.svg`)**: All 5 L2 figures verified 100% aligned with `<strong>图中符号说明：</strong>` legends and axis/curve labels.

---

## Summary by Issue Category

| Category | Edit Count | Representative High-Impact Fixes |
| :--- | :---: | :--- |
| **Forensic Unit Conversion (`十亿`/`百万` → `万`/`亿`/`万亿`)** | 10 | Cleared all 11 `unit_style_billion` (`m63719`, `m63724`, `m63727`) and all 23 `unit_style_million` (`m63733`, `m64100`) findings across prose, `alt` attributes, `Table 21.1`, Work It Out equations, and Self-Check solutions per `STYLE_GUIDE.md` §4.1. |
| **KaTeX Math Formatting** | 1 | Fixed all 3 `math_bare_comma` warnings in `m63719` Work It Out display equations (`4{,}000`, `1{,}200`, `1{,}000`, `5{,}600`) and standardized math minus sign (`-200\text{ 亿美元}`), plus used `{,}` in converted `m64100` Work It Out fractions. |
| **Chinese Multiplier Precision (`增至原来的 N 倍` vs `增加了 N 倍`)** | 5 | Fixed mathematically imprecise `增长了 N 倍` phrasings where ratios are $N\times$ rather than $(N+1)\times$: `m63724` (38.5× nominal GDP), `m63727` (~20× real GDP since 1930), `m64092` (4.26× U.S. population 1900–2017), `m64146` (9.32× hourly wage & 12.54× per capita GDP 1970–2021), `m64139` (9.32× hourly wage & ~8× CPI). |
| **Macroeconomics Concept & Terminology Precision** | 11 | `m63719` `primarily by businesses` (`主要面向企业进行的` → `主要由企业进行的`); `m64108` distinguished `GDP per worker` (`每名劳动者的 GDP（劳均 GDP）`) from `GDP per capita` (`人均 GDP`); `m64090` (×7) & `m64139` (×1) unified `flexible/inflexible wages` to `工资具有伸缩性`/`工资缺乏伸缩性`/`工资伸缩性` to avoid confusion with microeconomic price elasticity; `m64111` unified `实际人均 GDP`. |
| **Factual Fidelity, Prose Polish & `[译注]` Style** | 10 | `m63734` fixed decade logic (`2000 年代之后的第二个十年` → `21 世纪第二个十年（2010 年代）`) and `spending on travel` (`差旅消费` → `旅游消费`); `m63719` `roughly updated` (`全面更新` → `大致更新`) & callout title quotes; `m63733`, `m64108`, `m64092`, `m64102` standardized `[译注：...]` style and faithful source parity; `m64102` smoothed `10 倍富裕` translationese; `m64146` converted prose `$5.00 + ...` to `5.00 美元 + ...`; `m64156` added thousand comma in `alt` (`3,500%`); `m64138` naturalized `大流行` → `疫情`/`新冠疫情`. |

---

## Chapter-by-Chapter & File-by-File Itemized Log

### 1. `ch19` — 第 19 章《宏观经济学视角》 (6/6 modules audited, 5 modified — 13 edits | strict 6/6 PASS 0E/0W | audit 0E/0W/0I)

- **`translated_zh/ch19/01_m63717.md`** (0 edits)
  - Audited line-by-line against `source_en/ch19/01_m63717.md`; goals, frameworks, policy tools, and figures verified accurate and natural.
- **`translated_zh/ch19/02_m63719.md`** (5 edits)
  1. **[Economics / Semantic]** Line 55: `投资支出（investment expenditure）是指主要面向企业进行的实体厂房与设备采购` → `是指主要由企业进行的实体厂房与设备采购` (EN: `primarily by businesses`).
  2. **[Fidelity]** Line 74: `每年 7 月，BEA 会发布上一日历年度的全面更新估算` → `大致更新估算` (EN: `roughly updated estimates`).
  3. **[Math / KaTeX — 3 baseline WARN]** Lines 196–229 (Work It Out): Wrapped all bare thousand-separator commas in display math (`4,000`, `1,200`, `1,000`, `5,600` → `4{,}000`, `1{,}200`, `1{,}000`, `5{,}600`) and improved minus sign (`\text{-200 亿美元}` → `-200\text{ 亿美元}`), preserving `\text{5,600 亿美元}` and `\text{5,220 亿美元}` for strict numeric-magnitude verification.
  4. **[Unit Style — 1 baseline INFO]** Line 256 (Self-Check Q1 `[译注]`): `准确结果应为 3,030 十亿美元，即 3.03 万亿美元` → `准确结果应为 30,300 亿美元，即 3.03 万亿美元`.
  5. **[Typography]** Line 322 (Critical Thinking Q7): `专栏《统计学家是如何核算 GDP 的？》` → `专栏“统计学家是如何核算 GDP 的？”` per `STYLE_GUIDE.md` §9.2.
- **`translated_zh/ch19/03_m63724.md`** (3 edits)
  1. **[Unit Style — 4 baseline WARN]** Line 52 (`Figure 19.7` `alt`): Converted `2,000 十亿美元`, `22,000 十亿美元`, `542 十亿美元`, `20,894 十亿美元` to standard `万`/`亿`/`万亿` (`每格 2 万亿美元，上限为 22 万亿美元`、`约 5,424 亿美元`、`约 20.89 万亿美元`).
  2. **[Multiplier Precision]** Line 54: `表面上看起来国民产出在这段时期内似乎增长了 38 倍以上` → `似乎增至原来的 38 倍以上` (since $20.9\text{T} / 0.543\text{T} = 38.49$, i.e., 38.5× the original level, +37.5× increase).
  3. **[Unit Style — 3 baseline WARN]** Line 217 (`Figure 19.9` `alt`): Converted `24,000 十亿美元`, `21,000 十亿美元`, `18,000 十亿美元` to `24 万亿美元（刻度上限 24,000）`, `21 万亿美元`, `18 万亿美元`.
- **`translated_zh/ch19/04_m63727.md`** (1 edit)
  1. **[Unit Style — 3 baseline WARN + Multiplier Precision]** Line 25 (`Figure 19.10`): Converted `20,000 十亿美元`, `1,000 十亿美元`, `18,000 十亿美元` in `alt` to `20 万亿美元（刻度上限 20,000）`, `1 万亿美元`, `18 万亿美元`; refined caption `增长了约 20 倍` → `扩大至原来的约 20 倍` ($18.4\text{T} / \sim 1\text{T}$).
- **`translated_zh/ch19/05_m63733.md`** (2 edits)
  1. **[Fidelity / `[译注]` Style]** Line 102: Restored faithful translation of `more than 9 times` (`德国的人均 GDP 却是印度的 9 倍以上`) with standardized `[译注：按表 19.11 中 2020 年数据计算，德国人均 GDP（54,263.99 美元）与印度人均 GDP（6,454.37 美元）的精确比值约为 8.4 倍；原书“9 倍以上”系沿用旧版数据。]`.
  2. **[Unit Style — 3 baseline WARN + 1 baseline INFO]** Lines 141 & 146 (Self-Check Q24 & Solution): Replaced `1,107,689 百万非洲法郎` and `4.862 百万` with standard `11,076.89 亿非洲法郎` and `486.2 万` (`11,076.89 亿非洲法郎 /（每美元 284.681 非洲法郎）/ 486.2 万人 = 800.28 美元`, verified exact).
- **`translated_zh/ch19/06_m63734.md`** (2 edits)
  1. **[Semantic]** Line 29: `差旅消费` → `旅游消费` (EN: `spending on travel` in leisure/well-being context).
  2. **[Factual Precision / Prose]** Line 33: Fixed decade logic `到了 2000 年代之后的第二个十年（2010 年代）` → `到了 21 世纪第二个十年（2010 年代）` (EN: `By the second decade of the 2000s`); restored `However` contrast (`此外` → `然而`) and smoothed parenthetical phrasing (`正如拉沃斯所指出——我们在劳动力市场相关章节中也曾探讨过——`).

---

### 2. `ch20` — 第 20 章《经济增长》 (5/5 modules audited, 3 modified — 5 edits | strict 5/5 PASS 0E/0W | audit 0E/1W-upstream-#/0I)

- **`translated_zh/ch20/01_m64104.md`** (0 edits)
  - Audited line-by-line against `source_en/ch20/01_m64104.md`; all calorie/population/GDP magnitudes (`2.4 million` → `240 万`, `7.5 billion` → `75 亿`, `1.1 billion` → `11 亿`, `50 million` → `5,000 万`) verified spotless.
- **`translated_zh/ch20/02_m64111.md`** (1 edit)
  1. **[Terminology Consistency]** Line 141 (Critical Thinking Q5): `人均实际 GDP` → `实际人均 GDP`, matching `实际人均 GDP` in the preceding sentence of Q5.
- **`translated_zh/ch20/03_m64108.md`** (2 edits + 1 ruled upstream `#` exception)
  1. **[Macro Concept Precision]** Line 181 (Summary): `我们可以用人均 GDP（按每名劳动者计）或每工时 GDP 来衡量` → `我们可以用每名劳动者的 GDP（劳均 GDP）或每工时 GDP 来衡量` (EN: `GDP per worker`, distinguishing it cleanly from `GDP per capita` tested in Review Q8).
  2. **[`[译注]` Style]** Line 208 (Self-Check Q7 solution): Standardized rounding note to `[译注：21,911.23 / 10,000 ≈ 2.19，按常规四舍五入约为 2.2 倍。]`.
  - **Known Upstream `#` Exception (per Coordinator ruling #306)**: Line 232 `[劳动生产率与经济增长](#)` mirrors upstream `source_en/ch20/03_m64108.md:232` `[Labor Productivity and Economic Growth](#)` and is intentionally kept intact to maintain 1:1 link parity and `validate_translation.py --strict` 0E/0W.
- **`translated_zh/ch20/04_m64112.md`** (0 edits)
  - Audited line-by-line against `source_en/ch20/04_m64112.md`; capital deepening figures, growth accounting, girls' education (`110 million` → `1.1 亿`), and policy examples verified spotless.
- **`translated_zh/ch20/05_m64102.md`** (2 edits)
  1. **[Anti-Translationese]** Line 93: `富裕国家原本是贫穷国家的 10 倍富裕，如今缩小至约 2.4 倍` → `富裕国家的人均收入原本是较贫穷国家的 10 倍，如今这一差距缩小至约 2.4 倍`.
  2. **[Fidelity / `[译注]` Style]** Line 184 (Critical Thinking Q35): Restored faithful `且食物成本上升` (EN: `and food costs increase`) with concise `[译注：结合前文「回归现实」专栏中全球食品热量价格下降的论述，此处既可能指健康低热量食品成本上升，亦可能是原书笔误。]`.

---

### 3. `ch21` — 第 21 章《失业》 (5/5 modules audited, 3 modified — 13 edits | strict 5/5 PASS 0E/0W | audit 0E/0W/0I)

- **`translated_zh/ch21/01_m64096.md`** (0 edits)
  - Audited line-by-line against `source_en/ch21/01_m64096.md`; spotless.
- **`translated_zh/ch21/02_m64100.md`** (4 edits — resolved all 8 baseline WARN + 11 baseline INFO `unit_style_million`)
  1. **[Unit Style — 1 baseline INFO]** Line 58 (`Figure 21.2` caption): Removed redundant `（262.029 百万）`, leaving standard `2.62029 亿`.
  2. **[Unit Style — 5 baseline INFO]** Lines 63–67 (`Table 21.1`): Removed parenthetical `百万` duplicates across all 5 rows (`2.62029 亿`, `1.62052 亿（61.8%）`, `1.55175 亿`, `687.7 万`, `9,997.7 万（38.2%）`).
  3. **[Unit Style + KaTeX — 5 baseline WARN + 3 baseline INFO]** Lines 76–122 (Work It Out): Converted all 3 steps, the `[译注]`, and all 3 display equations from `百万` to consistent `亿`/`万` units (`\frac{1.62052\text{ 亿}}{2.62029\text{ 亿}}`, `\frac{9{,}997.7\text{ 万}}{26{,}202.9\text{ 万}}`, `\frac{687.7\text{ 万}}{16{,}505.2\text{ 万}}`), using `{,}` for clean KaTeX rendering.
  4. **[Unit Style — 3 baseline WARN + 2 baseline INFO]** Lines 171–191 (Self-Check Q1 & Q2 solutions): Converted all `百万` figures and ratios to standard `亿`/`万` (`2.378 亿`, `1.539 亿`, `1.391 亿`, `8,390 万（0.839 亿）`, `1,480 万（0.148 亿）`; `1.391 亿 / 2.378 亿 = 58.5%`, `0.148 亿 / 1.539 亿 = 9.6%`).
- **`translated_zh/ch21/03_m64092.md`** (2 edits)
  1. **[`[译注]` Style]** Line 21: Standardized Figure 21.3 coverage note to `[译注：图 21.3 中曲线实际涵盖 1948—2020 年。]`.
  2. **[Multiplier Precision]** Line 33: `因为美国人口从 1900 年的 7,600 万增长了四倍多，至 2017 年已超过 3.24 亿` → `扩大至原来的四倍多` ($324 / 76 = 4.26\times$, an increase of $3.26\times$, not $>4\times$).
- **`translated_zh/ch21/04_m64090.md`** (7 edits)
  1–7. **[Macro Terminology Precision]** Lines 29, 31, 41, 61, 79, 130, 149: Unified `flexible wages` / `inflexible wages` across body text, `Figure 21.5` caption, Summary, Review Q26, and Problem Q29 from `工资富有弹性` / `工资完全富有弹性` / `工资缺乏弹性` to `工资具有伸缩性` / `工资缺乏伸缩性`, cleanly separating macroeconomic wage flexibility from microeconomic elasticity (`elastic`/`inelastic`/`perfectly elastic`). Confirmed all `黏性` occurrences use canonical `黏`.
- **`translated_zh/ch21/05_m64098.md`** (0 edits)
  - Audited line-by-line against `source_en/ch21/05_m64098.md`; frictional/structural/natural unemployment, `Table 21.5` state benefits, productivity-shift diagrams (`C21_015`), and CBO statistics verified spotless.

---

### 4. `ch22` — 第 22 章《通货膨胀》 (6/6 modules audited, 4 modified — 6 edits | strict 6/6 PASS 0E/0W | audit 0E/1W-upstream-#/0I)

- **`translated_zh/ch22/01_m64150.md`** (0 edits)
  - Audited line-by-line against `source_en/ch22/01_m64150.md`; all Zimbabwe hyperinflation magnitudes (`100 billion` → `1,000 亿`, `100 trillion` → `100 万亿`, `550 million` → `5.5 亿`, `79.6 billion percent` → `796 亿%`) verified exact.
- **`translated_zh/ch22/02_m64146.md`** (2 edits)
  1. **[Multiplier Precision]** Line 42: Fixed triple multiplier phrasings based on `Table 22.1` (`$3.23 → $30.11`, ratio 9.32×; `$5,069 → $63,543`, ratio 12.54×): `增长了近十倍` → `增至原来的近十倍`, `但绝不至于高出六倍` → `但生产率绝不至于达到当年的六倍`, `真的富裕了十二倍以上吗` → `生活水平真的提高到当年的十二倍以上了吗`.
  2. **[Formatting / Math Safety]** Line 227 (Self-Check Q1 solution): Converted prose `$5.00 + $2.40 + $1.30 + $2.00 = $10.70` → `5.00 美元 + 2.40 美元 + 1.30 美元 + 2.00 美元 = 10.70 美元` per `STYLE_GUIDE.md` §4.2, matching the 4 preceding bullets and removing bare `$` signs from prose.
- **`translated_zh/ch22/03_m64154.md`** (0 edits + 1 ruled upstream `#` exception)
  - Audited line-by-line against `source_en/ch22/03_m64154.md`; CPI construction, substitution & quality/new-goods bias, core inflation, PPI, ECI, GDP deflator verified spotless.
  - **Known Upstream `#` Exception (per Coordinator ruling #306)**: Line 107 `[如何衡量生活成本的变化](#)` mirrors upstream `source_en/ch22/03_m64154.md:107` `[How to Measure Changes in the Cost of Living](#)` and is intentionally kept intact to maintain 1:1 link parity and `validate_translation.py --strict` 0E/0W.
- **`translated_zh/ch22/04_m64156.md`** (1 edit)
  1. **[Typography]** Line 53 (`Figure 22.5` `alt`): `从 0 到 3500%` → `从 0 到 3,500%`, matching `3,000%` and `2,000%` in the same `alt` description. (Prose line 55 retains `2000%` to preserve strict year-parity validation against `source_en` `above 2000%`.)
- **`translated_zh/ch22/05_m64139.md`** (2 edits)
  1. **[Multiplier Precision]** Line 37: Fixed double multiplier phrasing error (`$3.23 → $30.11`, ratio 9.32×; CPI ~8×): `增长了近十倍；而同期消费者价格指数大约上涨了八倍` → `增至原来的近十倍；而同期消费者价格指数也增至原来的约八倍`.
  2. **[Macro Terminology Precision]** Line 79: Unified `making wages in labor markets more flexible` with `ch21` (`m64090`): `工资弹性` → `工资伸缩性`.
- **`translated_zh/ch22/06_m64138.md`** (1 edit)
  1. **[Anti-Translationese / Consistency]** Lines 56–60 (Bring It Home): Naturalized literal `大流行` (×5) to idiomatic `疫情` / `新冠疫情`, consistent with `ch19`–`ch21` and natural Chinese economics prose. All 2020 IRS tax brackets, COLA/ARM mechanics, Social Security indexing, and Problem Q37 verified exact.
