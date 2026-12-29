# Round 2 Proofreading Log — Slice `micro_1` (`00_preface`, `ch01`–`ch04`)

- **Editor**: `proof-m1` (Round 2 Senior Proofreading Editor)
- **Date**: 2026-12-29
- **Scope**: 5 chapters, 20 modules (`00_preface`: `m64268`; `ch01`: `m63579`–`m63584`; `ch02`: `m63593`–`m63611`; `ch03`: `m63600`–`m63605`; `ch04`: `m63595`–`m63599`)
- **Forensic Baseline (`scan_slices/micro_1.json`)**: 0E / 0W / 0I on markdown; 36 SVG warnings in `C03_001..007`/`C04_005` resolved by `proof-svg` (#310), with all corresponding `ch03`/`ch04` `<div class="figure-legend">` blocks harmonized to match regenerated `万`/`亿` L2 SVGs.
- **Total Surgical Edits**: **58 edits** across **18 modified modules** (2 modules — `ch01/03_m63581.md` and `ch03/01_m63600.md` — audited clean with 0 edits needed).
- **Modified Chapter Slugs**: `00_preface`, `ch01`, `ch02`, `ch03`, `ch04`
- **Final Verification Status**:
  - `scripts/validate_translation.py --module <id> --strict`: **20/20 PASS (0 errors, 0 warnings)**
  - `scripts/deep_proofread_audit.py --chapter <slug>`: **5/5 PASS (0 ERROR, 0 WARN, 0 INFO)**

---

## Summary by Issue Category

| Category | Edit Count | Representative High-Impact Fixes |
| :--- | :---: | :--- |
| **Semantic & Economics Precision** | 9 | `m63580` Esther Duflo "youngest person and second woman" (`最年轻的女性` → `最年轻的诺贝尔经济学奖得主（同时也是第二位获此殊荣的女性）`); `m63605` neutral efficiency phrasing (`榨取` → `获得`); `m63599` `flexible prices` (`弹性价格` → `灵活变动的价格`, avoiding elasticity confusion) & unambiguous wage rise (`几乎可以肯定` → `可以肯定`); `m63595` borrower role (`借贷` → `借入资金`); `m63597` credit card supply (`借贷供给量` → `放贷供给量`); `m63611` `and/or` (`抑或两者兼而有之`); `m63579` `money` (`赚钱` → `金钱`); `m64268` `outdated` (`已不再更新` → `已经过时`). |
| **Terminology & Cross-Asset Reconciliation** | 7 | `m63580` eliminated `可供供给` tautology and misused `供给量` for `supply` (×3); `m63584` `*Farmer's Almanac*` (`《老农年鉴》` → `《农夫年鉴》`); `m63602` reconciled text `目标利润` with L2 SVG `预期利润`; `m63603` reconciled text `三文鱼` with `C03_010.svg` `鲑鱼`; `m63597`/`m63599` reconciled text `收益率` with L2 SVG `回报率`. |
| **L2 SVG Legend & Unit Alignment (`万`/`亿`)** | 28 | Updated all 28 L2 Chinese SVG `<div class="figure-legend">` blocks across `00_preface`, `ch02`, `ch03`, `ch04` from legacy L1 English-translation `图内标注对照` to crisp L2 `图中符号说明` per `STYLE_GUIDE.md` §7.4, synchronized with `proof-svg`'s regenerated `亿`/`万` unit labels (`C03_001`–`004`, `C03_007`, `C04_005`). Retained L1 `图内标注对照` on all genuine L1 JPG figures (`00_preface` `fig-00003`/`fig-00004`, `ch02` `C02_003`, `ch03` `C03_026`/`C03_027`, `ch04` `C04_015`–`021`). |
| **Prose Polish, Anti-Translationese & Grammar** | 12 | `m63599` fixed dangling `既能……` clause; `m63594` removed `这样一个事实` translationese & simplified Step 5 equation phrasing; `m63610` tightened PPF vertical-axis opportunity cost explanation; `m63584` fixed `几乎很少` pleonasm & awkward `私人个人` (×2); `m63580` modernized `跑堂服务员` → `餐桌服务员`; `m63602` fixed `耐久持久` stutter & repeated `中国`; `m63605` fixed stiff `15,000 的数量` → `15,000 份`; `m63611` fixed `是否具有什么特殊专长`; `m64268` refined `most art` phrasing. |
| **Typography & Formatting** | 2 | `m63582` removed internal `、` in fixed idioms (`买卖双方`/`供求双方`) & unified `箭头 C 和 D` quoting; `m63593` unified lifespan year suffix (`1898—1984 年`); `m64268` removed nested double colons in attribution template. |

*(Note: several `edit_file` blocks addressed both an L2 legend update and an adjacent caption/prose refinement; counts above reflect logical edit units while the file-by-file list below matches exact `edit_file` replacements totaling 58.)*

---

## Chapter-by-Chapter & File-by-File Itemized Log

### 1. `00_preface` (1/1 module audited, 1 modified — 3 edits | 0E/0W)

- **`translated_zh/00_preface/00_m64268.md`** (3 edits)
  1. **[Prose / Typography]** `### 插图署名`: `绝大多数插图的图注中均已注明` → `大多数插图的图注均已注明` (faithful to `most art`, removes redundant `中`), and enclosed the attribution template in quotes (`请采用以下统一署名：“版权所有：……”`) to avoid nested colons.
  2. **[L2 SVG Legend]** `fig-00001` (`CNX_Econ3e_C04_007.jpg`, rendered via L2 Chinese SVG): updated `<div class="figure-legend">` from L1 English-label `图内标注对照` to L2 `图中符号说明`.
  3. **[Semantic]** `### 分层次习题体系`: `停用……旧版《微观经济学原理》与《宏观经济学原理》教材，因为这些版本已不再更新` → `停用……《微观经济学原理》与《宏观经济学原理》教材，因为这些版本已经过时` (faithful to `outdated`).

---

### 2. `ch01` (5/5 modules audited, 4 modified — 11 edits | 0E/0W)

- **`translated_zh/ch01/01_m63579.md`** (1 edit)
  1. **[Semantic]** Closing paragraph: `它并不主要研究赚钱或金融` → `它并不主要研究金钱或金融` (faithful to `money or finance`).
- **`translated_zh/ch01/02_m63580.md`** (5 edits)
  1. **[Prose]** Restaurant division-of-labor example: `普通帮厨、跑堂服务员` → `厨房帮工、餐桌服务员`.
  2. **[Semantic — High Impact]** Nobel Prize paragraph: `作为史上最年轻、同时也是第二位荣膺诺贝尔经济学奖的女性` → `作为史上最年轻的诺贝尔经济学奖得主（同时也是第二位获此殊荣的女性）` (EN: `the youngest person and second woman to win the Nobel Prize in Economics`).
  3. **[Terminology / Prose]** Summary: `超过了现有可供供给的数量` → `超过了现有的供给` (removes tautological `可供供给`).
  4. **[Economics Terminology]** Self-Check 1 solution: `超过了现有的可供供给量` → `超过了现有的供给` (avoids misusing `供给量` for `available supply` and removes `可供供给` stutter).
  5. **[Terminology / Prose]** Glossary (`scarcity`): `超过现有可供供给的数量的状态` → `超过现有供给的状态`.
- **`translated_zh/ch01/03_m63581.md`** (0 edits)
  - Audited line-by-line against `source_en/ch01/03_m63581.md`; all terms, policy distinctions, exercises, and solutions accurate and fluent.
- **`translated_zh/ch01/04_m63582.md`** (1 edit)
  1. **[Typography]** Circular flow explanation: `买、卖双方` → `买卖双方`, `箭头“C”和“D”共同代表要素市场的供、求双方` → `箭头 C 和 D 共同代表要素市场的供求双方`.
- **`translated_zh/ch01/05_m63584.md`** (4 edits)
  1. **[Prose]** Traditional economy: `几乎很少出现经济进步或发展` → `很少出现经济进步或发展` (removes pleonasm).
  2. **[Prose]** Market economy (`private enterprise` body): `由私人个人或私人团体` → `由个人或私人团体` (eliminates translationese).
  3. **[Proper Noun]** Bring It Home: `《老农年鉴》（*Farmer’s Almanac*）` → `《农夫年鉴》（*Farmer’s Almanac*）`.
  4. **[Prose]** Glossary (`private enterprise`): `由私人个人或私人团体` → `由个人或私人团体`.

---

### 3. `ch02` (4/4 modules audited, 4 modified — 11 edits | 0E/0W)

- **`translated_zh/ch02/01_m63593.md`** (1 edit)
  1. **[Typography]** Lifespan format: `（Lionel Robbins，1898—1984）` → `（Lionel Robbins，1898—1984 年）`.
- **`translated_zh/ch02/02_m63594.md`** (3 edits)
  1. **[L2 SVG Legend]** `Figure 2.2` (`CNX_Econ3e_C02_001.svg`): updated to L2 `图中符号说明`. (Also visually verified L1 JPG `CNX_Econ3e_C02_003.jpg` in Self-Check 1 solution: blue/purple lines and labels 100% accurate.)
  2. **[Math / Prose]** Work It Out Step 5: `方程两边同时减去 1 倍公交车票数量` → `方程两边同时减去公交车票数量`.
  3. **[Anti-Translationese]** Marginal analysis opening: `预算约束分析框架有助于强调这样一个事实：` → `预算约束分析框架清晰地表明，`.
- **`translated_zh/ch02/03_m63610.md`** (4 edits)
  1. **[L2 SVG Legend]** `Figure 2.3` (`CNX_Econ3e_C02_010.svg`): updated to L2 `图中符号说明`.
  2. **[Economics / Prose]** PPF curvature explanation: tightened and clarified opportunity-cost geometry moving upward along the vertical axis (`医疗保健`).
  3. **[L2 SVG Legend]** `Figure 2.4` (`CNX_Econ3e_C02_011.svg`): updated to L2 `图中符号说明`.
  4. **[L2 SVG Legend]** `Figure 2.5` (`CNX_Econ3e_C02_016.svg`): updated to L2 `图中符号说明`.
- **`translated_zh/ch02/04_m63611.md`** (3 edits)
  1. **[L2 SVG Legend]** `Figure 2.6` (`CNX_Econ3e_C02_014.svg`): updated to L2 `图中符号说明`.
  2. **[Semantic]** Bring It Home: `或者因为他们的收入过低、抑或攻读这些学位的价格过高` → `或者因为他们的收入过低、攻读这些学位的价格过高，抑或两者兼而有之` (faithful to `and/or`).
  3. **[Prose]** Critical Thinking Q27: `是否具有什么特殊专长` → `是否具有特殊专长`.

---

### 4. `ch03` (6/6 modules audited, 5 modified — 21 edits | 0E/0W)

- **`translated_zh/ch03/01_m63600.md`** (0 edits)
  - Audited line-by-line against `source_en/ch03/01_m63600.md`; prices, dates, and existing `[译注：...]` on the 18-month OpenStax carryover verified spotless.
- **`translated_zh/ch03/02_m63601.md`** (3 edits)
  1. **[L2 SVG Legend & Units]** `Figure 3.2` (`CNX_Econ3e_C03_001.svg`): updated to L2 `图中符号说明`, aligned with `proof-svg`'s `4.2 亿加仑`–`8 亿加仑` labels.
  2. **[L2 SVG Legend & Units]** `Figure 3.3` (`CNX_Econ3e_C03_002.svg`): updated to L2 `图中符号说明`, aligned with `proof-svg`'s `5 亿加仑`–`7.2 亿加仑` labels.
  3. **[L2 SVG Legend & Units]** `Figure 3.4` (`CNX_Econ3e_C03_003.svg`): clarified caption `600（百万加仑，即 6 亿加仑）` and updated to L2 `图中符号说明` (`$1.40，6 亿加仑`).
- **`translated_zh/ch03/03_m63602.md`** (8 edits)
  1. **[L2 SVG Legend & Units]** `Figure 3.5` (`CNX_Econ3e_C03_004.svg`): updated to L2 `图中符号说明` aligned with `1,440 万辆`/`1,800 万辆`/`2,000 万辆`/`1,700 万辆`.
  2–4. **[L2 SVG Legend]** `Figures 3.6–3.8` (`C03_019`–`C03_021` SVGs): updated to L2 `图中符号说明`. (Retained L1 `图内标注对照` on `Figure 3.9` `C03_026`.)
  5. **[L2 SVG Legend & Units]** `Figure 3.10` (`CNX_Econ3e_C03_007.svg`): updated to L2 `图中符号说明` aligned with `1,650 万辆`/`1,800 万辆`/`1,980 万辆`/`2,000 万辆`.
  6. **[Prose]** Northeast China drought example: `盛产中国大部分……的中国东北平原` → `盛产全国大部分……的中国东北平原`.
  7. **[L2 SVG Legend & Terminology Reconciliation]** Work It Out `Figures 3.11–3.14` (`C03_022`–`C03_025` SVGs): updated all 4 legends to L2 `图中符号说明` and bridged text `目标利润` with SVG label `预期利润` (`目标利润（图中标作“预期利润”）`). (Retained L1 `图内标注对照` on `Figure 3.15` `C03_027`.)
  8. **[Prose]** Self-Check 17(b): `油漆更加耐久持久` → `油漆更加经久耐用`.
- **`translated_zh/ch03/04_m63603.md`** (5 edits)
  1. **[L2 SVG Legend & Terminology Reconciliation]** Salmon fishing intro & `Figure 3.16` (`C03_010.svg`): added `（又称鲑鱼）` on first mention and updated legend to L2 `图中符号说明` noting `图中“鲑鱼”即正文所述三文鱼`.
  2–5. **[L2 SVG Legend]** `Figures 3.17–3.20` (`C03_011`, `C03_029`, `C03_030`, `C03_018` SVGs): updated all 4 to crisp L2 `图中符号说明`.
- **`translated_zh/ch03/05_m63604.md`** (2 edits)
  1–2. **[L2 SVG Legend]** `Figure 3.21` (`C03_012.svg`) and `Figure 3.22` (`C03_013.svg`): updated to L2 `图中符号说明`.
- **`translated_zh/ch03/06_m63605.md`** (3 edits)
  1. **[Semantic — High Impact]** Efficiency definition: `经济体从其稀缺资源中榨取了尽可能多的收益` → `经济体从其稀缺资源中获得了尽可能多的收益` (removes negative connotation of `榨取`).
  2. **[L2 SVG Legend]** `Figure 3.23` (`C03_015.svg`): updated to L2 `图中符号说明`.
  3. **[L2 SVG Legend & Prose]** `Figure 3.24` (`C03_028.svg`): fixed caption `仅生产 15,000 的数量` → `仅生产 15,000 份` and updated legend to L2 `图中符号说明`.

---

### 5. `ch04` (4/4 modules audited, 4 modified — 12 edits | 0E/0W)

- **`translated_zh/ch04/01_m63595.md`** (1 edit)
  1. **[Economics Precision]** Financial markets demand side: `任何进行借贷的主体` → `任何借入资金的主体` (EN `any entity that borrows` — disambiguates borrowing from lending).
- **`translated_zh/ch04/02_m63596.md`** (3 edits)
  1–3. **[L2 SVG Legend]** `Figure 4.2` (`C04_001.svg`), `Figure 4.3` (`C04_009.svg`), `Figure 4.4` (`C04_004.svg`): updated all 3 to L2 `图中符号说明`.
- **`translated_zh/ch04/03_m63597.md`** (4 edits)
  1. **[L2 SVG Legend & Units]** `Figure 4.5` (`C04_005.svg`): updated to L2 `图中符号说明`, synchronized with `proof-svg`'s `6,000 亿美元（对应横轴刻度 $600）`.
  2–3. **[L2 SVG Legend & Terminology Reconciliation]** `Figure 4.6` (`C04_014.svg`) and `Figure 4.7` (`C04_006.svg`): updated to L2 `图中符号说明`, reconciling text `收益率` with SVG y-axis `回报率`.
  4. **[Economics Precision & L2 SVG Legend]** Credit card price ceiling & `Figure 4.8` (`C04_007.svg`): `信用卡借贷供给量` → `信用卡放贷供给量` (clear contrast with `信用卡借款需求量`), and updated legend to L2 `图中符号说明`.
- **`translated_zh/ch04/04_m63599.md`** (4 edits)
  1. **[Grammar]** Clear It Up: `供求模型既能解释当前既有的价格、工资与收益率水平——开展这类分析时` → `供求模型可以解释当前既有的价格、工资与收益率水平。开展这类分析时` (removes dangling `既能`).
  2. **[L2 SVG Legend]** `Figure 4.9` (`C04_008.svg`): updated to L2 `图中符号说明` (bridging `收益率`/`回报率`). (Retained L1 `图内标注对照` on `Figures 4.10–4.11` `C04_015–016` and Self-Check `C04_017–021`.)
  3. **[Economics Terminology — High Impact]** Market price signaling: `理解弹性价格在引导市场走向均衡……` → `理解灵活变动的价格在引导市场走向均衡……` (EN `flexible prices` — prevents confusion with `elastic` / `价格弹性`).
  4. **[Semantic Precision]** Bring It Home conclusion: `我们几乎可以肯定他们的薪资将会上涨` → `我们可以肯定他们的薪资将会上涨` (EN `we know they will have higher salaries` — simultaneous demand increase & supply decrease unambiguously raises equilibrium wages).

---

## Verification Summary (All 20 Modules)

- **`scripts/validate_translation.py --module <id> --strict`**:
  - `00_preface`: `m64268` — PASS (0E/0W)
  - `ch01`: `m63579`, `m63580`, `m63581`, `m63582`, `m63584` — 5/5 PASS (0E/0W)
  - `ch02`: `m63593`, `m63594`, `m63610`, `m63611` — 4/4 PASS (0E/0W)
  - `ch03`: `m63600`, `m63601`, `m63602`, `m63603`, `m63604`, `m63605` — 6/6 PASS (0E/0W)
  - `ch04`: `m63595`, `m63596`, `m63597`, `m63599` — 4/4 PASS (0E/0W)
- **`scripts/deep_proofread_audit.py --chapter <slug>`**:
  - `00_preface`: 0E / 0W / 0I (1 module, 8 math exprs)
  - `ch01`: 0E / 0W / 0I (5 modules, 113 table cells)
  - `ch02`: 0E / 0W / 0I (4 modules, 12 math exprs, 21 table cells)
  - `ch03`: 0E / 0W / 0I (6 modules, 20 math exprs, 249 table cells)
  - `ch04`: 0E / 0W / 0I (4 modules, 18 math exprs, 109 table cells)
- **Cross-chapter regex sanity check**: 0 stray `厂商`, 0 `粘性`, 0 forbidden red-line terms, 0 duplicated-character typos, 100% consistent `[译注：...]` style across all 4 translator notes (`m63582`, `m63611`, `m63600`, `m63599`).
