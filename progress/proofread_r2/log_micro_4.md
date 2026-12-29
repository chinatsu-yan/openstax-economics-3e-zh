# Round 2 Proofreading Log — `proof-m4` (Microeconomics Ch14–Ch18)

- **Editor**: `proof-m4` (Round 2 Senior Proofreading Editor)
- **Scope**: `ch14`–`ch18` (5 chapters, 24 modules, 100% line-by-line side-by-side review against `source_en/`)
- **Forensic Baseline (`scan_slices/micro_4.json`)**: 0E / 6W / 0I (`term_variant` ×1, `math_bare_comma` ×3, `halfwidth_punct` ×2) → **100% resolved (0E / 0W / 0I)**
- **Modified Chapter Slugs**: `ch14`, `ch15`, `ch16`, `ch17`, `ch18`
- **Modified Modules**: 13 / 24 (`m63935`, `m63937`, `m63938`, `m63939`, `m64067`, `m64068`, `m63910`, `m63908`, `m63684`, `m63685`, `m63862`, `m63863`, `m63898`); 11 / 24 verified clean (`m63940`, `m63897`, `m63907`, `m63909`, `m63904`, `m63683`, `m63860`, `m63861`, `m63901`, `m63903`, `m63902`)
- **Total Itemized Edits**: **33** (6 forensic warnings + 27 deep economics/math/legal/idiom/typography fixes)
- **Final Automated Verification**:
  - `scripts/validate_translation.py --module <id> --strict` (24/24 modules): **24 PASS, 0 errors, 0 warnings**
  - `scripts/deep_proofread_audit.py --chapter <slug>` (`ch14`–`ch18`): **0 errors, 0 warnings, 0 info**

---

## Chapter 14 (`ch14`) — 劳动力市场与收入 (7 modules, 13 edits across 6 modules)

### `translated_zh/ch14/01_m63935.md` (14.0 — 1 edit)
1. **Line 21 (math precision)**: `上涨了近 2.5 倍` → `增至原来的近 2.5 倍`
   - *Reason*: EN reads "increased by a factor of almost 2.5" (~2.5×). In Chinese, `上涨了 2.5 倍` denotes +250% (3.5×), whereas `增至原来的近 2.5 倍` unambiguously matches ×2.5.

### `translated_zh/ch14/02_m63937.md` (14.1 — 3 edits)
2. **Line 83 (economics/translationese)**: `因此，我们对劳动的需求是从对企业产出的需求中派生出来的。` → `因此，劳动需求是从市场对企业产出的需求中派生出来的。`
   - *Reason*: EN "Thus, we derive the demand for labor from the demand for the firm’s output" refers to analytical derivation, not "our demand for labor".
3. **Line 242 (translationese/redundancy)**: `出于担心减少工会工作岗位的恐惧` → `因为担心工会工作岗位减少`
   - *Reason*: Removes redundant "担心……的恐惧" rendering of "out of a fear".
4. **Line 282 (idiom clarity)**: `罢工及工会引发的其他中断` → `罢工及工会引发的其他生产中断`
   - *Reason*: Clarifies bare `中断` ("other disruptions") in production context.

### `translated_zh/ch14/03_m63938.md` (14.2 — 3 edits)
5. **Line 48 (legal/domain precision)**: Table 14.7 Civil Rights Act of 1964: `国籍` → `原籍国`
   - *Reason*: Title VII prohibits discrimination based on `national origin` (`原籍国`), distinct from citizenship (`国籍`).
6. **Line 57 (legal/domain precision)**: Table 14.7 Lilly Ledbetter Fair Pay Act of 2009: `国籍` → `原籍国`
   - *Reason*: Same (`national origin`).
7. **Line 107 (term consistency)**: `劳动边际成本（MC<sub>L</sub>）` → `劳动的边际成本（MC<sub>L</sub>）`
   - *Reason*: Standardizes with canonical glossary entry `劳动的边际成本` used earlier in the same sentence and section.

### `translated_zh/ch14/04_m63939.md` (14.3 — 1 edit)
8. **Line 119 ([Forensic WARN `term_variant`])**: `日本和欧洲厂商` → `日本和欧洲企业`
   - *Reason*: Replaces cross-chapter variant `厂商` with canonical book term `企业` (and avoids repeating `制造商` in the same sentence).

