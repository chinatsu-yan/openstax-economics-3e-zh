# OpenStax《经济学原理（第 3 版）》简体中文翻译风格与术语规范

> 本文档为 OpenStax *Principles of Economics 3e* 简体中文译本的最高风格与术语准则。全书所有章节的翻译、校对、插图本地化与自动化质检均须严格遵循本规范，并与 `glossary/canonical_glossary.json` 及 `glossary/chapter_titles.json` 保持 100% 一致。

---

## 一、总体原则与文体风格

1. **学术规范对标**：专业术语与经济学概念表述全面对标中文经济学界权威标准，包括全国科学技术名词审定委员会审定《经济学名词》、曼昆《经济学原理》、高鸿业《西方经济学》、范里安《微观经济学：现代观点》及克鲁格曼《宏观经济学》的成熟定译。
2. **教材清晰度与可读性**：保留 OpenStax 面向大学本科入门读者的亲切、明快、循循善诱的叙述风格。解释抽象模型时逻辑严密、措辞精准；叙述现实案例时生动自然、通俗易懂。
3. **杜绝“翻译腔”**：
   - 切忌机械保留英文被动语态（避免滥用“被……所……”），应转换为中文自然的主动句、无主句或“由……”“受到……”结构。
   - 切忌堆砌超长定语，合理拆分为符合中文流水句习惯的短句。
   - 切忌逐字直译虚词与介词短语（如避免生硬译作“在……的基础上”“为了……的目的”“它表明了这样一个事实，即……”）。
   - 人称处理：原文引导推导的 `we` 译作“我们”；直接面向读者的 `you` 结合语境自然译为“你”或隐含泛指主语（切忌生硬使用“您”）。
4. **忠实与适度本土说明**：不得擅自增删原书理论观点、案例事实或统计数据。遇到中国读者不熟悉的美国制度、法案或缩略语时，可在首次出现处以简短括号或 `[译注：...]` 补充背景，点到即止。

---

## 二、标准栏目名称与章末固定标题

### 2.1 OpenStax 五大教学栏目（Callouts）

在 Markdown 源文件中，必须完整保留 fenced directive 标识（如 `:::bring-it-home[...]`）和结尾 `:::`，仅翻译方括号内的专栏标题。**不要在方括号内重复添加栏目名**（构建系统会自动渲染栏目徽标）；在正文交叉引用时则统一使用下列带直角引号的标准中文栏目名：

| 源码指令 | 英文原名 | 标准中文栏目名 | Markdown 示例 |
| :--- | :--- | :--- | :--- |
| `:::learning-objectives` | Learning Objectives | 「学习目标」 | `:::learning-objectives` |
| `:::bring-it-home[...]` | Bring It Home | 「回归现实」 | `:::bring-it-home[为什么咖啡价格上涨？]` |
| `:::clear-it-up[...]` | Clear It Up | 「概念辨析」 | `:::clear-it-up[需求变动与需求量变动有何区别？]` |
| `:::work-it-out[...]` | Work It Out | 「实战演练」 | `:::work-it-out[计算需求价格弹性]` |
| `:::link-it-up[...]` | Link It Up | 「延伸阅读」 | `:::link-it-up[美国劳工统计局通胀计算器]` |
| `:::note[...]` | Note（通用说明盒） | 「补充说明」 | `:::note[数据来源说明]` |

> 正文交叉引用示例：`正如本章「回归现实」专栏所讨论的……`、`详细步骤请参见「实战演练」栏目。`

### 2.2 章末固定板块与参考答案标题

所有章节与模块的章末板块必须严格使用以下标准中文标题，并完整保留原始 `{#id}` 锚点：

