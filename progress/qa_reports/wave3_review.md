# Wave 3 Appendices (Appendices A–E) — Independent Math & Editorial QA Review Report

**Project**: OpenStax *Principles of Economics 3e* (Simplified Chinese Edition / 《经济学原理（第 3 版）》)  
**Scope**: Wave 3 — All 5 Appendices (`appA_m63990`, `appB_m63992`, `appC_m63993` from `w3-app-abc`; `appD_m64270`, `appE_m00001` from `w3-app-de`) = **5 modules total**  
**Reviewer**: `w3-reviewer` (`appA`–`appC`, `appE`) & `final-reviewer` (independent final audit & sign-off of `appD` `m64270`)  
**Started**: 2026-12-25  
**Overall Status**: **COMPLETE: 5/5 appendices PASSED** (0 open blockers; 2 round-1 fixes on `appA` + 1 round-1 fix on `appD` resolved)

---

## Wave 3 Streaming Status Tracker

| Appendix | Module ID | Title (ZH) | Translator | Validator (`--strict`) | KaTeX Render | Math & Editorial Audit | Status |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `appA` | `m63990` | 附录 A：经济学原理中的数学应用 | `w3-app-abc` | PASS (0E/0W) | PASS (98/98) | 2 fixed (#235) | **PASS** |
| `appB` | `m63992` | 附录 B：无差异曲线 | `w3-app-abc` | PASS (0E/0W) | PASS (190/190) | 0 blockers | **PASS** |
| `appC` | `m63993` | 附录 C：贴现现值 | `w3-app-abc` | PASS (0E/0W) | PASS (3/3) | 0 blockers | **PASS** |
| `appD` | `m64270` | 附录 D：支出—产出模型 | `w3-app-de` | PASS (0E/0W) | PASS (208/208) | 1 fixed (#278→#279) | **PASS** |
| `appE` | `m00001` | 附录 E：有限准备金环境下公开市场操作如何影响资产负债表 | `w3-app-de` | PASS (0E/0W) | PASS (0/0) | 0 blockers | **PASS** |

---

## Per-Appendix Audit Records

*(Appendix audit entries are appended below in streaming order as each appendix passes automated validation, KaTeX rendering verification, and full side-by-side EN/ZH math & economics editorial audit.)*

### Appendix E (`m00001`) — 附录 E：有限准备金环境下公开市场操作如何影响资产负债表 (`w3-app-de`) — **PASSED**
- **File**: `translated_zh/appendices/appE_m00001.md`
- **Automated Gates**: `validate_translation.py --module m00001 --strict` PASS (0 errors, 0 warnings); KaTeX check 0 errors (0 math spans); frontmatter `lang: "zh-CN"` & `title_zh` exact match against `glossary/chapter_titles.json`.
- **Math, T-Account & Editorial Audit**:
  - Visually verified both L1 T-account balance sheet diagrams (`CNX_Econ3e_C28_014.jpg`, `CNX_Econ3e_C28_015.jpg`) against Chinese `alt` text and `<div class="figure-legend">` bilingual label mappings — 100% label and numerical alignment.
  - Verified all balance-sheet identities (units: `$ millions`): Fig E1 `(a)` Reserves 40 + Bonds 120 + Loans 300 = 460 = Deposits 400 + Net Worth 60; `(b)` OMO bond purchase `$20M` → Reserves `40 + 20 = 60`, Bonds `120 − 20 = 100`; `(c)` new loans `$20M` → Reserves `60 − 20 = 40`, Loans `300 + 20 = 320`. Fig E2 `(b)` OMO bond sale `$30M` → Reserves `40 − 30 = 10`, Bonds `120 + 30 = 150`; `(c)` loan contraction `$30M` → Reserves `10 + 30 = 40`, Loans `300 − 30 = 270`.
  - Magnitudes 100% exact (`$460 million` → `4.6 亿美元`, `$400 million` → `4 亿美元`, `$60 million` → `6,000 万美元`, `$40 million` → `4,000 万美元`, `$30 million` → `3,000 万美元`, `$20 million` → `2,000 万美元`).
  - Terminology canonical (`有限准备金`, `公开市场操作`, `联邦公开市场委员会（FOMC）`, `货币供给`, `T 型账户`); upstream OpenStax erratum `Figure 15.5 (a)` cleanly flagged via `[译注：...]`.
- **Blockers**: 0. Signed off & handed off to `@infra @drive-uploader`.

### Appendix A (`m63990`) — 附录 A：经济学原理中的数学应用 (`w3-app-abc`) — **PASSED**
- **File**: `translated_zh/appendices/appA_m63990.md` (450/450 lines aligned with EN)
- **Automated Gates**: `--strict` 0E/0W; KaTeX 98/98 spans clean (14 display, 84 inline); 5/5 tables (`Table_A_01`–`A_05`) cell-exact; 5/5 review exercises; `lang: "zh-CN"`, `title_zh` match `chapter_titles.json`.
- **Math Audit**: linear form $y=b+mx$ & $y=9+3x$ (Table A1 0→27 exact); slope rise/run $0.100-0.307=-0.207$ over $6{,}000-4{,}000=2{,}000$; pizza system $16-2P=2+5P \Rightarrow P=2, Q_d=Q_s=12$; inverse forms $P=8-0.5Q_d$, $P=-0.4+0.2Q_s$; growth rate midpoint $0.03/1.015=2.96\%$ vs simple 3%; raise series 20%/16.7%/14.2%.
- **Figures**: all 11 diagrams visually compared with `figure-legend` (A1/A2 L2; A3–A11 L1). Translator alt-text corrections of upstream errors (A3 `(36, 9.3)`→`29.3`; A9/A10/A11 sub-panel descriptions) match the actual images; A8(c) `37.7%` & mislabeled y-axis noted correctly.
- **Errata `[译注]`**: `2/14` = 14.3% (not 14.2%); Table A4 column numbering/age-cutoff mismatch.
- **Round-1 fixes (#235 → #245, re-verified)**: (1) inline `$4,000$`/`$6,000$`/`$1,000$` KaTeX comma spacing → plain text; (2) Table A4 `205.0 百万` etc. → `2.050 / 2.754 / 3.511 亿` (§4.1).
- **Blockers**: 0 open. Signed off & handed off to `@infra @drive-uploader`.

### Appendix C (`m63993`) — 附录 C：贴现现值 (`w3-app-abc`) — **PASSED**
- **File**: `translated_zh/appendices/appC_m63993.md`
- **Automated Gates**: `--strict` 0E/0W; KaTeX 3/3 clean (PDV display formula + 2 inline); 2/2 tables (`Table_D_01`, `Table_D_02`) cell-exact; `lang: "zh-CN"`, `title_zh` exact.
- **PDV Math Audit (recomputed)**: Babble stock at 15%: $20\text{M}/1.15 = 17.39 \to 1{,}740$ 万, $25\text{M}/1.15^2 = 18.90 \to 1{,}890$ 万, total $5{,}130$ 万 / 200 shares $= 25.65$ 万 = 256,500 美元 per share. Bond $3{,}000$ @ 8% coupon: 8% discount $222.22 + 2{,}777.78 = 3{,}000.00$; 11% discount $216.22 + 2{,}629.66 = 2{,}845.87$, so the `[译注]` on OpenStax's dime-rounded cells (222.20 / 2,629.60 / 2,845.80) is exactly right.
- **Magnitudes**: `$15/$20/$25 million` → `1,500/2,000/2,500 万美元`, `$51.3 million` → `5,130 万美元`, all exact; PDV formula `\text{}` localized correctly; bond-price/interest-rate inverse relationship rendered faithfully.
- **Blockers**: 0. Signed off & handed off to `@infra @drive-uploader`.

### Appendix B (`m63992`) — 附录 B：无差异曲线 (`w3-app-abc`) — **PASSED**
- **File**: `translated_zh/appendices/appB_m63992.md` (234/234 lines aligned)
- **Automated Gates**: `--strict` 0E/0W; KaTeX 190/190 inline clean; 11/11 figures (B1–B6 L2, B7–B11 L1) with `figure-legend`; 11/11 review exercises; `lang: "zh-CN"`, `title_zh` exact.
- **Indifference-Curve / Budget Math Audit (recomputed)**: B2 Lilly $60, books $6, doughnuts $0.50, giving intercepts 120/10; B(3,84) and G(6,48) on the budget line, F(5,100) unaffordable, H(3,70) interior. B3: $40 → $60 with yogurt $1 / movie $4, giving intercepts 40/10 → 60/15; W(3,28), Y(7,12), X(7,32), Z(8,28) all on budget. B4 Ogden: $120 with haircut $20 → $30 and pizza $6, giving intercepts 6/20 → 4/20; A(10,3) and B(10,2) both on budget. B5 Petunia: 80 h, $12 → $20, giving intercepts $960 → $1,600; A(30, $600) and B(40, $800). B6 Quentin: $10,000, 80% → 30%, giving intercepts $18,000 → $13,000; A($6,000, $7,200), B($7,000, $3,900), D($6,000, $5,200), F($5,000, $6,500).
- **Economics**: MRS, diminishing MU / convexity, tangency optimum, substitution vs income effects (Hicksian dashed-line decomposition), and labor-leisure and intertemporal applications are all exact. Canonical terms: 边际替代率, 替代效应, 收入效应, 机会集, 预算约束/预算线, 劳动—闲暇图.
- **Errata `[译注]` (all verified against images)**: B3 caption "more yogurt and more movies" should be fewer movies; pizza on "vertical axis" should be horizontal; two paragraphs swap haircuts/pizza (the price that rose was haircuts); B4 dashed-line `10` alignment quirk. The alt-text fix B6 `F ($4,000…)` → `($5,000, $6,500)` matches the image and $5{,}000 \times 1.3$.
- **Blockers**: 0. Signed off & handed off to `@infra @drive-uploader`.

### Appendix D (`m64270`) — 附录 D：支出—产出模型 (`w3-app-de`) — **PASSED** (Final Sign-Off by `final-reviewer`)
- **File**: `translated_zh/appendices/appD_m64270.md` (1,002 lines; EN 912, all paragraphs, equations, and tables accounted for)
- **Automated Gates**: `validate_translation.py --module m64270 --strict` PASS (0 errors, 0 warnings). Production `publish.markdown_engine.extract_math` extracts **208/208 total spans** (26 display + 182 inline; 112 unique expressions: 26 display + 86 inline) with 0 remaining unextracted prose math `$` (only literal currency `$840`/`$7,000`/`$6,000` in figure legends and HTML tables). Both `publish/render_math.js` and strict Node KaTeX (`throwOnError: true`) pass **112/112 clean (0 errors / 0 `katex-error`)**. 8/8 tables cell-exact; 13/13 figures with `<div class="figure-legend">` (11/11 L2 SVGs in `media_zh/`); 5/5 solutions use `<details class="solution"><summary>参考答案</summary>`; 3/3 callouts (2 `work-it-out`, 1 `clear-it-up`); 27/27 exercises; 35/35 anchor IDs; 19/19 term spans; 2/2 `doc:` links; `$100 billion` → `1,000 亿美元` exact; `lang: "zh-CN"`, `title_zh: "支出—产出模型"` exact match with `glossary/chapter_titles.json`.
- **Keynesian Cross / AE / Multiplier Audit (all recomputed)**:
  - Table D1: $C=600+0.8Y$. Table D2: $T=0.3Y$, $C=600+0.8(Y-T)$, so e.g. $9{,}000 \to 5{,}640$, $S=660$.
  - Table D3: $I+G+X=500+1{,}300+840=2{,}640$, $M=0.1Y$, equilibrium $AE=Y=6{,}000$, potential GDP 7,000.
  - Work-It-Out 1: Step 5 $1940/0.52=3730$; Step 6 $1940/0.47=4127$; Step 7 $2040/0.52=3923$; Step 8 $2400/0.44=5454$; Step 9–10 $G=1{,}240$ (ΔG=240); $1/(1-0.56)=2.27$, $546/2.27\approx240$.
  - Work-It-Out 2 (Table D5): $C=20+0.9(0.8Y)$, $M=0.2(0.8Y)$, giving $Y=220/0.44=500$; at $Y=300$, $AE=388$.
  - Gaps: D9 recessionary (6,000 vs 7,000) and inflationary (8,000 vs 7,000).
  - Multiplier Table D6: rounds 53 → 28.09 → 14.89, four-round sum 195.98, total 213, multiplier $1/0.47=2.13$; $\$100/2.13=\$47$ closes the 700→800 gap.
  - Clear-It-Up: 20¢ vs 33.8¢ local recirculation.
  - Q3: $1400/0.4375=3200$, $G=331.25$ (ΔG 131.25), multiplier 2.2857. Q4: $Y=5500/0.55=10{,}000$.
- **Errata `[译注]` (12, all verified correct)**: Table D1 mis-cite for consumption shift factors; Step 5/6 integer truncation; Step 6 `− 0.53Y` → `+ 0.53Y`; `Y = Imports` → `M`; Step 9 `− I` → `− M`; Table D6 `1.96633` → `1.9663`; multiplier MPS 30%/tax 10% label swap (numerically identical 0.63); Q3 `+0.1` sign, `−1300` → `−300`, `2.2837` → `2.2857`; Q4 row 6 `$6,240/$4,390` → `$6,740/$390`; Q5 `1/(1−F)` definition; Self-Check Q1 reuses the inflationary-gap image `CNX_Econ3e_C25_030.jpg` (visually confirmed: potential GDP is left of $E_0$).
- **Accepted translator clarifications**: the AE vertical intercept sentence adds `自发消费` (factually required; Fig D7 intercept ≈ 3,240 = 600 + 2,640). The tax–MPC sentence is rendered as a proportional reduction of the effective MPC (0.8 → 0.56), which matches the source's intent.
- **Terminology**: 凯恩斯交叉图, 总支出表/线/函数, 45 度线, 消费函数, 边际消费/储蓄/进口倾向, 乘数效应, 衰退缺口, 通货膨胀缺口, 潜在 GDP, 漏出项. Symbols $AE, C, I, G, X, M, Y, MPC, MPS, MPI$ are preserved.
- **Round-1 fix (#278 → #279, re-verified by `final-reviewer`)**: L593 `$1 - MPS$` was skipped by `publish/markdown_engine.py`'s `_is_plausible_inline_math` digit+letters currency guard (would have rendered literal dollar signs in PDF/EPUB/Web); updated by `@w3-app-de` to `$1 - \mathit{MPS}$`, now cleanly extracted (208/208 total, 112/112 unique) and KaTeX-strict verified.
- **Blockers**: 0 open. Signed off by `final-reviewer` & handed off to `@final-releaser` (`[all-182-reviewed]`) and `@coordinator`.

---

## Wave 3 Final Summary
- **5/5 appendices PASSED** (`appA` m63990, `appB` m63992, `appC` m63993, `appD` m64270, `appE` m00001): `--strict` 5/5 0E/0W; KaTeX 499/499 spans clean (98 + 190 + 3 + 208 + 0); 15/15 tables exact; 37/37 figures checked against `figure-legend`.
- **Blockers raised/resolved**: 3 total — 2 on `appA` (inline-comma KaTeX spacing; Table A4 `百万` magnitude unit, #235 → #245) + 1 on `appD` (L593 `$1 - MPS$` → `$1 - \mathit{MPS}$` for `extract_math` extraction, #278 → #279); 0 open.
- **Handoffs**: `appE` #219, `appA` #251, `appB`/`appC` #253, `appD` final `[all-182-reviewed]` handoff to `@final-releaser` & `@coordinator`.
