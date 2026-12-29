# Wave 1B Microeconomics (Ch 12–18) — Independent Streaming Editorial & QA Review Report

**Project**: OpenStax *Principles of Economics 3e* (Simplified Chinese Edition / 《经济学原理（第 3 版）》)  
**Scope**: Wave 1B — 7 Microeconomics chapters (`ch12`–`ch13` from `w1b-t1`, `ch14`–`ch15` from `w1b-t2`, `ch16`–`ch18` from `w1b-t3`) = **35 modules total**  
**Reviewer**: `w1b-reviewer` (Independent Streaming Reviewer & Read-Only Verifier)  
**Started**: 2026-12-25  
**Overall Status**: COMPLETE (7/7 chapters, 35/35 modules PASSED)

---

## Wave 1B Streaming Status Tracker

| Chapter | Title (ZH) | Translator | Modules | Validator (`--strict`) | KaTeX Render | Editorial Audit | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `ch12` | 第 12 章：环境保护与负外部性 | `w1b-t1` | 7 (`m63688,m63689,m63690,m63691,m63693,m63695,m63696`) | PASS (0E/0W) | PASS (22/22) | 0 blockers | **PASS** |
| `ch13` | 第 13 章：正外部性与公共物品 | `w1b-t1` | 4 (`m63697,m63698,m63699,m63700`) | PASS (0E/0W) | PASS (16/16) | 0 blockers | **PASS** |
| `ch14` | 第 14 章：劳动力市场与收入 | `w1b-t2` | 7 (`m63935,m63937,m63938,m63939,m63940,m64067,m64068`) | PASS (0E/0W) | PASS (44/44) | 0 blockers | **PASS** |
| `ch15` | 第 15 章：贫困与经济不平等 | `w1b-t2` | 6 (`m63897,m63907,m63909,m63910,m63904,m63908`) | PASS (0E/0W) | PASS (32/32) | 0 blockers | **PASS** |
| `ch16` | 第 16 章：信息、风险与保险 | `w1b-t3` | 3 (`m63683,m63684,m63685`) | PASS (0E/0W) | PASS (2/2) | 2 findings resolved | **PASS** |
| `ch17` | 第 17 章：金融市场 | `w1b-t3` | 4 (`m63860,m63861,m63862,m63863`) | PASS (0E/0W) | PASS (10/10) | 0 blockers | **PASS** |
| `ch18` | 第 18 章：公共经济 | `w1b-t3` | 4 (`m63901,m63903,m63902,m63898`) | PASS (0E/0W) | PASS (0/0) | 0 blockers | **PASS** |