| 英文原板块名 | 标准中文标题 | 说明 |
| :--- | :--- | :--- |
| Key Concepts and Summary | 核心概念与小结 | 保留原始锚点，如 `{#summary}` |
| Self-Check Questions | 自测题 | 保留题号与锚点 |
| Review Questions | 复习题 | 保留题号与锚点 |
| Critical Thinking Questions | 批判性思考题 | 保留题号与锚点 |
| Problems | 计算与应用题 | 保留题号与锚点 |
| Key Terms / Glossary | 核心术语表 | 保留 `## 核心术语表 {#glossary}` |
| Solution（折叠答案） | 参考答案 | 固定写作 `<details class="solution"><summary>参考答案</summary>...</details>` |

### 2.3 章节与附录标题

前言、第 1—34 章及附录 A—E 的中文标题已冻结于 `glossary/chapter_titles.json`。YAML Frontmatter 中的 `title_zh`、章首页标题及全书交叉引用（如 `第 5 章《弹性》`）必须与 `chapter_titles.json` 逐字一致。

---

## 三、经济学核心概念辨析红线

以下概念属于经济学教学的核心分水岭，全书翻译必须严格恪守标准译名，**严禁混用或使用禁止误译**（自动化校验脚本将对禁译词报错）：

| 英文原词 | 标准中文译名 | 禁止误译 | 辨析要点 |
| :--- | :--- | :--- | :--- |
| `demand` | 需求 | 需求量 | 指整条需求曲线（不同价格下对应的购买意愿与能力） |
| `quantity demanded` | 需求量 | 需求 | 指在**某一特定价格**下消费者愿意且能够购买的数量（曲线上的一点） |
| `supply` | 供给 | 供给量 | 指整条供给曲线 |
| `quantity supplied` | 供给量 | 供给 | 指在**某一特定价格**下生产者愿意且能够出售的数量 |
| `change in demand` / `change in quantity demanded` | 需求变动 / 需求量变动 | 互换混用 | 前者表现为曲线整体移动，后者表现为沿同一条曲线移动（供给同理） |
| `real`（real GDP, real wage, real interest rate） | 实际（实际 GDP、实际工资、实际利率） | 真实 | 指剔除价格水平变动（通胀）后的真实购买力/产出度量 |
| `nominal`（nominal GDP, nominal wage） | 名义（名义 GDP、名义工资） | 表面、账面 | 指按当期市场价格计算的货币价值 |
| `sticky wages` / `sticky prices` | 黏性工资 / 黏性价格 | 粘性工资、粘性价格、僵硬工资 | 统一使用规范字“黏”（nián），与全国科技名词委一致 |
| `crowding out` / `crowding in` | 挤出效应 / 挤入效应 | 排挤效应、拥挤效应 | 政府借贷推高利率从而减少私人投资（挤出） |
| `deadweight loss` | 无谓损失 | 死重损失、净重损失 | 市场偏离有效均衡时损失的总剩余 |
| `ceteris paribus` | 其他条件不变 | 其余相等 | 拉丁语经济学假设前提；行文首次出现可写作“其他条件不变（ceteris paribus）” |
| `scarcity` vs `shortage` | 稀缺性 vs 短缺 | 互换混用 | `scarcity` 是资源有限而欲望无限的永恒状态；`shortage` 是价格低于均衡价导致的超额需求 |
| `surplus` | 过剩 / 剩余 / 盈余 / 顺差 | 一律译作“剩余” | 按语境严格区分：市场供过于求=`过剩`；消费者/生产者=`剩余`；预算=`盈余`；贸易=`顺差` |
| `elastic` / `inelastic` / `unitary elastic` | 富有弹性 / 缺乏弹性 / 单位弹性 | 有弹性的、无弹性的 | 注意 `inelastic` 并非“完全无弹性”（`perfectly inelastic` 才是“完全无弹性”） |
| `normal good` / `inferior good` | 正常品 / 劣等品 | 常规商品、次品、劣质品 | `inferior good` 并非质量差，而是指收入上升时需求减少的商品 |
| `complements` / `substitutes` | 互补品 / 替代品 | 补充品、代替品 | 交叉价格弹性分别小于 0 和大于 0 |
| `opportunity cost` / `sunk cost` | 机会成本 / 沉没成本 | 机遇成本、下沉成本 | 沉没成本已发生且无法收回，不应影响边际决策 |
| `accounting profit` / `economic profit` | 会计利润 / 经济利润 | 账面盈利、纯利润 | 经济利润 = 总收益 − 显性成本 − 隐性成本 |
| `absolute advantage` / `comparative advantage` | 绝对优势 / 比较优势 | 相对优势 | 李嘉图贸易理论基石，统一用“比较优势” |
| `price ceiling` / `price floor` | 价格上限 / 价格下限 | 价格天花板、价格地板 | 必要时首次可附注“（最高限价）”/“（最低限价）” |
| `economies of scale` / `diseconomies of scale` | 规模经济 / 规模不经济 | 规模效益、规模失调 | 长期平均成本随产量增加而下降/上升 |
| `deficit` vs `debt` | 赤字 vs 债务 | 互换混用 | 财政赤字是**流量**（年度收支差额），政府债务是**存量**（历年赤字累积） |
| `inflation` / `deflation` / `disinflation` | 通货膨胀 / 通货紧缩 / 反通货膨胀（通胀回落） | 将 disinflation 误译为通缩 | `disinflation` 指通胀率下降但仍大于 0；`deflation` 指总体物价水平持续下降（通胀率 < 0） |
| `recession` / `depression` | 衰退 / 萧条 | 互换混用 | 萧条指尤为严重且持久的经济衰退（如“大萧条” Great Depression） |
| `depreciation` / `appreciation` | 贬值（汇率）或折旧（资本） / 升值 | 混淆资本折旧与货币贬值 | 结合语境区分外汇市场汇率变动与国民账户固定资本折旧 |
| `public good` / `common resource` | 公共物品 / 公共资源 | 公益品、大众商品 | 公共物品具非排他性与非竞争性；公共资源具非排他性与竞争性 |
| `adverse selection` / `moral hazard` | 逆向选择 / 道德风险 | 反向选择、伦理危机 | 信息不对称的事前问题（逆向选择）与事后问题（道德风险） |
| `money` / `income` / `wealth` | 货币 / 收入 / 财富 | 一概译作“钱” | 经济学中三者含义截然不同（货币为交易媒介，收入为流量，财富为存量） |
| `investment`（宏观经济学） | 投资 | 金融投资 | 国民收入核算中的 $I$ 指新建资本品、住宅和存货支出，区别于购买股票债券的“金融投资” |

