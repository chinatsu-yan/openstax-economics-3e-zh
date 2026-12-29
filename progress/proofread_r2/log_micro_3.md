# Round 2 Deep Proofreading Log — Microeconomics Slice 3 (`ch09`–`ch13`)

- **Editor**: `proof-m3`
- **Date**: 2026-12-29
- **Scope**: 5 chapters, 22 / 22 modules read 100% side-by-side against `source_en/`
- **Modified Chapter Slugs**: `ch09`, `ch10`, `ch11`, `ch12`, `ch13`
- **Modified Modules**: 16 / 22 modules (6 modules verified clean with zero needed changes: `m63855`, `m63889`, `m63690`, `m63695`, `m63696`, `m63699`)
- **Total Itemized Fixes**: **46** (resolving 8/8 actionable baseline forensic warnings + 38 deep editorial, semantic, economics, typography, and legend-alignment fixes; 1 upstream OpenStax empty `#` self-link warning retained per Coordinator ruling `#306`)

---

## Verification Summary

| Chapter | Modules | Modified Modules | Itemized Fixes | `validate_translation.py --strict` | `deep_proofread_audit.py --chapter` | Notes |
| :--- | :---: | :---: | ---: | :---: | :---: | :--- |
| `ch09` | 3 (`m63911`, `m63913`, `m63942`) | 3 | 16 | **PASS (0E / 0W)** | **0E / 0W / 0I** | Resolved 3 `math_bare_comma` warnings (`m63942:211`) |
| `ch10` | 3 (`m63855`, `m63857`, `m63856`) | 2 | 5 | **PASS (0E / 0W)** | **0E / 0W / 0I** | `m63855` verified clean; visually verified `C10_011`/`C10_012` JPG labels |
| `ch11` | 5 (`m63886`–`m63891`) | 4 | 8 | **PASS (0E / 0W)** | **0E / 1W\* / 0I** | Resolved 3 `math_bare_comma` (`m63887`) + `厂商`→`企业` (`m63888:40`); \*sole WARN is upstream `#` self-link `m63888:70` kept per `#306` |
| `ch12` | 7 (`m63688`–`m63696`) | 4 | 5 | **PASS (0E / 0W)** | **0E / 0W / 0I** | Visually verified `C12_005` PPF erratum; all tables/errata `[译注]` audited |
| `ch13` | 4 (`m63697`–`m63700`) | 3 | 12 | **PASS (0E / 0W)** | **0E / 0W / 0I** | Resolved `straight_quote` (`m63698:33`); confirmed `C13_002` legend aligned with `proof-svg` (`3,000 万美元`/`5,200 万美元`) & aligned `C13_004` legend (`$D_{\text{Social}}$`) |
| **Total** | **22** | **16** | **46** | **22/22 PASS (0E / 0W)** | **0E / 1W\* / 0I** | **0 actionable warnings remaining** |

---

## Baseline Forensic Findings Resolution (`scan_slices/micro_3.json`)

All **9 baseline WARN** items (plus the 1 cross-checked SVG unit finding) accounted for:

1. `m63942:211` (`math_bare_comma` ×3) — **FIXED**: Wrapped thousand commas as `{,}` (`4{,}000`, `1{,}650`, `2{,}350`) in inline KaTeX.
2. `m63887:88` (`math_bare_comma` ×1) — **FIXED**: `10,000` → `10{,}000` in `$\text{HHI} = 100^2 = 10{,}000$`.
3. `m63887:96` (`math_bare_comma` ×2) — **FIXED**: `2,000` → `2{,}000` and `5,952` → `5{,}952` in inline KaTeX.
4. `m63888:40` (`term_variant` ×1) — **FIXED**: `计算机软件厂商` → `计算机软件企业` (canonical `'企业'`).
5. `m63888:70` (`broken_link_target` ×1) — **DOCUMENTED UPSTREAM EXCEPTION (`#306`)**: Kept `[管制反竞争行为](#)` intact to preserve 1:1 link parity with `source_en/ch11/03_m63888.md` (`[Regulating Anticompetitive Behavior](#)`) and `validate_translation.py --strict` 0E/0W; `proof-verifier` will reclassify source-mirrored `#` as INFO.
6. `m63698:33` (`straight_quote` ×1) — **FIXED**: Replaced ASCII straight quotes `"..."` around Turing's 1936 paper title with Chinese curly quotes `“...”`.
7. SVG cross-check (`media_zh/CNX_Econ3e_C13_002.svg`, `m63698`) — **VERIFIED ALIGNED**: Confirmed `proof-svg` (`#310`) updated SVG text to `3,000 万美元` / `5,200 万美元`, matching `translated_zh/ch13/02_m63698.md` Figure 13.2 caption and `<div class="figure-legend">` 100%.

---

## Itemized Proofreading Edits by Chapter & Module