**Wave 1B Totals**: **7/7 chapters, 35/35 modules** `--strict` PASS (0 errors, 0 warnings) | **126/126 KaTeX spans** clean | **58/58 HTML tables** 100% numeric-exact | **46/46 non-photo diagrams** visually verified | **63/63 solutions** formatted | **2 editorial findings caught & resolved** (`ch16`, #97→#111), **0 remaining blockers**.

---

## Per-Chapter Audit Records

*(Chapter audit entries are appended below in streaming order as each chapter passes full automated validation and side-by-side EN/ZH editorial audit.)*

### Chapter 12 — 第 12 章：环境保护与负外部性 (`w1b-t1`) — **PASSED**
- **Modules**: `m63688` (12.0), `m63689` (12.1), `m63690` (12.2), `m63691` (12.3), `m63693` (12.4), `m63695` (12.5), `m63696` (12.6) — 7/7 PASS
- **Automated Gates**: `validate_translation.py --strict` 0 errors / 0 warnings; KaTeX strict 22/22 spans (0 errors); all 19 HTML tables (`Table_12_01`–`Table_12_18`) 100% numeric-exact; all 5 non-photo diagrams visually verified against `figure-legend` (`CNX_Econ3e_C12_001`–`005`, splash photo `C12_000` omits legend per §7.5); all 13 solutions use `<details class="solution"><summary>参考答案</summary>` and all 7 modules set `lang: "zh-CN"`.
- **Editorial & Economics Audit**:
  - Magnitudes verified (`171M MMT`→`1.71 亿公吨`, `$200B`→`2,000 亿美元`, `$500B`→`5,000 亿美元`, `$22T`→`22 万亿美元`, `$110B`→`1,100 亿美元`, `1.56B`→`15.6 亿人次`, `$7.4M/$10.5M`→`740 万/1,050 万美元`, `$3M`→`300 万美元`, `$50M`→`5,000 万美元`, `16/12/8/4M gallons`→`1,600 万/1,200 万/800 万/400 万加仑`).
  - Externalities/spillovers, private vs. social costs (`S_private` → `S_social`), market failure, command-and-control (Clean Air/Water Acts, EPA) vs. market-oriented tools (pollution charges, cap-and-trade marketable permits, Ronald Coase property rights), marginal benefit vs. marginal cost of abatement, international externalities & prisoner's dilemma (`Table_12_16`), and PPF productive vs. allocative efficiency 100% accurate and fluent.
  - Upstream OpenStax errata caught and annotated cleanly with consistent `[译注：...。]`: Q20 Oak/Cherry 3/4 tons vs. 15/20 tons (`m63691`), Q28 `Table_12_11` vs `Table_12_10` benefit mismatch & Q29 `Table_12_13` `$480`→`$380` (`m63693`), and `Nebraska Department of State`, Q40 `Table_12_17` S=`1`→`10`, Q41 `protection`→`production possibility curve` (`m63696`).
- **Blockers**: 0. Signed off & handed off to `@infra @publisher-3 @drive-uploader`.

### Chapter 14 — 第 14 章：劳动力市场与收入 (`w1b-t2`) — **PASSED**
- **Modules**: `m63935` (14.0), `m63937` (14.1), `m63938` (14.2), `m63939` (14.3), `m63940` (14.4), `m64067` (14.5), `m64068` (14.6) — 7/7 PASS
- **Automated Gates**: `validate_translation.py --strict` 0 errors / 0 warnings; KaTeX strict 44/44 spans (0 errors); all 13 HTML tables (`Table 14.1`–`14.13`) 100% numeric-exact; all 16 non-photo diagrams visually verified against `figure-legend` (`CNX_Econ3e_C14_016`–`026`, `C15_001/002/004/005/006`; splash photo `C14_000` omits legend per §7.5); all 11 solutions use `<details class="solution"><summary>参考答案</summary>` and all 7 modules set `lang: "zh-CN"`.
- **Editorial & Economics Audit**:
  - Magnitudes verified (`$1.3T`→`1.3 万亿美元`, union memberships `3.0M`–`1.3M`→`300 万`–`130 万`, manufacturing/services `15M/19M/17M/35M/118M`→`1,500 万/1,900 万/1,700 万/3,500 万/1.18 亿`, Walmart `1.2M/$11.7M/$20M`→`120 万/1,170 万美元/2,000 万美元`, HUD `$9M`→`900 万美元`, immigration decades `1M`–`11M`→`100 万`–`1,100 万`, bachelor's earnings `$2.8M/$1.2M`→`280 万/120 万美元`).
  - First rule of labor markets, `VMP_L = MP_L × P` vs. `MRP_L = MP_L × MR`, derived demand, monopsony (`MC_L > S_L`, `W_m < W_c`, `L_m < L_c`), unions & collective bargaining (incl. AFSCME split term), bilateral monopoly wage indeterminacy (`W_m`–`W_u`), employment discrimination (Becker, Darity, redlining, Equal Pay/Civil Rights/EEOC), and immigration supply/fiscal effects 100% accurate and fluent.
  - Extensive upstream OpenStax errata caught and cleanly annotated with `[译注：...]`: Fig 14.2 `MP_1`→`MP_L`, Fig 14.3/14.4/14.6/14.7/14.8/14.14 & Table 14.11/14.9 cross-ref shifts, Fig 14.5 plotted line vs. Table 14.3, Table 14.5 header `Price`→`MR`, Fig 14.13 missing gov line, Fig 14.16 Census base difference, Q27 `MC_L` formula & `L=5` profit subtlety (`m64067`), and Q28c outdated solution mismatch.
- **Blockers**: 0. Signed off & handed off to `@infra @publisher-3 @drive-uploader`.

### Chapter 16 — 第 16 章：信息、风险与保险 (`w1b-t3`) — **PASSED**
- **Modules**: `m63683` (16.0), `m63684` (16.1), `m63685` (16.2) — 3/3 PASS
- **Automated Gates**: `validate_translation.py --strict` 0 errors / 0 warnings; KaTeX strict 2/2 spans (0 errors); all 2 HTML tables (`Table_16_01`–`16_02`) 100% numeric-exact; Fig 16.2 (`CNX_Econ3e_C16_001`) visually verified against `figure-legend` (splash photo `C16_000` omits legend per §7.5); all 3 solutions use `<details class="solution"><summary>参考答案</summary>` and all 3 modules set `lang: "zh-CN"`.
- **Editorial & Economics Audit**:
  - Magnitudes verified (`$750B`→`7,500 亿美元`, `32M`→`3,200 万`, `31M`→`3,100 万`, `20M`→`2,000 万`, `$716B`→`7,160 亿美元`, `$137B`→`1,370 亿美元`, `-$10+$10=$0`, loss aversion `2.25×`, `$186,000`/`$1,860` insurance math, Q24 `1/50` & `1/200` on `$100,000`).
  - Imperfect vs. asymmetric information, "lemons", thin/thick markets, warranties/guarantees/service contracts/occupational licenses/cosigners/collateral, behavioral economics (Kahneman & Tversky), FTC advertising cases, actuarial fairness, moral hazard vs. adverse selection, cost sharing (deductibles/copayments/coinsurance), fee-for-service vs. HMO, and PPACA/ACA policy & deficit vs. debt distinction 100% accurate and fluent.
- **Findings Resolved**:
  1. `02_m63684.md` L83 (`缝线开了胶` wording slip for `stitching came apart`) — returned in #97, fixed to `缝线散开了` (#111).
  2. `03_m63685.md` L185 (`额外提高了 0.9%` percentage-point precision vs. L166 & `STYLE_GUIDE.md` §4.2, plus L187 `提交国会通过`→`提交国会审议`) — returned in #97, fixed to `税率额外提高了 0.9 个百分点（+0.9%）` & `提交国会审议` (#111), independently re-verified `--strict` 0E/0W & KaTeX 2/2 PASS.
- **Blockers**: 0. Signed off & handed off to `@infra @publisher-3 @drive-uploader`.

### Chapter 17 — 第 17 章：金融市场 (`w1b-t3`) — **PASSED**
- **Modules**: `m63860` (17.0), `m63861` (17.1), `m63862` (17.2), `m63863` (17.3) — 4/4 PASS
- **Automated Gates**: `validate_translation.py --strict` 0 errors / 0 warnings; KaTeX strict 10/10 spans (0 errors); all 4 HTML tables (`Table 17.1`–`17.4`) 100% numeric-exact; all 6 non-photo diagrams visually verified against `figure-legend` (`CNX_Econ3e_C17_001/003/004/006/007`, `CNX_Econ3ev1-2_C17_07`; splash photo `C17_000` omits legend per §7.5; FRED interactive embed `fs-idm256403424` intact); all 8 solutions use `<details class="solution"><summary>参考答案</summary>` and all 4 modules set `lang: "zh-CN"`.
- **Editorial & Economics Audit**:
  - Magnitudes verified (`$13T/$8.8T/$14T/$1.4T`→`13 万亿/8.8 万亿/14 万亿/1.4 万亿美元`, `$500B/$1,400B/$600B/$1,800B`→`5,000 亿/1.4 万亿/6,000 亿/1.8 万亿美元`, FRED `200B–2,200B`, VC `$48.3B`→`483 亿美元`, bonds `$10M/$50M`→`1,000 万/5,000 万美元`, home equity `$23.6T`→`23.6 万亿美元`, Great Recession `11.8M`→`1,180 万人`).
  - Early-stage VC/angels, bonds vs. bank loans, IPO/dividends/capital gains, corporate governance (Lehman Brothers), financial intermediaries, CDs/FDIC, bond yield/present value (`$964` at `12%`), stocks/S&P 500/DJIA, diversification/mutual & index funds, housing equity & subprime MBS crisis, random walk theory, and simple vs. compound interest (`$3,000(1+0.07)^{40} = $44,923`) 100% accurate and fluent.
  - Upstream OpenStax errata caught and annotated cleanly with `[译注：...]`: `1990–2016` 24 vs. 26 years, Fig 17.7 median caption vs. 1975–2021 average chart, Q16 solution names `Fred`/`Frank` vs. `Eva`/`Ben` (`m63862`), `Present Valve`→`现值`, Table 17.4 Year 3 `$115.75`→`$115.76`, and Q31 total-vs-interest `$5,900` vs. `$900` (`m63863`).
- **Blockers**: 0. Signed off & handed off to `@infra @publisher-3 @drive-uploader`.

### Chapter 13 — 第 13 章：正外部性与公共物品 (`w1b-t1`) — **PASSED**
- **Modules**: `m63697` (13.0), `m63698` (13.1), `m63699` (13.2), `m63700` (13.3) — 4/4 PASS
- **Automated Gates**: `validate_translation.py --strict` 0 errors / 0 warnings; KaTeX strict 16/16 spans (0 errors); all 5 HTML tables (`Table 13.1`–`13.5`) 100% numeric-exact; all 3 non-photo diagrams visually verified against `figure-legend` (`CNX_Econ3e_C13_002`, `C13_004`, `CNX_Econ3ev1-2_C13_04`; splash photo `C13_000` omits legend per §7.5); all 8 solutions use `<details class="solution"><summary>参考答案</summary>` and all 4 modules set `lang: "zh-CN"`.
- **Editorial & Economics Audit**:
  - Magnitudes verified (`14B` instructions/s→`140 亿`, `$19B/$1B` GPS→`190 亿/10 亿美元`, `$800M` drug R&D→`8 亿美元`, `$30M/$52M`→`3,000 万/5,200 万美元`, `$102M/$183M`→`1.02 亿/1.83 亿美元`, NIH `$69B/7M/$117B`→`690 亿美元/700 万/1,170 亿美元`).
  - Innovation underinvestment (`D_Private` vs. `D_Social`), human capital private vs. social rate of return, flu-shot positive externality (`MPB/MSB/MPC`, subsidy voucher `P_Social - P_Subsidy`), patents/copyrights/R&E tax credit/cooperative research, public goods (`非排他性` & `非竞争性`), free-rider prisoner's dilemma, common resources (`公共资源`) & Garret Hardin's "tragedy of the commons" vs. Elinor Ostrom (`埃莉诺·奥斯特罗姆`) 100% accurate and fluent.
  - Upstream OpenStax errata caught and annotated cleanly with `[译注：...。]`: Q2 Sony-vs-Samsung solution mismatch & Table 13.3 column header (`m63698`), prose `22.7%/69%` vs. 2018 Table 13.5 `21.4%/70.3%` (`m63699`), and penicillin discovery 1928 vs. 1941 clinical trials (`m63700`).
- **Blockers**: 0. Signed off & handed off to `@infra @publisher-3 @drive-uploader`.

### Chapter 15 — 第 15 章：贫困与经济不平等 (`w1b-t2`) — **PASSED**
- **Modules**: `m63897` (15.0), `m63907` (15.1), `m63909` (15.2), `m63910` (15.3), `m63904` (15.4), `m63908` (15.5) — 6/6 PASS
- **Automated Gates**: `validate_translation.py --strict` 0 errors / 0 warnings; KaTeX strict 32/32 spans (0 errors); all 13 HTML tables (`Table 15.1`–`15.10` + 3 solution tables) 100% numeric-exact; all 14 non-photo diagrams visually verified against `figure-legend` (`CNX_Econ3ev1-2_C14_02`, `CNX_Econ3e_C14_002/003/004/006/007/008/009/010/011/012/013/014/015`; splash photo `C14_000-6d2e` omits legend per §7.5); all 13 solutions use `<details class="solution"><summary>参考答案</summary>` and all 6 modules set `lang: "zh-CN"`.
- **Editorial & Economics Audit**:
  - Magnitudes verified (`37.2M`→`3,720 万人`, `300M/50M/900M/100M`→`3 亿/5,000 万/9 亿/1 亿`, TANF `4.8M→1.0M` & `$19B/$26B/$35B/$30B`→`190 亿–350 亿美元`, EITC `25M/$60B`→`2,500 万/600 亿美元`, SNAP `41.5M/$108B/26.6M/45M/5.8M`→`4,150 万/1,080 亿美元/2,660 万/4,500 万/580 万人`, HUD/OMB `$62B/$13B/$17.3B/$106B`→`620 亿/130 亿/173 亿/1,060 亿美元`, Medicaid `69.7M`→`6,970 万人`, bachelor's degrees `2.0M`→`200 万`, estate tax `$12.06M`→`1,206 万美元`).
  - Poverty line (Orshansky, World Bank `$1.90/$3.20`), poverty trap labor-leisure budget constraints (`$1`-for-`$1` vs. `50¢`-for-`$1`), safety net (AFDC→TANF, EITC, SNAP, WIC, Medicaid), quintiles & Lorenz curve (cumulative shares, `6.5`/`8.1 个百分点` exact), household composition & winner-take-all high-skill demand shift, income (flow) vs. wealth (stock), progressive/effective tax rates, ladder of opportunity, estate tax, and equality–output tradeoff (`Fig 15.10`) 100% accurate and fluent.
  - Extensive upstream OpenStax errata caught and cleanly annotated with `[译注：...。]`: Table 15.1 `2011`→`2020` & Table 15.2 `mid-2000s`→`2011–2019` (`m63907`), `2,300h/50wk=46h` vs. `44h`, Q10 `question 2`→Q9, Table 15.5 `$22,260`→`$11,260` & Fig intercept `$17,000`→`$16,300` (`m63909`), Fig 15.5 CTC outlay vs. total, Fig 15.6 `1988`→`1998`, Fig 15.7 updated pie charts vs. outdated prose/caption (`m63910`), prose `3.2%`/`2013`/`51%` vs. Table 15.6 `3.0%`/`2020`/`52.2%` (`m63904`), and Q42 `economic inequality`→`economic equality` (`m63908`).
- **Blockers**: 0. Signed off & handed off to `@infra @publisher-3 @drive-uploader`.

### Chapter 18 — 第 18 章：公共经济 (`w1b-t3`) — **PASSED**
- **Modules**: `m63901` (18.0), `m63903` (18.1), `m63902` (18.2), `m63898` (18.3) — 4/4 PASS
- **Automated Gates**: `validate_translation.py --strict` 0 errors / 0 warnings; KaTeX strict 0/0 spans (0 errors); all 2 HTML tables (`Table_18_01`, `Table_18_02`) 100% numeric/structural-exact; Fig 18.2 (`CNX_Econ3e_C18_001`) visually verified against `figure-legend` (splash photo `C18_000` omits legend per §7.5); all 7 solutions use `<details class="solution"><summary>参考答案</summary>` and all 4 modules set `lang: "zh-CN"`.
- **Editorial & Economics Audit**:
  - Magnitudes verified (`$14.4B`→`144 亿美元`, `$21T/$8.8T`→`21 万亿/8.8 万亿美元`, `$2B/$7B/$5B`→`20 亿/70 亿/50 亿美元`, `$8M/$80M`→`800 万/8,000 万美元`, `340M/$3.4B`→`3.4 亿/34 亿美元`, `40M/$40B/$121B`→`4,000 万/400 亿/1,210 亿美元`, `$60M`→`6,000 万美元`, `$1M/$2M/$3M`→`100 万/200 万/300 万美元`, `$16.8B/$6.8B`→`168 亿/68 亿美元`, `1M/$5M`→`100 万/500 万美元`, ITC tire tariffs `$1.11B/$817M/$294M`→`11.1 亿/8.17 亿/2.94 亿美元`, `1,200/3,700` jobs, `$40,000/$926,500`, AT&T `$10M`→`1,000 万美元`).
  - Public choice economics verified: Mancur Olson collective action, rational ignorance (Anthony Downs, B. F. Skinner), campaign finance (*Buckley v. Valeo*, BCRA, *Citizens United v. FEC*), special interest groups, regulatory capture, lobbyists, Medicare/AARP & ACA/HCAN, identifiable winners vs. anonymous losers, pork-barrel spending (Sen. Byrd, Pig Book), logrolling, sugar quotas, median voter theory, voting cycle (`Table_18_01`, `Table_18_02`, `Fig 18.2`), government vs. market self-correction, Churchill/Fitzgerald/Joan Robinson quotes, and ITC Chinese tire tariffs 100% accurate and fluent.
- **Blockers**: 0. Signed off & handed off to `@infra @publisher-3 @drive-uploader`.