### `translated_zh/ch14/05_m63940.md` (14.4 — 0 edits)
- Verified side-by-side against `source_en/ch14/05_m63940.md`; accurate bilateral monopoly exposition and accurate `[译注]` on OpenStax's legacy figure cross-reference.

### `translated_zh/ch14/06_m64067.md` (14.5 — 3 edits)
9. **Line 21 (broken syntax & faithfulness)**: `尽管有一些杰出贡献者克服了这些障碍——例如……领域。……美国经济中最具活力的行业之一。` → `不过，仍有一些杰出贡献者克服了这些障碍。例如……领域。……美国经济中最重要的行业之一。`
   - *Reason*: Fixed ungrammatical dangling `尽管` clause with no main clause; corrected `最具活力的` → `最重要的` to match EN "one of the most important in the U.S. economy".
10. **Line 47 (labor-economics precision)**: `20 岁及以上女性的就业率为 56.0%，同期 20 岁及以上男性的就业率为 67.6%` → `20 岁及以上女性中有 56.0% 处于就业状态，同期 20 岁及以上男性中这一比例为 67.6%`
    - *Reason*: EN "56.0% of women aged 20 and over held jobs" is the employment-population ratio, not the labor-force employment rate (`1 − unemployment rate`).
11. **Line 101 (legal/domain precision)**: Civil Rights Act of 1964: `国籍` → `原籍国`
    - *Reason*: Consistent with `03_m63938.md` (`national origin`).

### `translated_zh/ch14/07_m64068.md` (14.6 — 2 edits)
12. **Line 21 (math precision)**: `由于美国总人口在 20 世纪大约翻了三倍` → `由于美国总人口在 20 世纪大约增至原来的三倍`
    - *Reason*: EN "roughly tripled" = 3×; in Chinese `翻了三倍` means 4× or 8× (2³).
13. **Line 43 (consistency & idiom)**: `合法高技能 H1B 移民配额，特朗普政府对移民采取了明显更为负面的立场。` → `合法高技能 H-1B 移民配额，特朗普政府对移民采取了明显更为消极的立场。`
    - *Reason*: Standardizes `H-1B` notation with line 41; `消极` contrasts cleanly with `积极得多` ("more positive") in the following sentence.

**ch14 QA**: `validate_translation.py --strict` 7/7 PASS (0E/0W); `deep_proofread_audit.py --chapter ch14` 0E/0W/0I.

---

## Chapter 15 (`ch15`) — 贫困与经济不平等 (6 modules, 4 edits across 2 modules)

### `translated_zh/ch15/01_m63897.md` (15.0 — 0 edits)
- Verified side-by-side; Census 2020 household medians ($67,521 / $86,372 / $40,464), 37.2M (3,720 万) / 11.4%, and budget arithmetic ($17,916 / $6,000 / $17/day) all exact.

### `translated_zh/ch15/02_m63907.md` (15.1 — 0 edits)
- Verified side-by-side; Orshansky poverty line, Table 15.1 (2020), Table 15.2 (World Bank $1.90/$3.20), Medicaid distinction, and magnitude conversions (300M→3 亿, 50M→5,000 万, 900M→9 亿, 100M→1 亿) all exact.

### `translated_zh/ch15/03_m63909.md` (15.2 — 0 edits)
- Verified side-by-side; poverty-trap budget lines, Tables 15.3–15.5, and `[译注]` notes correcting OpenStax's arithmetic typos (44 vs 46 hrs/wk; $22,260 vs $11,260; $17,000 vs $16,300 intercept) all exact.

### `translated_zh/ch15/04_m63910.md` (15.3 — 3 edits)
14. **Line 41 (economics precision)**: `全美人均领取额约为 2,411 美元` → `全美平均领取额约为 2,411 美元`
    - *Reason*: EN "The average amount of EITC received nationwide was about $2,411" ($60B / 25M recipients ≈ $2,400 per recipient filing unit), not U.S. per capita (`人均`).
15. **Line 59 (domain accuracy)**: Three occurrences of `SNAP 参保人数` / `参保人数` → `SNAP 参与人数` / `参与人数`
    - *Reason*: SNAP (Supplemental Nutrition Assistance Program / food stamps) is a nutrition assistance program, not an insurance plan (`参保`).
16. **Line 69 (faithfulness & clarity)**: `低收入母婴及有子女母亲群体……无力承担养老院费用的老年人护理开支` → `低收入的有子女母亲群体……无力负担住房费用的老年人的养老院开支`
    - *Reason*: Faithful to EN "low-income mothers with children" (no "infants") and "nursing home costs for older people who cannot afford to pay for housing".

