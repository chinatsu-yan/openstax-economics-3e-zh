# Round 2 Proofreading Log — Slice `macro_2` (`ch23`–`ch26`)

- **Editor**: `proof-mac2` (Round 2 Senior Macroeconomics Proofreading Editor)
- **Date**: 2026-12-29
- **Scope**: 4 chapters, 23 modules (`ch23`: `m64021`, `m64147`, `m64152`, `m64155`, `m64157`, `m64158`, `m64159`; `ch24`: `m63805`, `m63812`, `m63807`, `m63808`, `m63809`, `m63810`, `m63811`; `ch25`: `m63849`, `m63850`, `m63851`, `m63852`, `m63853`; `ch26`: `m63798`, `m63802`, `m63803`, `m63804`)
- **Forensic Baseline (`scan_slices/macro_2.json`)**: 0E / 0W / 0I (0 automated baseline findings — 100% pure deep semantic, macroeconomics, mathematical, visual figure-legend, and Chinese prose proofreading across all 23 modules).
- **Total Surgical Fixes**: **42 surgical fixes** across **19 modified modules** (4 modules — `m63811`, `m63849`, `m63853`, `m63803` — audited line-by-line against `source_en/` and visually against all source images in `media/`, verified clean with 0 edits needed).
- **Modified Chapter Slugs**: `ch23`, `ch24`, `ch25`, `ch26`
- **Final Verification Status**:
  - `scripts/validate_translation.py --module <id> --strict`: **23/23 PASS (0 errors, 0 warnings)**
  - `scripts/deep_proofread_audit.py --chapter <slug>` & `--slice macro_2`:
    - `ch23`: **0 ERROR, 0 WARN, 0 INFO** (7 modules, 26 math exprs, 184 table cells)
    - `ch24`: **0 ERROR, 0 WARN, 0 INFO** (7 modules, 0 math exprs, 84 table cells)
    - `ch25`: **0 ERROR, 0 WARN, 0 INFO** (5 modules, 1 math expr, 10 table cells)
    - `ch26`: **0 ERROR, 0 WARN, 0 INFO** (4 modules, 0 math exprs, 69 table cells)
    - Full slice (`--slice macro_2`): **23 modules | 27 math_exprs | 347 table_cells | 0 findings (0E/0W/0I)**
  - **Macro Red-Line & Multiplier Sweep (`ch23`–`ch26`)**: 0 hits for `粘性`, `真实 GDP`, `经常账户赤字`, `。]。`, ambiguous `翻了 N 倍` / `增长了 N 倍`, `合理预期`, `死重损失`, `排挤效应`.
  - **Visual Figure-Legend Verification**: All 22 L1/model charts across `ch23`–`ch26` visually inspected in `media/` against `<div class="figure-legend">` and `alt` text (including verifying upstream OpenStax errata notes on `Fig 24.3`, `Fig 25.9`, `Fig 25.10`, `Fig 26.2`, and `Fig 26.7`).

---

## Summary by Issue Category

