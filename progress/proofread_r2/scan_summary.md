# Round 2 Full-Book Deep Forensic Proofreading Scan Summary

- **Generated (UTC)**: `2026-12-29T11:53:48Z`
- **Scope**: 182 / 182 translated modules, 159 / 159 L2 SVGs, 588 unique KaTeX expressions, 6584 HTML table cells
- **Total Findings**: **6** (`ERROR`: **0**, `WARN`: **0**, `INFO`: **6**)
- **Baseline `validate_translation.py --all --strict`**: `passed=182/182`, `errors=0`, `warnings=0`

## 1. Findings by Category & Severity

| Category | ERROR | WARN | INFO | Total |
| :--- | ---: | ---: | ---: | ---: |
| `math_katex` | 0 | 0 | 0 | 0 |
| `md_html` | 0 | 0 | 0 | 0 |
| `typography` | 0 | 0 | 0 | 0 |
| `consistency` | 0 | 0 | 0 | 0 |
| `table_numeric` | 0 | 0 | 2 | 2 |
| `links_anchors` | 0 | 0 | 4 | 4 |
| `svg` | 0 | 0 | 0 | 0 |
| **TOTAL** | **0** | **0** | **6** | **6** |

## 2. Findings by Rule

| Category | Rule | ERROR | WARN | INFO | Total |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `links_anchors` | `upstream_empty_self_link` | 0 | 0 | 4 | 4 |
| `table_numeric` | `table_cell_numeric_errata` | 0 | 0 | 2 | 2 |

## 3. Breakdown by Proofreader Slice (`scan_slices/*.json`)

| Slice | Chapters | Modules | ERROR | WARN | INFO | SVG Issues | Report |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `m1` | `00_preface..ch04` | 20 | 0 | 0 | 0 | 0 | `scan_slices/micro_1.json` |
| `m2` | `ch05..ch08` | 20 | 0 | 0 | 1 | 0 | `scan_slices/micro_2.json` |
| `m3` | `ch09..ch13` | 22 | 0 | 0 | 1 | 0 | `scan_slices/micro_3.json` |
| `m4` | `ch14..ch18` | 24 | 0 | 0 | 0 | 0 | `scan_slices/micro_4.json` |
| `M1` | `ch19..ch22` | 22 | 0 | 0 | 2 | 0 | `scan_slices/macro_1.json` |
| `M2` | `ch23..ch26` | 23 | 0 | 0 | 0 | 0 | `scan_slices/macro_2.json` |
| `M3` | `ch27..ch30` | 24 | 0 | 0 | 0 | 0 | `scan_slices/macro_3.json` |
| `M4` | `ch31..ch34,appA..E` | 27 | 0 | 0 | 2 | 0 | `scan_slices/macro_4.json` |

## 4. All ERROR Findings (0)

_No ERROR-severity findings._

## 5. All WARN Findings by Rule (0)

## 6. Cross-Chapter Term & Unit Variant Matrix

| Term / Pattern | m1 | m2 | m3 | m4 | M1 | M2 | M3 | M4 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `企业` | 165 | 550 | 918 | 385 | 133 | 124 | 129 | 151 | **2555** |
| `厂商` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `黏性` | 0 | 0 | 0 | 0 | 25 | 40 | 0 | 0 | **65** |
| `粘性` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `无谓损失` | 12 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | **14** |
| `死重损失` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `需求价格弹性` | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | **30** |
| `价格需求弹性` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `凯恩斯主义视角` | 1 | 0 | 1 | 0 | 1 | 28 | 1 | 2 | **34** |
| `凯恩斯视角` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `新古典主义视角` | 1 | 0 | 0 | 0 | 1 | 24 | 1 | 0 | **27** |
| `新古典视角` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `实际 GDP` | 0 | 1 | 0 | 0 | 81 | 100 | 11 | 55 | **248** |
| `真实 GDP` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `消费者价格指数` | 1 | 0 | 0 | 0 | 28 | 6 | 0 | 0 | **35** |
| `消费者物价指数` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `边际收益` | 4 | 72 | 112 | 38 | 2 | 0 | 0 | 1 | **229** |
| `边际收入` | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 4 | **7** |
| `N 百万` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| `N 十亿` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |

## 7. L2 SVG Forensic Audit (`scan_svgs.json`)

- **Checked SVGs**: 159 / 159 expected `l2_core_model` figures (159 on disk)
- **Total Foreground `<text>` Boxes Analyzed**: 3683
- **SVG Findings**: `ERROR=0`, `WARN=0`, `INFO=0`

_All 159 L2 SVGs passed with zero findings._