> **术语锁定原则**：所有出现在 `glossary/canonical_glossary.json` 中的词条，必须以该文件中的 `zh` 字段为准。如发现特殊语境需使用 `aliases_zh`，须确认无歧义且不触碰 `forbidden_zh`。

---

## 四、数字、货币、数量级与美国制度背景译注规范

### 4.1 数量级换算铁律（严防 10 倍数量级错误！）

英文采用“三位分节制”（thousand / million / billion / trillion），中文采用“四位分节制”（万 / 亿 / 万亿）。这是经济学翻译中**最高频且最致命的错漏来源**，译者务必逐字核对，自动化脚本亦会执行数量级审计。

| 英文量级 | 科学计数 | 标准中文换算 | 典型正误对照 |
| :--- | :---: | :--- | :--- |
| `1 thousand` | $10^3$ | 1,000（1 千） | `$5 thousand` → `5,000 美元` |
| `1 million` | $10^6$ | **100 万** | `$4.7 million` → `470 万美元`（✘ 错：47 万） |
| `10 million` | $10^7$ | **1,000 万** | `$35 million` → `3,500 万美元` |
| `100 million` | $10^8$ | **1 亿** | `$350 million` → `3.5 亿美元`（✘ 错：35 亿 / 3,500 万） |
| `1 billion` | $10^9$ | **10 亿** | `$1 billion` → **`10 亿美元`**（✘ 错：1 亿 / 100 亿） |
| `2.5 billion` | $2.5 \times 10^9$ | **25 亿** | `$2.5 billion` → `25 亿美元`（✘ 错：2.5 亿） |
| `10 billion` | $10^{10}$ | **100 亿** | `$18.6 billion` → `186 亿美元` |
| `100 billion` | $10^{11}$ | **1,000 亿** | `$450 billion` → `4,500 亿美元`（✘ 错：450 亿） |
| `1 trillion` | $10^{12}$ | **1 万亿** | `$1 trillion` → **`1 万亿美元`**（✘ 错：1 亿 / 10 万亿） |
| `21.4 trillion` | $2.14 \times 10^{13}$ | **21.4 万亿** | `$21.4 trillion` → `21.4 万亿美元` |

