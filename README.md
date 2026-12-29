# OpenStax *Principles of Economics 3e* — Simplified Chinese Edition
# OpenStax《经济学原理（第三版）》简体中文开源译本

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-blue.svg)](./LICENSE)
[![Online Reader](https://img.shields.io/badge/Web%20Ebook-%E5%9C%A8%E7%BA%BF%E9%98%85%E8%AF%BB-2ea44f)](https://chinatsu-yan.github.io/openstax-economics-3e-zh/)
[![Release v1.0.0](https://img.shields.io/badge/Release-v1.0.0-orange.svg)](https://github.com/chinatsu-yan/openstax-economics-3e-zh/releases/tag/v1.0.0)
[![QA Status](https://img.shields.io/badge/Round%202%20QA-182%2F182%20PASS%20(0E%2F0W)-brightgreen.svg)](./progress/qa_reports/round2_full_proofread_report.md)

> **免责与版权声明 / Disclaimer & License Notice**
>
> 本项目为社区独立发起的简体中文翻译与数字出版改编版本，**非 OpenStax 或莱斯大学（Rice University）官方中文版**，亦未获 OpenStax 或莱斯大学官方背书。
> 原版英文教材 ***Principles of Economics 3e*** 由 David Shapiro、Daniel MacDonald 与 Steven A. Greenlaw 编著，由 [OpenStax](https://openstax.org/)（[Rice University](https://www.rice.edu/)）在 **[CC BY-NC-SA 4.0](./LICENSE)** 许可协议下免费公开发行（原版免费获取：<https://openstax.org/details/books/principles-economics-3e>）。
> 依照原版相同方式共享（ShareAlike）条款，本项目全部译文、术语表、重绘矢量图及出版产出物均遵循 **[知识共享 署名-非商业性使用-相同方式共享 4.0 国际许可协议（CC BY-NC-SA 4.0）](./LICENSE)** 发布——欢迎免费学习、教学分享与二次改编，但**禁止用于商业用途**，且须保留原著与本项目署名并以相同许可协议发布衍生作品。
>
> *This repository is an independent Simplified Chinese translation and digital publishing adaptation of OpenStax's **Principles of Economics 3e** (not an official OpenStax/Rice University edition), distributed under the same **CC BY-NC-SA 4.0** license as the original work.*

---

## 在线阅读与成品下载 / Online Reading & Downloads

- **📖 交互式 Web 在线电子书（GitHub Pages）**：<https://chinatsu-yan.github.io/openstax-economics-3e-zh/>
  - 支持全书目录检索、中文单语 / 中英双语对照阅读切换、KaTeX 高清数学公式与 159 张中文矢量模型图。
- **📦 完整出版物一键下载（Release `v1.0.0`）**：<https://github.com/chinatsu-yan/openstax-economics-3e-zh/releases/tag/v1.0.0>
  - 全卷印刷级 PDF（`principles-of-economics-3e-zh.pdf`）、标准 EPUB 3（`principles-of-economics-3e-zh.epub`）、离线 Web 电子书包（`web_ebook.zip`）、全书合并 Markdown 及中英术语总表
  - 独立微观经济学分册套件（导言 + 第 1–18 章 + 附录，含 PDF / EPUB 3 / Web 离线包 / Markdown）
  - 全书 36 个独立出版单元单章 PDF 分卷合集（`chapters_pdf_part1_ch00-12.zip`、`chapters_pdf_part2_ch13-24.zip`、`chapters_pdf_part3_ch25-34_appendices.zip`）
- **✅ 第二轮全书深度精校终审报告**：[`progress/qa_reports/round2_full_proofread_report.md`](./progress/qa_reports/round2_full_proofread_report.md)
- **📚 经济学翻译规范与权威术语库**：[`glossary/STYLE_GUIDE.md`](./glossary/STYLE_GUIDE.md) · [`glossary/canonical_glossary.json`](./glossary/canonical_glossary.json)

---

## 项目亮点 / Highlights

| 指标 / Metric | 详情 / Details |
| :--- | :--- |
| **全卷覆盖** | 导言（Preface）+ 微观与宏观经济学第 1–34 章 + 附录 A–E，完整覆盖 **182 / 182** 个 CNXML 教学模块 |
| **L2 中文矢量重绘图** | 全部 **159** 张核心经济学理论模型图（供求曲线、弹性、成本收益、博弈矩阵、AD/AS、IS/LM、外汇市场、无差异曲线等）均以 Python 脚本重绘为高清中文矢量 SVG（[`media_zh/`](./media_zh/)） |
| **术语与风格一致性** | 冻结 **855** 条中英经济学核心术语（[`glossary/canonical_glossary.json`](./glossary/canonical_glossary.json)）与红线风格指南（[`glossary/STYLE_GUIDE.md`](./glossary/STYLE_GUIDE.md)），跨章 100% 统一 |
| **二轮深度精校双门禁** | 全书 182 模块 100% 逐行中英双语精校 + 588 组 KaTeX 公式严格编译 + 6,584 表格单元格数值对账；`validate_translation.py --all --strict` **182/182 PASS（0E / 0W）**，`deep_proofread_audit.py --all --svgs` **0E / 0W / 6I**（6 项 Info 均为经核实留档的 OpenStax 上游原书例外与勘误） |
| **多形态开源出版** | 零重型 LaTeX 依赖，纯 Python + Node/KaTeX + Headless Chrome/Edge 流水线一键生成交互式 Web 电子书、EPUB 3、印刷级 PDF、单章 PDF 与微观经济学独立合集 |

---

## 仓库目录结构 / Repository Structure

```text
openstax-economics-3e-zh/
├── source_en/                # 从 OpenStax 上游 CNXML 抽取的英文源 Markdown + KaTeX + HTML 表格（182 模块）
│   ├── 00_preface/           # 00_m64268.md
│   ├── ch01/ .. ch34/        # {MM}_{module_id}.md（按教材章节顺序）
│   └── appendices/           # appA_m63990.md .. appE_m00001.md
├── translated_zh/            # 简体中文定稿译文（与 source_en/ 1:1 镜像，经二轮精校终审）
├── media/                    # 经筛选保留的 342 个原版教材引用图片资源（照片与 L1 实证数据图）
├── media_zh/                 # 159 张重绘中文/双语矢量经济学模型 SVG 插图（L2 覆盖层）
├── glossary/
│   ├── STYLE_GUIDE.md        # 经济学翻译风格指南与术语红线规范
│   ├── canonical_glossary.json # 冻结版中英经济学标准术语库（855 词条）
│   ├── chapter_titles.json   # 全书 36 单元权威中文章节与附录标题表
│   └── raw_terms.json        # 全书原始 <glossary> 与正文 <term> 抽取数据
├── scripts/
│   ├── extract_book.py       # OpenStax CNXML -> Markdown/KaTeX/HTML 抽取器
│   ├── extract_glossary.py   # 术语表抽取器
│   ├── validate_translation.py # 6 项确定性翻译质量校验器（--all --strict）
│   ├── deep_proofread_audit.py # 7 维度深度法医级精校与 SVG 审计器
│   ├── build_book.py         # 全套数字出版物构建管线（Web / EPUB 3 / PDF / 单章 / 微观分册）
│   └── diagrams/             # 159 张 L2 中文矢量 SVG 图形生成器源码
├── publish/                  # Web / EPUB 3 / Print PDF 渲染引擎、样式表与 KaTeX 批处理脚本
├── progress/
│   ├── manifest.json         # 全书 182 模块索引与章节元数据
│   ├── media_catalog.json    # 全书 342 个引用插图分级清册（photo / L1 / L2 SVG）
│   ├── qa_reports/           # 各波次审校报告与第二轮全书终审质量报告
│   └── proofread_r2/         # 第二轮精校分片日志与 SVG 审计汇总
├── LICENSE                   # CC BY-NC-SA 4.0 完整许可正文与 OpenStax 署名声明
└── README.md
```

> 注：本仓库 `main` 分支仅保留轻量可复现源码与被全书实际引用的 342 个原版插图及 159 张重绘矢量图；体积较大的上游 CNXML 原始包（`upstream/`）及编译产物（`dist/`）不纳入源码仓库，成品二进制包请直接从 [Releases `v1.0.0`](https://github.com/chinatsu-yan/openstax-economics-3e-zh/releases/tag/v1.0.0) 获取。

---

## 本地校验与可复现构建 / Verification & Reproducible Build

### 环境要求 / Prerequisites

- **Python 3.9+**，安装依赖：
  ```bash
  pip install pyyaml lxml markdown-it-py pillow numpy
  ```
- **Node.js 18+**（用于批量预渲染 KaTeX 公式）：
  ```bash
  cd publish && npm ci
  ```
- **Google Chrome 或 Microsoft Edge**（仅生成印刷级 PDF 时需要，通过 Headless 浏览器分页打印）

### 常用命令 / Pipeline Commands

```bash
# 1. 运行确定性翻译质检门禁（182/182 模块，严格模式）
python scripts/validate_translation.py --all --strict

# 2. 运行全书 7 维度深度审计（含 588 组 KaTeX 公式严格编译、EPUB XHTML5 校验与 159 张 L2 SVG 几何审计）
python scripts/deep_proofread_audit.py --all --svgs

# 3. 构建全书 4 格式数字出版物（dist/web、dist/epub、dist/pdf、dist/principles-of-economics-3e-zh.md、dist/glossary_zh_en.md）
python scripts/build_book.py --scope full

# 4. 构建独立微观经济学分册（导言 + 第 1–18 章 + 附录）
python scripts/build_book.py --scope micro

# 5. 构建全书 36 个独立出版单元单章 PDF（输出至 dist/chapters/）
python scripts/build_book.py --chapter all
```

*(如需从 OpenStax 上游原始 CNXML 重新抽取英文源文，请先浅克隆 `https://github.com/openstax/osbooks-principles-economics-bundle` 至本地 `upstream/` 目录，再运行 `python scripts/extract_book.py`。)*

---

## 版权与署名 / License & Attribution

- **Original Work**: *Principles of Economics 3e*, by David Shapiro, Daniel MacDonald, and Steven A. Greenlaw, published by [OpenStax](https://openstax.org/) ([Rice University](https://www.rice.edu/)). Access for free at <https://openstax.org/details/books/principles-economics-3e>. Upstream CNXML source: <https://github.com/openstax/osbooks-principles-economics-bundle>.
- **License**: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](./LICENSE).
- **Non-Endorsement**: This Simplified Chinese edition is an independent open-source adaptation and is **not** endorsed, sponsored, or granted official status by OpenStax or Rice University.