### Chapter 9 (`ch09` — 垄断)

#### `translated_zh/ch09/01_m63911.md` (`m63911`, 4 fixes)
1. **Fig. 9.1 caption**: `迫使英国正式承认美利坚联盟国` → `力图促使英国正式承认美利坚联盟国` (more faithful to "trying to sway Great Britain").
2. **Bring It Home**: `《茶叶法》（*Tea Act*）` → `《茶叶法》（Tea Act）` (remove italics on statute title per `STYLE_GUIDE.md` §9.2).
3. **Bring It Home**: `必将派出‘莫霍克人’登船进行一番不受欢迎的‘拜访’。` → `必将由‘莫霍克人’登船进行一番不受欢迎的拜访。` (closer to "pay them an unwelcome visit by The Mohawks" without extraneous inner quotes).
4. **Body para 4**: `2013 年，全球最畅销的个人电脑中` → `2013 年，最常见售出的个人电脑中` (faithful to "the most commonly sold personal computers", avoiding unstated "全球").

#### `translated_zh/ch09/02_m63913.md` (`m63913`, 5 fixes)
5. **Learning Objectives**: `解释规模经济和对自然资源的控制如何促使法定垄断的形成` → `解释规模经济和对自然资源的控制如何使得法定垄断的形成成为必要` (faithful to "led to the necessary formation").
6. **Legal Monopoly**: `以确保消费者能够获得充足的此类产品或服务。` → `以确保消费者能够获得适当数量的此类产品或服务。` (faithful to "an appropriate amount").
7. **Intimidating Potential Competition**: `在 2000 年代初，ValuJet 曾指控达美航空` → `在 21 世纪初，ValuJet 航空曾指控达美航空` (per `STYLE_GUIDE.md` §4.2 and clarifies airline name).
8. **Summary**: `专利/商标与版权保护` → `专利、商标与版权保护` (Chinese enumeration comma instead of ASCII slash).
9. **Problem 17**: `市场价格将会发生什么变化？` → `市场价格将会发生什么变化。` (imperative "Estimate what would happen..." takes period).

#### `translated_zh/ch09/03_m63942.md` (`m63942`, 7 fixes)
10. **Clear It Up ("什么界定了‘市场’？")**: `关于替代品究竟算不算“近似”的争论依然充满争议。` → `关于替代品究竟算不算“近似”，依然充满争议。` (eliminates tautological "争论……充满争议").
11. **Total Cost & Total Revenue**: Relocated Table 9.2 `TC=750 vs 775` `[译注：...]` from mid-paragraph of Total Revenue to the end of the preceding paragraph where Table 9.2's Total Cost column is introduced.
12. **Figure 9.5 `<div class="figure-legend">`**: Updated y-axis description from `纵轴原图标注为 Total Cost/Total Revenue ($)（[译注：...]）` to `纵轴为边际成本 / 边际收益（美元）[译注：英文原书图 9.5 纵轴误标为 Total Cost/Total Revenue ($)，中译版插图已据实更正。]` so it accurately describes the rendered localized L2 SVG `CNX_Econ3e_C09_005.svg`.
13–15. **Step 3 arithmetic (line 211 — 3 baseline `math_bare_comma` warnings)**: Replaced bare commas with `{,}` in `$5 \times 800\text{ 美元} = 4{,}000\text{ 美元}$`, `$5 \times 330\text{ 美元} = 1{,}650\text{ 美元}$`, and `$4{,}000\text{ 美元} - 1{,}650\text{ 美元} = 2{,}350\text{ 美元}$`.
16. **Closing Bring It Home**: `《解放黑人奴隶宣言》（*Emancipation Proclamation*）` → `《解放黑人奴隶宣言》（Emancipation Proclamation）` (consistent with `STYLE_GUIDE.md` §9.2).

---

### Chapter 10 (`ch10` — 垄断竞争与寡头垄断)

#### `translated_zh/ch10/01_m63855.md` (`m63855`, 0 edits)
- Verified 100% side-by-side against `source_en/ch10/01_m63855.md`; clean and faithful.

#### `translated_zh/ch10/02_m63857.md` (`m63857`, 2 fixes)
17. **Differentiated Products**: `全新人体工学设计` → `为提升舒适感而全新设计` (faithful to "newly redesigned for your comfort").
18. **Perceived Demand**: `垄断竞争企业面临的需求曲线只是构成整体市场需求曲线的众多企业之一` → `垄断竞争企业面临的需求曲线，只是构成整体市场需求曲线的众多企业需求曲线之一` (fixes subject-object grammatical mismatch).
- *Note*: Preserved `1800` (without comma) in Clear It Up ("Over 1800 golf balls") and `利润最大化的` (`canonical_glossary.json` exact `zh`) to keep `validate_translation.py --strict` at 0W.