> **小技巧**：见到 `billion` 把小数点**向右移一位**改称“亿”（如 `0.8 billion` = `8 亿`，`12.5 billion` = `125 亿`）；见到 `trillion` 小数点**不变**直接改称“万亿”；见到 `million` 把小数点**向右移两位**改称“万”（或大于等于 100 million 时左移两位改称“亿”）。表格中若表头统一标注“（单位：十亿美元）”以保持表格数字与原书单元格 100% 一致，则单元格内数字保持原值不变。

### 4.2 货币、百分比、小数与年代格式

- **货币**：正文中美元写作 `10 美元`、`50 美分`；表格、图表和公式中可使用 `$10`、`¢` 或在表头注明单位`（美元）`。其他货币同理（欧元 `€`、英镑 `£`、日元 `¥`、墨西哥比索等）。
- **百分比与百分点**：
  - 百分比统一用阿拉伯数字加 `%`（如 `3.5%`、`120%`），不写“百分之三点五”。
  - **严格区分 `percent (%)` 与 `percentage points`（个百分点）**：利率从 `4%` 升至 `6%`，是上升了 `2 个百分点`（涨幅为 `50%`），严禁将 `2 percentage points` 误译为 `2%`。
- **小数与千分位**：保留原文有效数字精度，不擅自四舍五入；四位以上整数在表格和正式统计数字中建议保留千分位逗号（如 `12,500`）以利阅读。
- **年份与年代**：
  - 年份范围用一字线连接：`2008—2009 年`、`1929—1933 年`。
  - 年代表述：`the 1970s` → `20 世纪 70 年代`（也可在紧凑表格中作 `1970 年代`）；`the 2000s` → `21 世纪初` 或 `2000 年代`。

### 4.3 美国制度、机构与政策常用译法及译注指引

全书以美国经济为主要案例背景。常见机构与制度首次出现时应给清标准中文名（必要时括注英文缩写或附简短 `[译注：...]`）：