### `translated_zh/ch15/05_m63904.md` (15.4 — 0 edits)
- Verified side-by-side; all 72 cells of Table 15.6, Lorenz cumulative shares (Table 15.7), international quintiles (Table 15.8), percentage-point phrasing (`个百分点`), and Self-Check Q23–Q26 arithmetic all exact.

### `translated_zh/ch15/06_m63908.md` (15.5 — 1 edit)
17. **Line 40 (omitted unit)**: `平均税前收入为 1,679,000 美元` → `年均税前收入为 1,679,000 美元`
    - *Reason*: Restores EN "per year" (`$1,679,000 per year in pre-tax income`).

**ch15 QA**: `validate_translation.py --strict` 6/6 PASS (0E/0W); `deep_proofread_audit.py --chapter ch15` 0E/0W/0I.

---

## Chapter 16 (`ch16`) — 信息、风险与保险 (3 modules, 8 edits across 2 modules)

### `translated_zh/ch16/01_m63683.md` (16.0 — 0 edits)
- Verified side-by-side; ACA figures ($750B → 7,500 亿美元, 32M → 3,200 万人, 55%/42%/24%/12.8%) and terminology exact.

### `translated_zh/ch16/02_m63684.md` (16.1 — 2 edits)
18. **Line 35 (typography consistency)**: Two occurrences of `买方和/或卖方` → `买方和（或）卖方`
    - *Reason*: Matches Chinese editorial convention used across `ch14`–`ch18`.
19. **Line 218 (typography)**: `第 (a) 问和第 (b) 问` → `第（a）问和第（b）问`
    - *Reason*: Uses fullwidth Chinese parentheses in Chinese prose per Style Guide §9.1.

### `translated_zh/ch16/03_m63685.md` (16.2 — 6 edits)
20. **Lines 51–53 ([Forensic WARN `math_bare_comma`])**: Wrapped all 6 bare thousand-separator commas in `#fs-idm39038160` display math block: `$1{,}000`, `$15{,}000`, `$6{,}000`, `$30{,}000`, `$150{,}000`, `$186{,}000`.
    - *Reason*: Prevents KaTeX from inserting punctuation thin space after bare commas inside math mode.