#### `translated_zh/ch10/03_m63856.md` (`m63856`, 3 fixes)
19. **Clear It Up (Lysine cartel)**: `24 至 30 个月` → `24—30 个月` (range dash per `STYLE_GUIDE.md` §9.1).
20. **Closing Bring It Home**: `‘限制彼此间的竞争烈度，清理市场秩序’` → `‘限制彼此间的竞争烈度，清理市场’` (faithfully preserves the detergent cartel's "clean up the market" pun).
21. **Self-Check Q13(b) solution**: `如在下图中所示` → `如下图所示` (removes redundant `在`).
- *Note*: Visually inspected `media/CNX_Econ3e_C10_011.jpg` (`Pm`/`Qm`) and `C10_012.jpg` (`Pcc`/`Qcc`) and verified Problem 21 Table 10.7 `[译注]` payoff ordering erratum.

---

### Chapter 11 (`ch11` — 垄断与反垄断政策)

#### `translated_zh/ch11/01_m63886.md` (`m63886`, 1 fix)
22. **Bring It Home**: `在企业规模与市场上更多竞争者数量之间` → `在企业规模与市场上的更多竞争者之间` (removes redundant `数量`).

#### `translated_zh/ch11/02_m63887.md` (`m63887`, 3 fixes)
23. **Work It Out Step 1 (line 88 — baseline `math_bare_comma`)**: `$\text{HHI} = 100^2 = 10,000$` → `$\text{HHI} = 100^2 = 10{,}000$`.
24. **Work It Out Step 5 (line 96 — baseline `math_bare_comma`)**: `$5(20^2) = 2,000$` → `$5(20^2) = 2{,}000$`.
25. **Work It Out Step 5 (line 96 — baseline `math_bare_comma`)**: `$77^2 + 23(1^2) = 5,952$` → `$77^2 + 23(1^2) = 5{,}952$`.
- *Note*: Verified all four-firm concentration ratio & HHI arithmetic, US antitrust statute terms (`《谢尔曼反托拉斯法》`, `《克莱顿反托拉斯法》`/`《克莱顿法》`, `《塞勒-基福弗法案》`, `联邦贸易委员会`), and Table 11.1 `106% vs 100%` `[译注]`.

#### `translated_zh/ch11/03_m63888.md` (`m63888`, 2 fixes + 1 upstream exception)
26. **Restrictive Practices (line 40 — baseline `term_variant`)**: `计算机软件厂商` → `计算机软件企业` (standardized to book canonical `'企业'`).
27. **Clear It Up (Microsoft)**: `且各类应用软件均与 Windows 兼容` → `且各类计算机软件功能均与 Windows 兼容` (more faithful to "computer software capabilities were compatible with Windows").
- **Upstream `#` Self-Link Exception (line 70, Coordinator ruling `#306`)**: Retained `[管制反竞争行为](#)` to match `source_en/ch11/03_m63888.md` (`[Regulating Anticompetitive Behavior](#)`) and preserve `validate_translation.py --strict` 0E/0W.

#### `translated_zh/ch11/04_m63889.md` (`m63889`, 0 edits)
- Verified 100% side-by-side (natural monopoly points `A`/`B`/`C`/`F`, Table 11.5 & Table 11.6 arithmetic, `CNX_Econ3e_C11_003.svg` labels, and visually inspected `media/CNX_Econ3e_C11_005.jpg` legend colors); clean and accurate.

#### `translated_zh/ch11/05_m63891.md` (`m63891`, 2 fixes)
28. **Clear It Up (Airlines)**: `《航空业放松管制法》（*Airline Deregulation Act*）` → `《航空业放松管制法》（Airline Deregulation Act）` (`STYLE_GUIDE.md` §9.2).
29. **Effects of Deregulation**: `导致大型投资银行雷曼兄弟（Lehman Brothers）倒闭，美联银行（Wachovia）等多家大型商业银行陷入困境` → `导致大型投资银行雷曼兄弟（Lehman Brothers）以及美联银行（Wachovia）等多家大型商业银行倒闭` (faithful to "led to the failure of Lehman Brothers, ... numerous large commercial banks, such as Wachovia").

---

### Chapter 12 (`ch12` — 环境保护与负外部性)

#### `translated_zh/ch12/01_m63688.md` (`m63688`, 1 fix)
30. **Body para 1**: `因污染极其严重而竟自燃起火` → `因污染极其严重竟然自燃起火` (eliminates awkward `而竟` phrasing).

#### `translated_zh/ch12/02_m63689.md` (`m63689`, 2 fixes)
31. **Intro para**: `美国经济规模扩大了 3.5 倍以上` → `美国经济规模扩大至原来的 3.5 倍以上` (eliminates 3.5× vs 4.5× Chinese multiplier ambiguity for "increased by more than 3.5-fold").
32. **Self-Check Q3(d) solution**: `价格将上升。` → `价格将上升` (punctuation consistency with Q3(a)–(c)).

#### `translated_zh/ch12/03_m63690.md` (`m63690`, 0 edits)
- Verified 100% side-by-side (`《清洁空气法》`, `《清洁水法》`, EPA, command-and-control shortcomings); clean and accurate.

#### `translated_zh/ch12/04_m63691.md` (`m63691`, 1 fix)
33. **Marketable Permits**: Converted inline parenthetical pun note `（原文“free of charge”兼有“免费”与“不带电荷”双关，作者笑称并无意玩文字游戏）` to standard `[译注：英文原书此处作 free of charge (no pun intended)，因前文提及发电厂，free of charge 兼有“免费”与“不带电荷”双关。]`.
- *Note*: Verified all Pigouvian charge, Table 12.6 lead permit, and Self-Check Q20 Table 12.7/12.8 arithmetic (`$59,500` vs `$56,300`).

#### `translated_zh/ch12/05_m63693.md` (`m63693`, 1 fix)
34. **Ecotourism**: `露宿野外、茹毛饮血并近距离接触野生动物` → `席地露宿、啃食植物根茎并近距离接触野生动物` (fixes mistranslation of "sleeping on the ground, eating roots" — `茹毛饮血` means eating raw meat/blood).
- *Note*: Verified all billion/trillion/million magnitude conversions (`$200B`→`2,000 亿`, `$500B`→`5,000 亿`, `$22T`→`22 万亿`, `$110B`→`1,100 亿`, `1.56B`→`15.6 亿`, `$7.4M`/`$10.5M`/`$3M`/`$50M`) and Q28/Q29 `[译注]` errata.

#### `translated_zh/ch12/06_m63695.md` (`m63695`, 0 edits)
- Verified 100% side-by-side (international externalities, Paris Agreement, Q35 prisoner's dilemma payoff table); clean and accurate.

#### `translated_zh/ch12/07_m63696.md` (`m63696`, 0 edits)
- Verified 100% side-by-side (PPF efficiency, Keystone XL `[译注]`, Q40 Table 12.13 `S` erratum visually confirmed against `media/CNX_Econ3e_C12_005.jpg`, Review Q41 `[译注]`); clean and accurate.

---

### Chapter 13 (`ch13` — 正外部性与公共物品)

#### `translated_zh/ch13/01_m63697.md` (`m63697`, 2 fixes)
35. **Body para 1**: `仍在为全球众多用户免费提供 GPS 服务` → `仍在为全球众多用户提供 GPS 服务` (faithful to "still provides GPS for many of the world's users" without inserting unstated "免费").
36. **Body para 3**: `马祖卡托是众多知名经济学家中的一员` → `马祖卡托是数位知名经济学家中的一员` (faithful to "one of several prominent economists").

#### `translated_zh/ch13/02_m63698.md` (`m63698`, 3 fixes)
37. **Intro bullet 4 (line 33 — baseline `straight_quote`)**: `（"On Computable Numbers, with an Application to the Entscheidungsproblem"）` → `（“On Computable Numbers, with an Application to the Entscheidungsproblem”）`.
38. **Figure 13.3 `<div class="figure-legend">`**: Aligned social demand curve notation `$D_s$` → `$D_{\text{Social}}$` to match rendered L2 SVG `CNX_Econ3e_C13_004.svg` and body prose. (Also verified Figure 13.2 legend `3,000 万美元` / `5,200 万美元` matches `proof-svg`'s updated `CNX_Econ3e_C13_002.svg` 100%.)
39. **Glossary (`external benefits (or positive externalities)`)**: `给并未购买带来该外部性的商品或服务的第三方所造成的有利溢出效应` → `给并未购买产生该外部性的商品或服务的第三方所带来的有利溢出效应` (replaces negative collocation `造成` with `带来` and eliminates repetition).

#### `translated_zh/ch13/03_m63699.md` (`m63699`, 0 edits)
- Verified 100% side-by-side (IP/patents/copyright, Fig. 13.4 visually confirmed against `media/CNX_Econ3ev1-2_C13_04.jpg`, Table 13.5 2018 NSF data + `[译注]`, NIH `$69B`→`690 亿` / `7M`→`700 万` / `$117B`→`1,170 亿`); clean and accurate.

#### `translated_zh/ch13/04_m63700.md` (`m63700`, 7 fixes)
40–45. **Cross-chapter terminology consistency**: Standardized `比萨` → `披萨` across 6 occurrences (body + Self-Check Q16 & solution) to align with `ch10/02_m63857.md`.
46. **Common Resources**: `捕捞许可证、捕捞配额上限和缩短休渔期外捕捞季等简便措施` → `捕捞许可证、捕捞限额和缩短捕捞季等简便措施` (eliminates convoluted `缩短休渔期外捕捞季` for "shorter fishing seasons").