| 英文 | 标准中文译名 | 译注建议 |
| :--- | :--- | :--- |
| Federal Reserve (the Fed) | 美联储（美国联邦储备系统） | 首次全称，后续简称“美联储” |
| FOMC (Federal Open Market Committee) | 联邦公开市场委员会（FOMC） | 美联储制定货币政策的核心机构 |
| BLS (Bureau of Labor Statistics) | 美国劳工统计局（BLS） | 负责发布 CPI、失业率等数据 |
| BEA (Bureau of Economic Analysis) | 美国经济分析局（BEA） | 负责发布 GDP 等国民经济核算数据 |
| CBO (Congressional Budget Office) | 美国国会预算办公室（CBO） | 跨党派联邦财政预测与评估机构 |
| FDIC (Federal Deposit Insurance Corporation) | 联邦存款保险公司（FDIC） | 负责美国银行存款保险 |
| FTC (Federal Trade Commission) | 联邦贸易委员会（FTC） | 负责反垄断与消费者保护 |
| DOJ (Department of Justice) | 美国司法部 | 含反垄断局 |
| EPA (Environmental Protection Agency) | 美国环境保护署（EPA） | 联邦环保监管机构 |
| SEC (Securities and Exchange Commission) | 美国证券交易委员会（SEC） | 联邦证券市场监管机构 |
| 401(k) | 401(k) 退休储蓄计划 | 首次可加简短译注：美国雇主发起的税收优惠个人退休账户 |
| IRA (Individual Retirement Account) | 个人退休账户（IRA） | 同上，简注即可 |
| Social Security | 社会保障计划（美国社保） | 联邦养老金体系 |
| Medicare / Medicaid | 联邦医疗保险（Medicare）/ 医疗补助计划（Medicaid） | 前者主要面向 65 岁以上老年人，后者面向低收入群体 |
| SNAP (food stamps) | 补充营养援助计划（SNAP，俗称食品券） | 联邦低收入食品补助项目 |
| EITC (Earned Income Tax Credit) | 劳动所得税抵免（EITC） | 面向中低收入工薪家庭的税收抵免 |
| TANF | 贫困家庭临时援助计划（TANF） | 联邦福利援助项目 |
| Treasury bills / notes / bonds | 美国短期国库券 / 中期国债 / 长期国债 | 统称“美国国债（U.S. Treasuries）” |

---

## 五、数学公式、变量符号与 LaTeX 规范

1. **经济学变量符号 100% 保持原样**：为了保证中文正文、数学公式、数据表格与图形坐标轴之间的符号完全统一，**严禁将英文经济学变量缩写汉化为中文单字或拼音**：
   - 微观变量：$P, Q, Q_d, Q_s, E, E_d, E_s, U, TU, MU, MRS, L, K, TP, MP, AP, TC, FC, VC, MC, ATC, AVC, AFC, TR, MR, AR, \pi, CS, PS, DWL$
   - 宏观变量：$GDP, GNP, CPI, PPI, AD, AS, SRAS, LRAS, C, I, G, X, M, NX, Y, Y_p, AE, MPC, MPS, T, S, M1, M2, R, r, i, u, \pi$
   - 坐标点与曲线标识：$A, B, C, E_0, E_1, D_0, D_1, S_0, S_1, PPF$
2. **LaTeX 翻译边界**：
   - **仅翻译 `\text{...}` 内部的自然语言文字**。示例：
     - 原文：`$$\text{Price Elasticity of Demand} = \frac{\text{\% change in quantity demanded}}{\text{\% change in price}}$$`
     - 译文：`$$\text{需求价格弹性} = \frac{\text{需求量变动百分比}}{\text{价格变动百分比}}$$`
   - 保持 `$ ... $`（行内公式）与 `$$ ... $$`（独立块公式）的定界符数量与配对 100% 不变。
   - **公式内部严禁混入全角符号**（如全角逗号 `，`、全角括号 `（）`、全角等号 `＝`、全角空格），所有数学运算符（`=`, `+`, `-`, `\times`, `\div`, `\%`, `\Delta`, `\frac{...}{...}`）保持标准 LaTeX 写法。
   - 保留公式上的 `{#id}` 锚点，切勿泄露任何原始 `<m:...>` MathML 标签。

---

## 六、行内术语标注与术语表规范

### 6.1 行内 `<span class="term">` 规范

OpenStax 源文件中的行内关键术语已统一抽取为 `<span class="term" data-en="...">...</span>`。翻译时必须遵循以下规则：

1. **绝不修改 `data-en` 属性**：`data-en="..."` 必须与英文源文件逐字符一致（保持原小写形式），它直接驱动自动化术语合规校验以及网页版悬停释义弹窗。
2. **模块内首次出现（带英文原词括注）**：
   - 格式：`<span class="term" data-en="opportunity cost">机会成本（opportunity cost）</span>`
   - 英文括注使用**中文全角括号** `（...）`；除非原文为专有名词或大写缩写（如 `GDP`、`Keynesian`、`Phillips curve`），括号内英文使用常规小写。