21. **Line 103 (economics/domain accuracy)**: `<span class="term" data-en="health maintenance organization (hmo)">健康维护组织（HMO，health maintenance organization）</span>按参保人数向医疗服务提供方支付固定金额的报酬` → `<span class="term" data-en="health maintenance organization (hmo)">健康维护组织（HMO，health maintenance organization）</span>是指提供医疗服务并按参保人数收取固定金额报酬的机构`
    - *Reason*: Corrected inverted payment direction — EN defines an HMO as an organization that *provides* healthcare and *receives* a fixed capitation amount per enrollee (matching the module's own Glossary `<dd>`).
22. **Line 183 (Chinese collocation)**: `保障患有既往病史的个人` → `保障有既往病史的个人`
    - *Reason*: Fixes unidiomatic verb-object collocation (`患有` takes a disease, not `病史`).
23. **Line 187 (faithfulness)**: `对医疗机构可用于行政管理费用的支出比例设定上限` → `对医疗机构可用于行政管理费用的支出设定上限`
    - *Reason*: Faithful to EN "cap on the amount healthcare providers can spend on administrative costs".
24. **Line 189 (Chinese collocation)**: `拒绝为患有既往病史的人群承保` → `拒绝为有既往病史的人群承保`
    - *Reason*: Same collocation fix as line 183.
25. **Line 323 (translationese)**: `将向其遗产支付 100,000 美元` → `将作为其遗产赔付 100,000 美元`
    - *Reason*: Natural Chinese phrasing for "pay $100,000 to the estate of anyone who dies".

**ch16 QA**: `validate_translation.py --strict` 3/3 PASS (0E/0W); `deep_proofread_audit.py --chapter ch16` 0E/0W/0I.

---

## Chapter 17 (`ch17`) — 金融市场 (4 modules, 6 edits across 2 modules)

### `translated_zh/ch17/01_m63860.md` (17.0 — 0 edits)
- Verified side-by-side; all trillion/billion figures ($13T, $8.8T, $14T, $1.4T, Figure 17.2 and FRED embed $200B–$2.2T) exact.

### `translated_zh/ch17/02_m63861.md` (17.1 — 0 edits)
- Verified side-by-side; VC $48.3B (483 亿美元), bond examples ($10M / 8% / $800k; $50M = 10,000 × $5,000), IPO/secondary offering, Lehman Brothers, and Problem 15 share counts (100,000 total) all exact.

### `translated_zh/ch17/03_m63862.md` (17.2 — 3 edits)
26. **Line 74 ([Forensic WARN `math_bare_comma`])**: `$964 \times (1 + 0.12) \approx 1,080$` → `$964 \times (1 + 0.12) \approx 1{,}080$`
    - *Reason*: Wraps thousand-separator comma in KaTeX math mode.
27. **Line 75 ([Forensic WARN `halfwidth_punct`])**: `(1,080 美元 − 964 美元) / 964 美元 ≈ 12%` → `（1,080 美元 − 964 美元）÷ 964 美元 ≈ 12%`
    - *Reason*: Eliminates halfwidth parentheses adjacent to Chinese text (`元)`) and uses standard Chinese arithmetic presentation.
28. **Line 218 (typography consistency)**: `股票和/或债券` → `股票和（或）债券`
    - *Reason*: Consistent Chinese typography across chapters.

### `translated_zh/ch17/04_m63863.md` (17.3 — 3 edits)
29. **Line 42 (math precision)**: `将增值近十五倍` → `将增至原来的近十五倍`
    - *Reason*: EN "multiplied nearly fifteen fold" ($44,923 / $3,000 = 14.97×); avoids Chinese ambiguity where `增值十五倍` implies +1500% (16×).
30. **Line 46 ([Forensic WARN `math_bare_comma`])**: `3,000(1 + 0.07)^{40} = \$44,923` → `3{,}000(1 + 0.07)^{40} = \$44{,}923`
    - *Reason*: Wraps thousand-separator commas in KaTeX display math block `#eip-859`.
31. **Line 223 ([Forensic WARN `halfwidth_punct`])**: `本金 × (1 + 利率)<sup>时间</sup>` → `本金 ×（1 + 利率）<sup>时间</sup>`
    - *Reason*: Eliminates halfwidth parentheses adjacent to Chinese text (`率)`) and matches fullwidth style in Q31/Q32.

**ch17 QA**: `validate_translation.py --strict` 4/4 PASS (0E/0W); `deep_proofread_audit.py --chapter ch17` 0E/0W/0I.

---

## Chapter 18 (`ch18`) — 公共经济 (4 modules, 2 edits across 1 module)

### `translated_zh/ch18/01_m63901.md` (18.0 — 0 edits)
- Verified side-by-side; Mancur Olson *The Logic of Collective Action* (1965), Gettysburg Address, public choice framing exact.

### `translated_zh/ch18/02_m63903.md` (18.1 — 0 edits)
- Verified side-by-side; Anthony Downs (1957), B. F. Skinner (1948), 2020 campaign spending ($14.4B / $21T / $8.8T / $2B / $7B / $5B), *Buckley v. Valeo*, BCRA, *Citizens United* all exact.

### `translated_zh/ch18/03_m63902.md` (18.2 — 0 edits)
- Verified side-by-side; Chinese tire tariffs (35%/30%/25%), pollution cost/benefit ($8M×10=$80M vs 340M×$10=$3.4B), regulatory capture (`监管俘获`), Medicare Part D ($40B/$121B), HCAN ($60M), Pig Book (285/$16.8B vs 163/$6.8B, +75%/+147%), logrolling (`互投赞成票`), pork-barrel spending (`政治分肥支出`) all exact.

### `translated_zh/ch18/04_m63898.md` (18.3 — 2 edits)
32. **Line 59 (heading idiom)**: `## 对市场与政府的平衡看待 {#fs-idp3363952}` → `## 对市场与政府的平衡视角 {#fs-idp3363952}`
    - *Reason*: More natural Chinese textbook section heading for "A Balanced View of Markets and Government".
33. **Line 63 (fluency)**: `学完微观经济学至此` → `微观经济学学到此处`
    - *Reason*: Removes awkward `学完……至此` clash for EN "At this point in your study of microeconomics".

**ch18 QA**: `validate_translation.py --strict` 4/4 PASS (0E/0W); `deep_proofread_audit.py --chapter ch18` 0E/0W/0I.