| Category | Fix Count | Representative High-Impact Fixes |
| :--- | :---: | :--- |
| **Macroeconomics Semantics & Precision** | 12 | `m64152` `real economy` contrasted with `inflation` (`实体经济增长` → `实际经济增长`); `m64147` Q8c `foreign investment` (`对外投资收益收支` → `跨境投资收益收支`); `m63808` `output per worker` (`人均劳动产出` → `每名工人的产出（劳均产出）`); `m63809` percentage-point precision (`下降了 3.2%（即 3.2 个百分点）` → `下降了 3.2 个百分点（相当于 GDP 的 3.2%）`) and `upper 90s` (`90 以上` → `95—99 左右`); `m63851` (×3) removed mathematically misleading `倍增` from expenditure multiplier ($\Delta Y / \Delta\text{支出} > 1$ includes $1.2\times$–$1.5\times$); `m63802` `per worker` (`人均物质资本` → `每名工人的平均物质资本`) & `actual` near `real GDP`; `m63804` Q20 `rampant inflation` (`恶性通货膨胀` → `严重的通货膨胀`, avoiding conflation with `hyperinflation`). |
| **Chinese Multiplier & Numeric/Unit Precision** | 4 | `m63805` `tripled` (`翻了三倍` → `增至原来的三倍`); `m63802` `more than tripled` (`增长了两倍多` → `增至原来的三倍多`, $76\text{M} \to 300\text{M}+$); `m63805` FRED `<figcaption>` unified `500,000`/`200,000` with `140 万套`; `m63802` `Fig 26.2` `alt` removed contradictory `20,000 美元（即 20 万亿美元）` → `20,000（即 20 万亿美元）`. |
| **Cross-Chapter & Reference Consistency** | 6 | `m64152` fixed `如图所示` → `如表所示` (referring to Table 23.4!); `m63805` `经常账户赤字` → `经常账户逆差` (matching ch23); `m63810` (×2) `贸易差额` → `贸易余额` (canonical glossary term); `m63850` cross-chapter link `[总供给—总需求模型]` → `[总需求—总供给模型]` (verbatim per `chapter_titles.json`); `m64158` unified `physical investment` to `实物投资`. |
| **Chronology, Direction & Factual Fidelity** | 6 | `m64152` & `m64157` `mid-2000s` (`21 世纪初` → `2000 年代中期`, matching 2006 deficit trough) & `m64152` 2020 balance curve drop phrasing; `m64155` Q16b clarified payment direction (`就美国过去在巴西的金融投资所支付的回报`); `m64159` `Great Britain` (`大英帝国` → `英国`); `m63798` `injected money` / `as low as zero percent` (`注入了资金` / `压低至最低 0%`). |
| **Prose Collocation, Anti-Translationese & `[译注]` Hygiene** | 14 | Standardized 5 awkward `。]。` / misplaced `[译注：...]` placements across `m64147`, `m64152`, `m64157`; removed `个人退休账户（IRA）储蓄账户` double-`账户` (`m64021`) and `来自国外的外国` pleonasms (`m64155`, `m64158`); fixed `物质厂房` (`m64158`), `物质资产` vs `无形资产` (`m63850`), `技术……被倒退` (`m63812`), `特种消费者价格指数` / `民用失业率` (`m63852`), `交叉直线` (`m63807`), `类同进口` (`m64147`). |

---

## Chapter-by-Chapter & File-by-File Itemized Log

### 1. `ch23` — 第 23 章《国际贸易与资本流动》 (7/7 modules audited, 7 modified — 18 fixes | strict 7/7 PASS 0E/0W | audit 0E/0W/0I)

- **`translated_zh/ch23/01_m64021.md`** (1 fix)
  1. **[Anti-Translationese]** Line 19: `个人退休账户（IRA）储蓄账户` → `个人退休储蓄账户（IRA）` (eliminates duplicate `账户`).
- **`translated_zh/ch23/02_m64147.md`** (3 fixes)
  1. **[`[译注]` Punctuation]** Line 23: `组成部分[译注：……数据。]。` → `组成部分。[译注：……数据。]` (eliminates redundant `。]。`).
  2. **[Collocation]** Line 141 (Self-Check Q1 solution): `（类同进口）` → `（视同进口）` (aligns with body text `视同进口`).
  3. **[Economics Precision]** Line 223 (Problem 8c): `对外投资收益收支` → `跨境投资收益收支` (EN: `payments on foreign investment`, covering both UK income receipts from abroad and payments to foreign investors in the UK).