3. **同一模块内再次出现（仅用中文译名）**：
   - 格式：`<span class="term" data-en="opportunity cost">机会成本</span>`
   - 避免反复括注导致行文冗赘。
4. **译名唯一性**：中文译名必须严格使用 `glossary/canonical_glossary.json` 对应词条的 `zh` 字段。

### 6.2 模块/章末 `<dl>` 术语表规范

- 标题统一为：`## 核心术语表 {#glossary}`
- 条目严格保持 HTML `<dl>` 结构与 `data-en` 属性：
  ```html
  <dl>
  <dt data-en="price elasticity of demand">需求价格弹性（price elasticity of demand）</dt>
  <dd>衡量某一商品或服务的需求量变动百分比对其价格变动百分比的敏感程度。</dd>
  </dl>
  ```
- `<dd>` 中的释义须与 `glossary/canonical_glossary.json` 中的 `definition_zh` 保持高度一致（兼顾原书各章微调表述的忠实度）。

---

## 七、图表题注、图例与 L1 / L2 本地化规范

本译本对全书插图采用分级本地化策略（照片保留原图；L1 复杂实证数据图保留原图并配中文图例对照；L2 核心理论模型图由插图工程师重绘为中文矢量 SVG）。

1. **绝对禁止修改图片路径与 ID**：
   - 必须完整保留 `<figure id="...">` 的 `id` 属性和 `<img src="../../media/<filename>" ... />` 的相对路径（即使该图已有 L2 中文 SVG，构建引擎也会在打包阶段自动将 `media/<stem>.jpg|.png` 映射至 `media_zh/<stem>.svg`）。
2. **翻译 `alt` 与 `<figcaption>`**：
   - 将 `alt="..."` 译为简洁准确的中文图像描述（便于无障碍阅读与图裂兜底）。
   - `<figcaption>` 编号统一格式：`<strong>图 X.Y</strong> 中文图题与完整图注。`（如 `<strong>图 5.2</strong> 计算需求价格弹性。`），图号与英文原书完全一致。
   - 摄影/数据来源署名统一译为：`（图片来源：...）`、`（数据来源：...）`、`（资料来源：...，经修改）`。
3. **L1 图表（保留原英文图片的数据图、柱状图、折线图、地图）**：
   - 必须在 `<figcaption>` 之后、`</figure>` 之前添加 `<div class="figure-legend">` 中文标注对照块，逐项翻译图中横纵坐标轴、图例与关键注释，确保中文读者零障碍读图：
     ```html
     <figure id="CNX_Econ_C19_002">
       <img src="../../media/CNX_Econ_C19_002.jpg" alt="1929年至2020年美国实际GDP走势图" />
       <figcaption><strong>图 19.2</strong> 美国国内生产总值（1929—2020 年）。（数据来源：美国经济分析局）</figcaption>
       <div class="figure-legend">
         <strong>图内标注对照：</strong>横轴 Year（年份）；纵轴 Real GDP (billions of 2012 dollars)（实际 GDP，单位：十亿美元，按 2012 年不变价计算）；曲线 Real GDP（实际 GDP）。
       </div>
     </figure>
     ```
4. **L2 图表（已重绘为中文/双语矢量 SVG 的核心理论模型图）**：
   - 保持完整、准确的中文 `<figcaption>`，确保图注中的经济学符号（如 $P_0, Q_0, D_0, S_0, E_0$）与 SVG 图面标签及正文描述 100% 对应。
   - 如模型包含多条曲线或关键区域阴影，可附一行精炼的 `<div class="figure-legend">` 符号速查（例如：`<strong>图中符号说明：</strong>$P$：价格；$Q$：数量；$D$：需求曲线；$S$：供给曲线；$E_0$：初始均衡点。`）。
5. **纯实景照片（Photo）**：仅翻译 `alt` 与 `<figcaption>`，不添加 `<div class="figure-legend">`。

---

## 八、表格、结构守恒与链接规范

1. **HTML 表格结构守恒**：完整保留 `<table id="...">`、`<thead>`、`<tbody>`、`<tr>`、`<th>`、`<td>` 以及所有 `colspan`/`rowspan` 属性，行列总数与英文源文件 100% 相等。
2. **表题格式**：`<caption><strong>表 X.Y</strong> 中文表题</caption>`。
3. **交叉引用与锚点**：
   - 保留所有标题、段落、公式、图表上的 `{#id}` 与 `id="..."`。
   - 内部链接仅翻译显示文字，不改链接目标：
     - `[Figure 3.4](#CNX_Econ_C03_004)` → `[图 3.4](#CNX_Econ_C03_004)`
     - `[Table 5.1](#Table_05_01)` → `[表 5.1](#Table_05_01)`
     - `[Demand and Supply](doc:m63906#fs-id116503)` → `[需求与供给](doc:m63906#fs-id116503)`
   - 外部 URL 保持原样不改。
4. **YAML Frontmatter**：
   - 保留所有原始键名与 `module_id`、`part`、`chapter_num`、`chapter_slug`、`section_num`、`title_en`、`uuid`、`source_sha256` 值。
   - 填写准确中文标题到 `title_zh`，并将 `lang` 更新为 `"zh-CN"`。

---

## 九、中文标点、混排排版与专有名词规范

### 9.1 标点与中西文混排

- **中文标点**：中文行文中一律使用全角中文标点：`，` `。` `、` `；` `：` `？` `！` `（` `）` `《` `》` `“` `”` `‘` `’` `——` `……`。
- **范围连接号**：年份与数值区间统一使用中文一字线 `—`（如 `2008—2009 年`、`10%—15%`、`第 1—18 章`）；模型复合名称使用一字线 `—`（如 `总需求—总供给模型`、`支出—产出模型`）。
- **中西文混排空格（盘古之白）**：
  - 汉字与半角英文单词、阿拉伯数字、行内 LaTeX 公式 `$...$` 之间**加一个半角空格**（例：`2020 年美国实际 GDP 下降了 3.4%，需求曲线 $D_0$ 向左移动。`）。
  - 汉字全角标点与英文/数字/公式之间**不加空格**（例：`所谓弹性（elasticity），是指……`）。
  - 数字与 `%` 之间**不加空格**（`5.2%`），数字与中文单位之间**加一个半角空格**（`10 美元`、`3.5 亿美元`、`2 个百分点`）。

### 9.2 书名、报刊、法案与专名

- **书名号 `《》`**：用于书籍、学术期刊、报纸、官方报告、法律法案与国际条约。
  - 例：《国富论》（*The Wealth of Nations*）、《就业、利息和货币通论》（*The General Theory of Employment, Interest, and Money*）、《谢尔曼反托拉斯法》（Sherman Antitrust Act）、《克莱顿法》（Clayton Act）、《平价医疗法案》（Affordable Care Act）、《多德-弗兰克法案》（Dodd-Frank Act）、《清洁空气法》（Clean Air Act）、《北美自由贸易协定》（NAFTA）、《美墨加协定》（USMCA）。