- **`translated_zh/ch23/03_m64152.md`** (6 fixes)
  1. **[Macroeconomics Precision]** Line 21: `同时剔除了通货膨胀和实体经济增长的影响` → `同时剔除了通货膨胀和实际经济增长的影响` (EN: `factors out both inflation and growth in the real economy` — real output growth vs nominal price growth).
  2. **[Chronology & Fidelity]** Line 25: `至 21 世纪初` → `至 2000 年代中期` (EN: `into the mid-2000s`, matching Fig 23.2's 2006 trough); `直至 2020 年再度扩大（曲线进一步下行）` → `直至 2020 年曲线再度下行（贸易逆差进一步扩大）`.
  3. **[`[译注]` Punctuation]** Line 31: `对比[译注：……数据。]。` → `对比。[译注：……数据。]`.
  4. **[Reference Error]** Line 31: `如图所示，美国的经常账户余额占 GDP 的 -2.9%` → `如表所示，美国的经常账户余额占 GDP 的 -2.9%` (refers to Table 23.4, not a figure!).
  5. **[`[译注]` Punctuation]** Line 99 (Self-Check Q11 solution): `亿美元[译注：……-2.68%。]。` → `亿美元。[译注：……-2.68%。]`.
  6. **[`[译注]` Placement]** Line 113 (Self-Check Q12 solution): Moved `[译注：英文原书此处误作“trade balance”，按语境应为贸易逆差（trade deficit）。]` directly after `贸易逆差` rather than after `贸易顺差`.
- **`translated_zh/ch23/04_m64155.md`** (2 fixes)
  1. **[Anti-Translationese]** Line 58: `经常账户余额逆差则恰好等于来自国外的外国投资资本总体净流入（即资本净流入）` → `经常账户逆差则恰好等于来自国外的投资资本总体净流入（即外国资本净流入）` (eliminates `来自国外的外国` pleonasm).
  2. **[Direction Clarity]** Line 79 (Self-Check Q16b): `美国过去在巴西的金融投资所支付的回报` → `就美国过去在巴西的金融投资所支付的回报` (clarifies returns are paid *to* U.S. investors from Brazil).
- **`translated_zh/ch23/05_m64157.md`** (2 fixes)
  1. **[Chronology]** Line 203: `在 21 世纪初美国贸易逆差变得极为庞大时` → `在 2000 年代中期美国贸易逆差变得极为庞大时` (EN: `in the mid-2000s`).
  2. **[`[译注]` Punctuation]** Line 262 (Self-Check Q21 solution): `外国资本）[译注：……下降。]。` → `外国资本）。[译注：……下降。]`.
- **`translated_zh/ch23/06_m64158.md`** (3 fixes)
  1. **[Anti-Translationese]** Line 31: `物质厂房和设备投资率` → `厂房和设备等实物投资率` (EN: `investment in physical plant and equipment`).
  2. **[Anti-Translationese]** Line 37 (Clear It Up): `来自国外的外国资本净流入` → `来自国外的资本净流入`.
  3. **[Terminology Consistency]** Line 39 (Clear It Up): `全社会物质投资资金总额` → `全社会实物投资资金总额` (unifies `physical investment` = `实物投资` across ch23).
- **`translated_zh/ch23/07_m64159.md`** (1 fix)
  1. **[Fidelity]** Line 36 (Clear It Up): `支配和剥削大英帝国` → `支配和剥削英国` (EN: `Great Britain`, consistent with `英国` throughout the callout).

---

### 2. `ch24` — 第 24 章《总需求—总供给模型》 (7/7 modules audited, 6 modified — 10 fixes | strict 7/7 PASS 0E/0W | audit 0E/0W/0I)

- **`translated_zh/ch24/01_m63805.md`** (3 fixes)
  1. **[Multiplier Precision]** Line 19 (Bring It Home): `在此期间，抵押贷款总规模翻了三倍。` → `在此期间，抵押贷款总规模增至原来的三倍。` (EN: `mortgage values tripled`; eliminates ambiguous `翻了三倍`).
  2. **[Unit Consistency]** Line 28 (FRED `<figcaption>`): `500,000 至 600,000 套` → `50 万至 60 万套`, `在 200,000 套附近触底` → `在 20 万套附近触底` (matches `title` and `140 万套` in same caption).
  3. **[Cross-Chapter Terminology]** Line 42: `为什么经常账户赤字一度飙升至极高水平` → `为什么经常账户逆差一度飙升至极高水平` (consistent with `经常账户逆差` throughout ch23; `赤字` reserved for fiscal budget deficit).
- **`translated_zh/ch24/02_m63812.md`** (1 fix)
  1. **[Collocation & Grammar]** Line 39: `20 世纪 20 年代发明的技术也没有在 30 年代被遗忘或倒退。……并非源于劳动力、物质资本或技术水平衡量的经济供给能力下降。` → `20 世纪 20 年代发明的技术也没有在 30 年代凭空消失或被遗忘。……并非源于按劳动力、物质资本或技术水平衡量的经济供给能力下降。`
- **`translated_zh/ch24/03_m63807.md`** (1 fix)
  1. **[Consistency]** Line 113 (Clear It Up): `与其他所有包含两条交叉直线的图形如出一辙` → `与其他所有包含两条相交曲线的图形如出一辙` (matches `两条相交的曲线` earlier in the same sentence).
  - *Note*: Verified against `canonical_glossary.json` that `总需求量` / `总供给量` are listed in `forbidden_zh` for `aggregate demand (ad)` / `aggregate supply (as)`, so prose properly retains `总需求` / `总供给` / `总支出量` (`validate_translation.py --strict` 0E/0W).
- **`translated_zh/ch24/04_m63808.md`** (1 fix)
  1. **[Macro Concept Precision]** Line 27: `其衡量指标之一是人均劳动产出或人均 GDP` → `其衡量指标之一是每名工人的产出（劳均产出）或人均 GDP` (cleanly distinguishes `output per worker` from `GDP per capita`).
- **`translated_zh/ch24/05_m63809.md`** (2 fixes)
  1. **[Numeric Precision]** Line 31: `逐步回升至 90 以上的高位` → `逐步回升至 95—99 左右的高位` (EN: `in the upper 90s`).
  2. **[Percentage-Point Precision]** Line 47: `美国政府支出占 GDP 的比重下降了 3.2%（即 3.2 个百分点）` → `美国政府支出占 GDP 的比重下降了 3.2 个百分点（相当于 GDP 的 3.2%）` (21% → 17.8% = −3.2 percentage points per `STYLE_GUIDE.md` §4.2).
- **`translated_zh/ch24/06_m63810.md`** (2 fixes)
  1. **[Cross-Chapter Terminology]** Line 55 (Summary): `贸易差额并不直接出现在 AD/AS 图中` → `贸易余额并不直接出现在 AD/AS 图中`.
  2. **[Cross-Chapter Terminology]** Line 77 (Self-Check Q41): `这很可能会对美国的贸易差额、GDP 和就业产生什么影响？` → `这很可能会对美国的贸易余额、GDP 和就业产生什么影响？`.
- **`translated_zh/ch24/07_m63811.md`** (0 fixes)
  - Audited line-by-line against `source_en/ch24/07_m63811.md` and `media/CNX_Econ3e_C24_011.jpg`; Keynesian/intermediate/neoclassical zones, pandemic Bring It Home, and Q52 OpenStax erratum `[译注]` verified accurate and clean.

---

### 3. `ch25` — 第 25 章《凯恩斯主义视角》 (5/5 modules audited, 3 modified — 7 fixes | strict 5/5 PASS 0E/0W | audit 0E/0W/0I)

- **`translated_zh/ch25/01_m63849.md`** (0 fixes)
  - Audited line-by-line against `source_en/ch25/01_m63849.md` and `media/CNX_Econ3ev1-2_C25_02.jpg`; Great Recession statistics (`680 万`, `1,540 万`), ARRA erratum `[译注]`, and FRED captions verified accurate.
- **`translated_zh/ch25/02_m63850.md`** (2 fixes)
  1. **[Chapter Title Consistency]** Line 27: `回顾[总供给—总需求模型](doc:m63805)一章` → `回顾[总需求—总供给模型](doc:m63805)一章` (matches `glossary/chapter_titles.json` verbatim).
  2. **[Economics Collocation]** Line 47: `投资于厂房、设备等物质资产，或是技能培训、研发项目等无形资产时` → `投资于厂房、设备等实物资产，或是技能培训、研发项目等无形资产时` (clean pairing of `实物资产` with `无形资产`).
- **`translated_zh/ch25/03_m63851.md`** (3 fixes)
  1. **[Math / Economics Precision]** Line 64: `一笔支出的变动会引起 GDP 发生超过该变动比例的倍增变化` → `一笔支出的变动会引起 GDP 发生超比例的放大变化` (avoids `倍增` which implies $\ge 2\times$, whereas $\Delta Y / \Delta\text{支出} > 1$ includes multipliers like $1.2$ or $1.5$).
  2. **[Math / Economics Precision]** Line 85 (Summary): `即自发性支出的变动会引起 GDP 发生超过该变动比例的倍增变化` → `即自发性支出的变动会引起 GDP 发生超比例的放大变化`.
  3. **[Math / Economics Precision]** Line 177 (Glossary `<dd>`): `引起实际 GDP 发生大于该变动比例的倍增变化` → `引起实际 GDP 发生大于初始变动幅度的超比例变化`.
- **`translated_zh/ch25/04_m63852.md`** (2 fixes)
  1. **[Economics Terminology]** Line 38 (Work It Out Step 2): `“特种消费者价格指数变动，1960—2004 年”` → `“分类消费者价格指数变动，1960—2004 年”` (EN: `Changes in special consumer price indexes`).
  2. **[Economics Terminology]** Line 46 (Work It Out Step 6): `“民用失业率，1959—2004 年”` → `“非军职人口失业率，1959—2004 年”` (EN: `Civilian unemployment rate`).
  - *Visual check*: Confirmed via `media/CNX_Econ3e_C25_032.jpg` & `C25_033.jpg` that the existing `[译注]` noting OpenStax's swapped axis labels vs plotted data points is factually accurate.
- **`translated_zh/ch25/05_m63853.md`** (0 fixes)
  - Audited line-by-line against `source_en/ch25/05_m63853.md`; magnitudes (`1,000 万`, `100 万`, `900 万`, `2,000 万`), Keynes on individual markets vs aggregate demand, and 2020 pandemic Bring It Home verified clean.

---

### 4. `ch26` — 第 26 章《新古典主义视角》 (4/4 modules audited, 3 modified — 7 fixes | strict 4/4 PASS 0E/0W | audit 0E/0W/0I)

- **`translated_zh/ch26/01_m63798.md`** (1 fix)
  1. **[Fidelity]** Line 21 (Bring It Home): `注入了大量流动性……将短期利率压低至接近 0%` → `注入了资金……将短期利率压低至最低 0%` (EN: `injected money` / `dropped short-term interest rates to as low as zero percent`).
- **`translated_zh/ch26/02_m63802.md`** (5 fixes)
  1. **[Red-Line Hygiene]** Line 25: `衡量真实发生的<span class="term" data-en="real gdp">实际 GDP（real GDP）</span>` → `衡量现实中的<span class="term" data-en="real gdp">实际 GDP（real GDP）</span>` (avoids `真实` adjacent to `real GDP`).
  2. **[Multiplier Precision]** Line 27: `整个 20 世纪，美国人口增长了两倍多，从 1900 年的 7,600 万增至 2016 年的逾 3 亿。` → `整个 20 世纪，美国人口增至原来的三倍多，从 1900 年的 7,600 万增至 2016 年的逾 3 亿。` (EN: `more than tripled`, $300\text{M}+ / 76\text{M} = 3.95\times$; eliminates ambiguous `增长了两倍多`).
  3. **[Macro Concept Precision]** Line 27: `人均物质资本存量也大幅增长` → `每名工人的平均物质资本存量也大幅增长` (EN: `physical capital per worker`, distinguishing from `physical capital per person`).
  4. **[Red-Line Hygiene]** Line 35: `展示了自 1960 年以来实际 GDP 增长的真实数据` → `展示了自 1960 年以来实际 GDP 增长的历史数据` (EN: `actual data`, avoiding `真实` near `实际 GDP`).
  5. **[Unit Error in `alt`]** Line 37 (`Figure 26.2` `alt`): `范围从 0 到 20,000 美元（即 20 万亿美元）` → `范围从 0 到 20,000（即 20 万亿美元）` (axis unit is billions of dollars, so `20,000` represents `$20 trillion`, not `$20,000`).
- **`translated_zh/ch26/03_m63803.md`** (0 fixes)
  - Audited line-by-line against `source_en/ch26/03_m63803.md` and `media/CNX_Econ_C26_012.jpg`, `C26_013.jpg`, `C26_005.jpg`; inflation expectations, vertical long-run Phillips curve, Friedman quote, Table 26.3 neoclassical vs Keynesian summary, and Fig 26.7 erratum `[译注]` verified accurate and clean.
- **`translated_zh/ch26/04_m63804.md`** (1 fix)
  1. **[Economics Terminology Precision]** Line 86 (Review Q20): `如果经济正深陷恶性通货膨胀时期` → `如果经济正深陷严重的通货膨胀时期` (EN: `rampant inflationary period`; reserves `恶性通货膨胀` strictly for `hyperinflation`).