- **著名经济学家标准译名**（外文人名中圆点统一使用 `·` U+00B7）：
  - Adam Smith → 亚当·斯密
  - David Ricardo → 大卫·李嘉图
  - Thomas Malthus → 托马斯·马尔萨斯
  - Karl Marx → 卡尔·马克思
  - Alfred Marshall → 阿尔弗雷德·马歇尔
  - Vilfredo Pareto → 维尔弗雷多·帕累托
  - Irving Fisher → 欧文·费雪
  - Arthur Pigou → 阿瑟·庇古
  - John Maynard Keynes → 约翰·梅纳德·凯恩斯
  - Friedrich Hayek → 弗里德里希·哈耶克
  - Joseph Schumpeter → 约瑟夫·熊彼特
  - Milton Friedman → 米尔顿·弗里德曼
  - Paul Samuelson → 保罗·萨缪尔森
  - Ronald Coase → 罗纳德·科斯
  - Kenneth Arrow → 肯尼斯·阿罗
  - Robert Solow → 罗伯特·索洛
  - John Nash → 约翰·纳什
  - Gary Becker → 加里·贝克尔
  - A. W. Phillips → A. W. 菲利普斯
  - Arthur Okun → 阿瑟·奥肯
  - Arthur Laffer → 阿瑟·拉弗
  - Amartya Sen → 阿马蒂亚·森
  - George Akerlof → 乔治·阿克洛夫
  - Michael Spence → 迈克尔·斯宾塞
  - Joseph Stiglitz → 约瑟夫·斯蒂格利茨
  - Daniel Kahneman → 丹尼尔·卡尼曼
  - Richard Thaler → 理查德·塞勒
  - Elinor Ostrom → 埃莉诺·奥斯特罗姆
  - Paul Krugman → 保罗·克鲁格曼
  - Gregory Mankiw → 格里高利·曼昆
  - Thomas Piketty → 托马斯·皮凯蒂
  - Ben Bernanke → 本·伯南克
  - Janet Yellen → 珍妮特·耶伦
  - Alan Greenspan → 艾伦·格林斯潘
  - Paul Volcker → 保罗·沃尔克
  - Jerome Powell → 杰罗姆·鲍威尔
- **国际组织与协定**：
  - World Trade Organization (WTO) → 世界贸易组织（WTO）
  - International Monetary Fund (IMF) → 国际货币基金组织（IMF）
  - World Bank → 世界银行
  - Organisation for Economic Co-operation and Development (OECD) → 经济合作与发展组织（OECD）
  - European Union (EU) → 欧盟（EU）
  - European Central Bank (ECB) → 欧洲中央银行（欧洲央行，ECB）
  - OPEC → 石油输出国组织（欧佩克，OPEC）
  - GATT → 关税与贸易总协定（关贸总协定，GATT）

---

## 十、译后自检清单（交付前必检）

在提交任意模块至 `translated_zh/` 前，译者与校对员须逐项核查，并运行 `scripts/validate_translation.py --module <module_id>` 实现零报错通过：

1. **结构零丢失**：YAML Frontmatter 字段完整（`lang: "zh-CN"`、`title_zh` 已填），标题层级、教学栏目块数、图表数量与 ID、表格行列结构、公式块数量、习题与参考答案数量与英文源完全一致。
2. **术语 100% 合规**：所有 `<span class="term" data-en="...">` 和 `<dt data-en="...">` 保留原始 `data-en`，译名严格匹配 `canonical_glossary.json`，无任何 `forbidden_zh` 禁译词；首次出现括注英文，后续不再重复。
3. **红线概念零混淆**：逐项复核需求/需求量、供给/供给量、实际/名义、黏性、无谓损失、短缺/稀缺性、赤字/债务、百分点/百分比。
4. **数字与数量级零误差**：复核全模块每一个数字、年份、百分比，重点核查所有 `million`（百万）、`billion`（十亿）、`trillion`（万亿）换算。
5. **公式与符号零损坏**：`$ ... $` 和 `$$ ... $$` 配对正确，无全角标点侵入公式，经济学变量符号原样保留，无残留 `<m:...>` 标签。
6. **图表与图例完整**：图片 `src` 未被修改，`alt` 与 `<figcaption>` 已完整翻译；L1 图表均已附 `<div class="figure-legend">` 中文对照。
7. **锚点与链接完好**：所有 `{#id}`、`id="..."` 及内部/外部链接目标完好无损。
8. **中文自然地道**：通读全文，消除残余英文句子与僵硬翻译腔，确保符合中文本科经济学教材出版水准。
