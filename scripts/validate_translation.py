#!/usr/bin/env python3
"""Deterministic 6-check QA validator comparing source_en/ vs translated_zh/.

Usage:
  python scripts/validate_translation.py --module m63580
  python scripts/validate_translation.py --module m63580,m63916
  python scripts/validate_translation.py --all
  python scripts/validate_translation.py --all --strict --json
  python scripts/validate_translation.py --source path/en.md --target path/zh.md

Six deterministic checks:
  1. Structural conservation (frontmatter, headings, figures & IDs, tables & cell structure,
     equations, callouts, exercises/solutions, glossary entries)
  2. Glossary term compliance against glossary/canonical_glossary.json
  3. Numeric & magnitude audit (numbers, years, percentages, million/billion/trillion 10x errors)
  4. LaTeX syntax check (balanced $/$$, braces, \\frac/\\text, no leaked <m: tags, no fullwidth ops)
  5. Anchor & link integrity (id="...", {#...}, internal #/doc: links, external URLs)
  6. Untranslated English residual scan & CNXML/MathML tag leakage
"""
from __future__ import annotations

import argparse
import html as html_lib
import json
import math
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple


# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

@dataclass
class Issue:
    check: str          # structure | glossary | numeric | latex | anchors | residual
    severity: str       # ERROR | WARN
    message: str
    detail: str = ""

    def to_dict(self) -> Dict[str, str]:
        d = {"check": self.check, "severity": self.severity, "message": self.message}
        if self.detail:
            d["detail"] = self.detail
        return d


@dataclass
class ModuleReport:
    module_id: str
    source_path: str
    target_path: str
    issues: List[Issue] = field(default_factory=list)

    @property
    def error_count(self) -> int:
        return sum(1 for i in self.issues if i.severity == "ERROR")

    @property
    def warn_count(self) -> int:
        return sum(1 for i in self.issues if i.severity == "WARN")

    @property
    def passed(self) -> bool:
        return self.error_count == 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "module_id": self.module_id,
            "source_path": self.source_path,
            "target_path": self.target_path,
            "passed": self.passed,
            "errors": self.error_count,
            "warnings": self.warn_count,
            "issues": [i.to_dict() for i in self.issues],
        }


# ---------------------------------------------------------------------------
# Regexes & Constants
# ---------------------------------------------------------------------------

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
TEXT_CMD_RE = re.compile(r"\\(?:text|mathrm|textbf|textit|operatorname|mbox)\s*\{[^{}]*\}")
FENCE_OPEN_RE = re.compile(r"^[ \t]*:::\s*([A-Za-z0-9_-]+)(?:\[(.*?)\])?\s*$")
FENCE_CLOSE_RE = re.compile(r"^[ \t]*:::\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
HEADING_ID_RE = re.compile(r"\{#([A-Za-z0-9_.:-]+)\}")
ATTR_ID_RE = re.compile(r'\bid="([^"]+)"')
SPAN_TERM_RE = re.compile(
    r'<span\b[^>]*class="[^"]*\bterm\b[^"]*"[^>]*\bdata-en="([^"]+)"[^>]*>(.*?)</span>',
    re.DOTALL | re.IGNORECASE,
)
SPAN_TERM_REV_RE = re.compile(
    r'<span\b[^>]*\bdata-en="([^"]+)"[^>]*class="[^"]*\bterm\b[^"]*"[^>]*>(.*?)</span>',
    re.DOTALL | re.IGNORECASE,
)
DT_TERM_RE = re.compile(
    r'<dt\b[^>]*\bdata-en="([^"]+)"[^>]*>(.*?)</dt>',
    re.DOTALL | re.IGNORECASE,
)
XML_LEAK_RE = re.compile(
    r"</?(?:m:[a-z]+|math|mrow|mfrac|mtable|mtr|mtd|mtext|mn|mo|mi|msub|msup|mfenced|mspace|munder|mover|"
    r"para|tgroup|colspec|entry|row|md:[a-z]+|cnx:[a-z]+|definition|meaning|equation|exercise|problem|note|term|document|metadata|content)\b",
    re.IGNORECASE,
)

# High-confidence economics red-line mistranslations from STYLE_GUIDE.md Section 3
GLOBAL_REDLINE_FORBIDDEN: Dict[str, str] = {
    "粘性工资": "黏性工资 (sticky wages)",
    "粘性价格": "黏性价格 (sticky prices)",
    "死重损失": "无谓损失 (deadweight loss)",
    "净重损失": "无谓损失 (deadweight loss)",
    "价格天花板": "价格上限 (price ceiling)",
    "价格地板": "价格下限 (price floor)",
    "机遇成本": "机会成本 (opportunity cost)",
    "下沉成本": "沉没成本 (sunk cost)",
    "规模失调": "规模不经济 (diseconomies of scale)",
    "排挤效应": "挤出效应 (crowding out)",
    "反向选择": "逆向选择 (adverse selection)",
    "伦理危机": "道德风险 (moral hazard)",
}


# ---------------------------------------------------------------------------
# Frontmatter & Math Parsers
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.DOTALL)
    if not m:
        return {}, text
    meta: Dict[str, str] = {}
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if len(v) >= 2 and ((v[0] == '"' and v[-1] == '"') or (v[0] == "'" and v[-1] == "'")):
            v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        meta[k] = v
    return meta, text[m.end():]


def _strip_text_cmds(tex: str) -> str:
    prev = tex
    for _ in range(4):
        curr = TEXT_CMD_RE.sub("", prev)
        if curr == prev:
            break
        prev = curr
    return prev


def _is_plausible_inline_math(inner: str, next_char: str) -> bool:
    if not inner or inner[0].isspace() or inner[-1].isspace():
        return False
    if next_char and next_char.isdigit():
        return False
    if re.search(r"</?(?:p|div|table|tr|td|th|figure|figcaption|details|summary|dl|dt|dd|ul|ol|li|h[1-6])\b", inner, re.I):
        return False
    stripped = _strip_text_cmds(inner)
    if CJK_RE.search(stripped):
        return False
    if inner[0].isdigit() and "\\" not in inner and not any(op in inner for op in "=^_<>"):
        if re.search(r"[A-Za-z]{2,}", stripped):
            return False
    if "\\" not in stripped and not any(op in stripped for op in "=^_<>±×÷"):
        words = re.findall(r"\b[A-Za-z]{3,}\b", stripped)
        if len(words) >= 3:
            return False
    if "\n" in inner and len(inner) > 120 and "\\" not in inner:
        return False
    return True


def extract_math_spans(body: str) -> Tuple[List[str], List[str], List[str], str]:
    """Return (display_blocks, inline_spans, delimiter_errors, body_with_math_stripped)."""
    display_blocks: List[str] = []
    inline_spans: List[str] = []
    delim_errors: List[str] = []
    stripped_out: List[str] = []

    n = len(body)
    i = 0
    while i < n:
        # Skip fenced code block
        if (i == 0 or body[i - 1] == "\n") and body.startswith("```", i):
            end_fence = body.find("\n```", i + 3)
            if end_fence != -1:
                close_end = body.find("\n", end_fence + 4)
                if close_end == -1:
                    close_end = n
                stripped_out.append(" ")
                i = close_end
                continue

        # Skip inline code
        if body[i] == "`":
            tick_end = i
            while tick_end < n and body[tick_end] == "`":
                tick_end += 1
            ticks = body[i:tick_end]
            close_pos = body.find(ticks, tick_end)
            if close_pos != -1 and "\n\n" not in body[tick_end:close_pos]:
                stripped_out.append(" ")
                i = close_pos + len(ticks)
                continue
            stripped_out.append(ticks)
            i = tick_end
            continue

        # Escaped \$
        if body[i] == "\\" and i + 1 < n and body[i + 1] == "$":
            stripped_out.append("$")
            i += 2
            continue

        # Display $$...$$
        if body[i] == "$" and i + 1 < n and body[i + 1] == "$":
            j = i + 2
            found = -1
            while j < n - 1:
                if body[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if body[j] == "$" and body[j + 1] == "$":
                    found = j
                    break
                j += 1
            if found == -1:
                delim_errors.append(f"Unclosed display math '$$' near offset {i}")
                stripped_out.append(" ")
                i += 2
                continue
            inner = body[i + 2 : found].strip()
            display_blocks.append(inner)
            stripped_out.append(" ")
            i = found + 2
            continue

        # Inline $...$
        if body[i] == "$":
            j = i + 1
            found = -1
            while j < n:
                if body[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if body[j] == "\n" and j + 1 < n and body[j + 1] == "\n":
                    break
                if body[j] == "$":
                    if j + 1 < n and body[j + 1] == "$":
                        break
                    found = j
                    break
                j += 1
            if found != -1:
                inner = body[i + 1 : found]
                next_ch = body[found + 1] if found + 1 < n else ""
                if _is_plausible_inline_math(inner, next_ch):
                    inline_spans.append(inner)
                    stripped_out.append(" ")
                    i = found + 1
                    continue
            stripped_out.append("$")
            i += 1
            continue

        stripped_out.append(body[i])
        i += 1

    return display_blocks, inline_spans, delim_errors, "".join(stripped_out)


# ---------------------------------------------------------------------------
# HTML Structural Parsers (Figures, Tables, Exercises, Solutions, Glossary)
# ---------------------------------------------------------------------------

class StructureHTMLParser(HTMLParser):
    """Parse HTML tables, figures, images, exercises, solutions, and glossary <dl>."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.figures: List[Dict[str, Any]] = []
        self.tables: List[Dict[str, Any]] = []
        self.exercise_ids: List[str] = []
        self.solution_count: int = 0
        self.dt_count: int = 0
        self.dd_count: int = 0
        self.a_hrefs: List[str] = []
        self.img_alts: List[Tuple[str, str]] = []

        self._cur_fig: Optional[Dict[str, Any]] = None
        self._cur_table: Optional[Dict[str, Any]] = None
        self._cur_section: Optional[str] = None  # thead | tbody
        self._cur_row: Optional[List[Tuple[str, int, int]]] = None

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        ad = {k.lower(): (v or "") for k, v in attrs}

        if t == "figure":
            cls = ad.get("class", "")
            self._cur_fig = {"id": ad.get("id", ""), "class": cls, "imgs": []}
            self.figures.append(self._cur_fig)
        elif t == "img":
            src = ad.get("src", "")
            fname = src.split("/")[-1] if src else ""
            alt = ad.get("alt", "")
            self.img_alts.append((fname, alt))
            if self._cur_fig is not None and fname:
                self._cur_fig["imgs"].append(fname)
        elif t == "table":
            self._cur_table = {"id": ad.get("id", ""), "thead": [], "tbody": []}
            self.tables.append(self._cur_table)
            self._cur_section = "tbody"
        elif t in ("thead", "tbody") and self._cur_table is not None:
            self._cur_section = t
        elif t == "tr" and self._cur_table is not None:
            self._cur_row = []
            sec = self._cur_section or "tbody"
            self._cur_table[sec].append(self._cur_row)
        elif t in ("th", "td") and self._cur_row is not None:
            cs = int(ad["colspan"]) if ad.get("colspan", "").isdigit() else 1
            rs = int(ad["rowspan"]) if ad.get("rowspan", "").isdigit() else 1
            self._cur_row.append((t, cs, rs))
        elif t == "div":
            cls_tokens = ad.get("class", "").split()
            if "exercise" in cls_tokens:
                self.exercise_ids.append(ad.get("id", ""))
        elif t == "details":
            cls_tokens = ad.get("class", "").split()
            if "solution" in cls_tokens:
                self.solution_count += 1
        elif t == "dt":
            self.dt_count += 1
        elif t == "dd":
            self.dd_count += 1
        elif t == "a":
            href = ad.get("href", "").strip()
            if href:
                self.a_hrefs.append(href)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "figure":
            self._cur_fig = None
        elif t == "table":
            self._cur_table = None
            self._cur_section = None
            self._cur_row = None
        elif t == "tr":
            self._cur_row = None


def parse_markdown_outline(body: str) -> Tuple[List[int], List[str], List[str]]:
    """Return (heading_levels, callout_types, callout_errors)."""
    heading_levels: List[int] = []
    callouts: List[str] = []
    callout_errors: List[str] = []

    in_code = False
    in_math = False
    fence_stack: List[str] = []

    for lineno, raw_line in enumerate(body.splitlines(), start=1):
        line = raw_line.rstrip()
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.strip() == "$$":
            in_math = not in_math
            continue
        if in_math:
            continue

        m_open = FENCE_OPEN_RE.match(line)
        if m_open:
            ctype = m_open.group(1).lower()
            callouts.append(ctype)
            fence_stack.append(ctype)
            continue
        if FENCE_CLOSE_RE.match(line):
            if not fence_stack:
                callout_errors.append(f"Unmatched closing ':::' at line {lineno}")
            else:
                fence_stack.pop()
            continue

        m_h = HEADING_RE.match(line)
        if m_h:
            heading_levels.append(len(m_h.group(1)))

    if fence_stack:
        callout_errors.append(f"Unclosed callout fence(s): {fence_stack}")

    return heading_levels, callouts, callout_errors


# ---------------------------------------------------------------------------
# Check 1: Structural Conservation
# ---------------------------------------------------------------------------

def check_structure(
    en_meta: Dict[str, str],
    zh_meta: Dict[str, str],
    en_body: str,
    zh_body: str,
    en_display_math: List[str],
    zh_display_math: List[str],
    en_inline_math: List[str],
    zh_inline_math: List[str],
) -> List[Issue]:
    issues: List[Issue] = []

    # Frontmatter checks
    for key in ("module_id", "part", "chapter_num", "chapter_slug", "section_num", "title_en", "uuid", "source_sha256"):
        if en_meta.get(key) and zh_meta.get(key) != en_meta.get(key):
            issues.append(Issue(
                "structure", "ERROR",
                f"Frontmatter field '{key}' mismatch",
                f"expected={en_meta.get(key)!r}, got={zh_meta.get(key)!r}",
            ))
    if not zh_meta.get("title_zh", "").strip():
        issues.append(Issue("structure", "ERROR", "Frontmatter 'title_zh' is empty"))
    if zh_meta.get("lang", "").lower() not in ("zh", "zh-cn", "zh-hans"):
        issues.append(Issue(
            "structure", "WARN",
            f"Frontmatter 'lang' should be 'zh-CN' or 'zh' (got {zh_meta.get('lang')!r})",
        ))

    # Headings & Callouts
    en_h, en_c, _ = parse_markdown_outline(en_body)
    zh_h, zh_c, zh_c_errs = parse_markdown_outline(zh_body)

    for e in zh_c_errs:
        issues.append(Issue("structure", "ERROR", f"Callout fence error: {e}"))

    if en_h != zh_h:
        issues.append(Issue(
            "structure", "ERROR",
            f"Heading structure mismatch (count {len(en_h)} vs {len(zh_h)})",
            f"en_levels={en_h}, zh_levels={zh_h}",
        ))
    if en_c != zh_c:
        issues.append(Issue(
            "structure", "ERROR",
            f"Callout block sequence mismatch ({len(en_c)} vs {len(zh_c)})",
            f"en={en_c}, zh={zh_c}",
        ))

    # HTML structures
    p_en = StructureHTMLParser()
    p_en.feed(en_body)
    p_zh = StructureHTMLParser()
    p_zh.feed(zh_body)

    # Figures & IDs & media filenames
    en_fig_ids = [f["id"] for f in p_en.figures]
    zh_fig_ids = [f["id"] for f in p_zh.figures]
    if en_fig_ids != zh_fig_ids:
        issues.append(Issue(
            "structure", "ERROR",
            f"Figure count/IDs mismatch ({len(en_fig_ids)} vs {len(zh_fig_ids)})",
            f"missing={set(en_fig_ids) - set(zh_fig_ids)}, extra={set(zh_fig_ids) - set(en_fig_ids)}",
        ))
    en_imgs = [img for f in p_en.figures for img in f["imgs"]]
    zh_imgs = [img for f in p_zh.figures for img in f["imgs"]]
    if en_imgs != zh_imgs:
        issues.append(Issue(
            "structure", "ERROR",
            "Figure image filename list mismatch (must keep original ../../media/<filename>)",
            f"en={en_imgs}, zh={zh_imgs}",
        ))

    # Tables & exact cell geometry (rows, th/td, colspan, rowspan)
    if len(p_en.tables) != len(p_zh.tables):
        issues.append(Issue(
            "structure", "ERROR",
            f"Table count mismatch ({len(p_en.tables)} vs {len(p_zh.tables)})",
        ))
    else:
        for idx, (te, tz) in enumerate(zip(p_en.tables, p_zh.tables), start=1):
            if te["id"] != tz["id"]:
                issues.append(Issue(
                    "structure", "ERROR",
                    f"Table #{idx} id mismatch ({te['id']!r} vs {tz['id']!r})",
                ))
            for sec in ("thead", "tbody"):
                if len(te[sec]) != len(tz[sec]):
                    issues.append(Issue(
                        "structure", "ERROR",
                        f"Table {te['id'] or idx} <{sec}> row count mismatch ({len(te[sec])} vs {len(tz[sec])})",
                    ))
                else:
                    for r_idx, (re_row, rz_row) in enumerate(zip(te[sec], tz[sec]), start=1):
                        if re_row != rz_row:
                            issues.append(Issue(
                                "structure", "ERROR",
                                f"Table {te['id'] or idx} <{sec}> row {r_idx} cell/span structure mismatch",
                                f"en={re_row}, zh={rz_row}",
                            ))

    # Equations (exclude translator-added <div class="figure-legend"> from EN vs ZH inline count comparison)
    if len(en_display_math) != len(zh_display_math):
        issues.append(Issue(
            "structure", "ERROR",
            f"Display equation block count mismatch ({len(en_display_math)} vs {len(zh_display_math)})",
        ))
    zh_body_no_legend = re.sub(
        r'<div\s+class="figure-legend"[^>]*>.*?</div>', "", zh_body, flags=re.DOTALL | re.IGNORECASE
    )
    _, zh_inl_no_legend, _, _ = extract_math_spans(zh_body_no_legend)
    if len(zh_inl_no_legend) < len(en_inline_math):
        issues.append(Issue(
            "structure", "WARN",
            f"Inline math count dropped ({len(en_inline_math)} in EN vs {len(zh_inl_no_legend)} in ZH outside figure-legend)",
        ))

    # Exercises & Solutions
    if len(p_en.exercise_ids) != len(p_zh.exercise_ids):
        issues.append(Issue(
            "structure", "ERROR",
            f"Exercise count mismatch ({len(p_en.exercise_ids)} vs {len(p_zh.exercise_ids)})",
        ))
    if p_en.solution_count != p_zh.solution_count:
        issues.append(Issue(
            "structure", "ERROR",
            f"Solution (<details class=\"solution\">) count mismatch ({p_en.solution_count} vs {p_zh.solution_count})",
        ))

    # Glossary <dt>/<dd>
    if p_en.dt_count != p_zh.dt_count or p_en.dd_count != p_zh.dd_count:
        issues.append(Issue(
            "structure", "ERROR",
            f"Glossary <dl> entry count mismatch (EN dt={p_en.dt_count}/dd={p_en.dd_count} vs ZH dt={p_zh.dt_count}/dd={p_zh.dd_count})",
        ))

    return issues


# ---------------------------------------------------------------------------
# Check 2: Glossary Term Compliance
# ---------------------------------------------------------------------------

def load_canonical_glossary(path: Path) -> Dict[str, Dict[str, Any]]:
    """Load glossary/canonical_glossary.json normalized by lowercase English key."""
    if not path.is_file():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    items: List[Dict[str, Any]] = []
    if isinstance(raw, list):
        items = raw
    elif isinstance(raw, dict):
        if isinstance(raw.get("terms"), list):
            items = raw["terms"]
        elif isinstance(raw.get("entries"), list):
            items = raw["entries"]
        elif isinstance(raw.get("glossary"), list):
            items = raw["glossary"]
        else:
            # Dict keyed by English term
            for k, v in raw.items():
                if isinstance(v, dict) and ("zh" in v or "en" in v):
                    item = dict(v)
                    item.setdefault("en", k)
                    items.append(item)
    index: Dict[str, Dict[str, Any]] = {}
    for entry in items:
        en = re.sub(r"\s+", " ", str(entry.get("en", "")).strip()).lower()
        if not en:
            continue
        index[en] = {
            "en": en,
            "zh": str(entry.get("zh", "")).strip(),
            "aliases_zh": [str(a).strip() for a in (entry.get("aliases_zh") or []) if str(a).strip()],
            "forbidden_zh": [str(f).strip() for f in (entry.get("forbidden_zh") or []) if str(f).strip()],
        }
    return index


def _extract_tagged_terms(body: str) -> Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]:
    """Return (inline_terms[(data_en, inner)], glossary_dt_terms[(data_en, inner)])."""
    inline: List[Tuple[str, str]] = []
    for rx in (SPAN_TERM_RE, SPAN_TERM_REV_RE):
        for m in rx.finditer(body):
            key = re.sub(r"\s+", " ", html_lib.unescape(m.group(1)).strip()).lower()
            inner = html_lib.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
            inline.append((key, inner))
    dts: List[Tuple[str, str]] = []
    for m in DT_TERM_RE.finditer(body):
        key = re.sub(r"\s+", " ", html_lib.unescape(m.group(1)).strip()).lower()
        inner = html_lib.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
        dts.append((key, inner))
    return inline, dts


def _strip_parenthetical_en(text: str) -> str:
    """Strip trailing English gloss like '机会成本（opportunity cost）' -> '机会成本'."""
    s = re.sub(r"[（(]\s*[A-Za-z0-9][^）)]*[）)]\s*$", "", text).strip()
    s = re.sub(r"[“”\"'‘’《》]", "", s).strip()
    return s


def check_glossary(
    en_body: str,
    zh_body: str,
    zh_stripped_math: str,
    glossary: Dict[str, Dict[str, Any]],
) -> List[Issue]:
    issues: List[Issue] = []

    en_inline, en_dts = _extract_tagged_terms(en_body)
    zh_inline, zh_dts = _extract_tagged_terms(zh_body)

    # 1. Verify data-en key multiset conservation
    c_en_in = Counter(k for k, _ in en_inline)
    c_zh_in = Counter(k for k, _ in zh_inline)
    if c_en_in != c_zh_in:
        missing = dict(c_en_in - c_zh_in)
        extra = dict(c_zh_in - c_en_in)
        issues.append(Issue(
            "glossary", "ERROR",
            'Inline <span class="term" data-en="..."> keys do not match source_en',
            f"missing={missing}, extra={extra}",
        ))

    c_en_dt = Counter(k for k, _ in en_dts)
    c_zh_dt = Counter(k for k, _ in zh_dts)
    if c_en_dt != c_zh_dt:
        missing = dict(c_en_dt - c_zh_dt)
        extra = dict(c_zh_dt - c_en_dt)
        issues.append(Issue(
            "glossary", "ERROR",
            'Glossary <dt data-en="..."> keys do not match source_en',
            f"missing={missing}, extra={extra}",
        ))

    # 2. Check against canonical_glossary.json
    if not glossary:
        issues.append(Issue(
            "glossary", "WARN",
            "glossary/canonical_glossary.json not found or empty — skipping canonical term lookup",
        ))
    else:
        seen_keys: Set[str] = set()
        # Collect all legitimate canonical/alias forms across glossary to avoid false positives in free-prose scan
        all_legit_zh: Set[str] = set()
        for g_entry in glossary.values():
            for cand in [g_entry["zh"]] + g_entry["aliases_zh"]:
                c_raw = re.sub(r"\s+", "", cand)
                c_clean = re.sub(r"\s+", "", _strip_parenthetical_en(cand))
                if c_raw:
                    all_legit_zh.add(c_raw)
                if c_clean:
                    all_legit_zh.add(c_clean)

        for kind, pairs in (("span.term", zh_inline), ("glossary.dt", zh_dts)):
            for key, raw_inner in pairs:
                entry = glossary.get(key)
                if not entry:
                    issues.append(Issue(
                        "glossary", "WARN",
                        f"Term data-en={key!r} ({kind}) not found in canonical_glossary.json",
                    ))
                    continue
                seen_keys.add(key)
                norm_raw = re.sub(r"\s+", "", raw_inner)
                zh_clean = _strip_parenthetical_en(raw_inner)
                norm_zh_clean = re.sub(r"\s+", "", zh_clean)
                canonical = entry["zh"]
                allowed = [canonical] + entry["aliases_zh"]
                allowed_norm_raw = [re.sub(r"\s+", "", c) for c in allowed if re.sub(r"\s+", "", c)]
                allowed_norm_clean = [
                    re.sub(r"\s+", "", _strip_parenthetical_en(c))
                    for c in allowed
                    if re.sub(r"\s+", "", _strip_parenthetical_en(c))
                ]
                allowed_all = set(allowed_norm_raw) | set(allowed_norm_clean)
                forbidden = entry["forbidden_zh"]

                # Forbidden check first:
                # If a forbidden string is a substring of any allowed canonical/alias form
                # (e.g. quantity demanded zh="需求量", forbidden_zh=["需求"]), require exact match
                # so the canonical translation itself is never false-flagged.
                hit_forb: List[str] = []
                for f in forbidden:
                    nf = re.sub(r"\s+", "", _strip_parenthetical_en(f))
                    if not nf:
                        continue
                    is_sub_of_allowed = any(nf in a for a in allowed_all)
                    if is_sub_of_allowed:
                        if norm_zh_clean == nf or norm_raw == nf:
                            hit_forb.append(f)
                    else:
                        if nf in norm_zh_clean or nf in norm_raw:
                            hit_forb.append(f)
                if hit_forb:
                    issues.append(Issue(
                        "glossary", "ERROR",
                        f"Forbidden mistranslation for {key!r} ({kind}): got {raw_inner!r}, forbidden={hit_forb}, expected={canonical!r}",
                    ))
                    continue

                # Canonical / alias match (normalize both inner text and allowed candidates)
                matched = False
                for nc in allowed_all:
                    if norm_raw == nc or norm_zh_clean == nc or nc in norm_zh_clean:
                        matched = True
                        break
                if not matched:
                    issues.append(Issue(
                        "glossary", "ERROR",
                        f"Non-canonical translation for {key!r} ({kind}): got {raw_inner!r}, expected {canonical!r} (aliases: {entry['aliases_zh']})",
                    ))

        # 3. Also scan prose outside HTML tags for unambiguous forbidden_zh of terms used in this module
        prose_only = re.sub(r"\s+", "", re.sub(r"<[^>]+>", " ", zh_stripped_math))
        for key in seen_keys:
            for forb in glossary[key]["forbidden_zh"]:
                nf = re.sub(r"\s+", "", forb)
                # Only scan multi-char forbidden terms that are NOT themselves a legitimate term/substring in the glossary
                if len(nf) >= 3 and not any(nf in legit for legit in all_legit_zh) and nf in prose_only:
                    issues.append(Issue(
                        "glossary", "ERROR",
                        f"Forbidden prose term {forb!r} detected (canonical for {key!r} is {glossary[key]['zh']!r})",
                    ))

    # 4. Global STYLE_GUIDE red-line forbidden mistranslations scan
    prose_plain = re.sub(r"<[^>]+>", " ", zh_stripped_math)
    for bad, good in GLOBAL_REDLINE_FORBIDDEN.items():
        if bad in prose_plain:
            issues.append(Issue(
                "glossary", "ERROR",
                f"STYLE_GUIDE red-line mistranslation {bad!r} found — must use {good}",
            ))

    return issues


# ---------------------------------------------------------------------------
# Check 3: Numeric & Magnitude Audit
# ---------------------------------------------------------------------------

EN_MAG_RE = re.compile(
    r"(?P<curr>\$)?\s*(?P<num>\d+(?:,\d{3})*(?:\.\d+)?)\s*(?P<unit>trillion|billion|million|thousand)\b",
    re.IGNORECASE,
)
ZH_MAG_RE = re.compile(
    r"(?P<num>\d+(?:,\d{3})*(?:\.\d+)?)\s*(?P<unit>万亿|十亿|百万|亿|万|千)"
)
YEAR_RE = re.compile(r"(?<![A-Za-z0-9_.-])((?:17|18|19|20)\d{2})(?![A-Za-z0-9_.-])")
PCT_RE = re.compile(r"(?<![A-Za-z0-9_.])(\d+(?:,\d{3})*(?:\.\d+)?)\s*%")

EN_UNIT_MULT = {
    "thousand": 1e3,
    "million": 1e6,
    "billion": 1e9,
    "trillion": 1e12,
}
ZH_UNIT_MULT = {
    "千": 1e3,
    "万": 1e4,
    "百万": 1e6,
    "亿": 1e8,
    "十亿": 1e9,
    "万亿": 1e12,
}


def _strip_non_prose_for_numbers(body: str) -> str:
    """Strip HTML tags/attributes, URLs, anchor IDs, and code blocks while preserving prose/table/math numbers."""
    s = re.sub(r"```.*?```", " ", body, flags=re.DOTALL)
    # Strip markdown link destinations ](...)
    s = re.sub(r"\]\([^)]+\)", "]", s)
    # Strip {#id} anchors
    s = re.sub(r"\{#[^}]+\}", " ", s)
    # Strip HTML tags (keeps text between tags!)
    s = re.sub(r"<[^>]+>", " ", s)
    # Strip raw URLs
    s = re.sub(r"https?://\S+", " ", s)
    # Remove OpenStax figure/table numbering tokens like "Figure 5.2" / "图 5.2" to avoid noise
    return s


def _val_matches(target: float, candidates: List[float], rel_tol: float = 0.015) -> bool:
    for c in candidates:
        if target == 0:
            if c == 0:
                return True
        elif abs(c - target) / abs(target) <= rel_tol:
            return True
    return False


def check_numeric(en_body: str, zh_body: str) -> List[Issue]:
    issues: List[Issue] = []

    en_clean = _strip_non_prose_for_numbers(en_body)
    zh_clean = _strip_non_prose_for_numbers(zh_body)

    # 1. Magnitude audit (million / billion / trillion)
    en_mags: List[Tuple[str, float, float, str]] = []  # (raw, base_num, full_val, unit)
    for m in EN_MAG_RE.finditer(en_clean):
        base = float(m.group("num").replace(",", ""))
        unit = m.group("unit").lower()
        val = base * EN_UNIT_MULT[unit]
        en_mags.append((m.group(0).strip(), base, val, unit))

    zh_mag_vals: List[float] = []
    zh_mag_raws: List[Tuple[str, float]] = []
    for m in ZH_MAG_RE.finditer(zh_clean):
        base = float(m.group("num").replace(",", ""))
        unit = m.group("unit")
        val = base * ZH_UNIT_MULT[unit]
        zh_mag_vals.append(val)
        zh_mag_raws.append((m.group(0).strip(), val))

    # Also collect plain large numbers >= 1000 in ZH (e.g., "$5 thousand" -> "5,000 美元")
    zh_plain_nums: List[float] = []
    for m in re.finditer(r"(?<![A-Za-z0-9_])(\d+(?:,\d{3})*(?:\.\d+)?)(?![A-Za-z0-9_])", zh_clean):
        try:
            zh_plain_nums.append(float(m.group(1).replace(",", "")))
        except ValueError:
            pass

    all_zh_vals = zh_mag_vals + [x for x in zh_plain_nums if x >= 1000]
    has_unit_scaled_header = bool(re.search(r"单位[：:]\s*(?:十亿|百万|万亿|千)", zh_clean))

    for raw, base, val, unit in en_mags:
        if unit == "thousand":
            # thousand can be rendered as 5,000 or 5千 or 0.5万
            if _val_matches(val, all_zh_vals):
                continue
            if has_unit_scaled_header and _val_matches(base, zh_plain_nums):
                continue
            issues.append(Issue(
                "numeric", "WARN",
                f"Source magnitude {raw!r} (={val:,.0f}) not found in translation",
            ))
            continue

        # million / billion / trillion — strict order-of-magnitude check!
        if _val_matches(val, all_zh_vals):
            continue
        if has_unit_scaled_header and _val_matches(base, zh_plain_nums):
            continue

        # Check specifically for 10x / 100x / 0.1x / 0.01x translation errors!
        err_factor = None
        for factor, label in (
            (0.1, "10x TOO SMALL (classic billion->亿 or million->十万 error!)"),
            (10.0, "10x TOO LARGE"),
            (0.01, "100x TOO SMALL (classic million->万 error!)"),
            (100.0, "100x TOO LARGE"),
            (0.0001, "10,000x TOO SMALL (classic trillion->亿 error!)"),
        ):
            if _val_matches(val * factor, zh_mag_vals):
                hit = next((r for r, v in zh_mag_raws if abs(v - val * factor) / (val * factor) <= 0.015), "")
                err_factor = f"{label}: matched {hit!r}"
                break

        if err_factor:
            issues.append(Issue(
                "numeric", "ERROR",
                f"Magnitude order-of-magnitude error for {raw!r} (expected {val:,.0f})",
                err_factor,
            ))
        else:
            issues.append(Issue(
                "numeric", "ERROR",
                f"Missing or mismatched magnitude for {raw!r} (expected {val:,.0f})",
            ))

    # 2. Percentages audit
    en_pcts = Counter(float(m.group(1).replace(",", "")) for m in PCT_RE.finditer(en_clean))
    zh_pcts = Counter(float(m.group(1).replace(",", "")) for m in PCT_RE.finditer(zh_clean))
    missing_pcts = en_pcts - zh_pcts
    for pct_val, diff in missing_pcts.items():
        # Format cleanly
        pct_str = f"{pct_val:g}%"
        issues.append(Issue(
            "numeric", "WARN",
            f"Percentage {pct_str} appears {en_pcts[pct_val]}x in EN but only {zh_pcts[pct_val]}x in ZH",
        ))

    # 3. Years audit (ignore references section since bibliography dates are citations; check full text!)
    en_years = Counter(m.group(1) for m in YEAR_RE.finditer(en_clean))
    zh_years = Counter(m.group(1) for m in YEAR_RE.finditer(zh_clean))
    # Account for decades like "1970s" -> "70 年代"
    decade_years = set(re.findall(r"\b((?:18|19|20)\d0)s\b", en_clean))
    for yr, cnt in en_years.items():
        if zh_years[yr] < cnt:
            if yr in decade_years and re.search(rf"{yr[2:]}\s*年代", zh_clean):
                continue
            # Also skip if year is actually a round quantity/dollar amount like $2000 or 1800 units
            if re.search(rf"\${yr}\b|\b{yr}\s+(?:units|dollars|cars|workers|tons|barrels)\b", en_clean, re.I):
                continue
            issues.append(Issue(
                "numeric", "WARN",
                f"Year {yr} appears {cnt}x in EN but only {zh_years[yr]}x in ZH",
            ))

    return issues


# ---------------------------------------------------------------------------
# Check 4: LaTeX Syntax Check
# ---------------------------------------------------------------------------

def _check_single_latex(tex: str, label: str) -> List[Issue]:
    issues: List[Issue] = []

    if re.search(r"</?(?:m:[a-z]+|math|mrow|mfrac|mtable|mtext|mn|mo|mi)\b", tex, re.I):
        issues.append(Issue("latex", "ERROR", f"Leaked MathML tag inside {label}", tex[:120]))

    if re.search(r"&(?:gt|lt|amp|nbsp);", tex, re.I):
        issues.append(Issue("latex", "ERROR", f"HTML entity (&gt;/&lt;/&amp;) inside LaTeX {label} (breaks KaTeX)", tex[:120]))

    # Walk char by char tracking braces and unescaped $ / %
    i = 0
    n = len(tex)
    depth = 0
    extra_close = False
    while i < n:
        ch = tex[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "$":
            issues.append(Issue("latex", "ERROR", f"Unescaped '$' inside {label}", tex[:120]))
        elif ch == "%":
            issues.append(Issue("latex", "ERROR", f"Unescaped '%' inside {label}", tex[:120]))
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                extra_close = True
                depth = 0
        i += 1

    if depth != 0 or extra_close:
        issues.append(Issue(
            "latex", "ERROR",
            f"Unbalanced braces '{{}}' inside {label} (remaining depth={depth})",
            tex[:120],
        ))

    # Verify \frac has two braced groups
    for m in re.finditer(r"\\frac\b", tex):
        pos = m.end()
        ok = True
        for _ in range(2):
            while pos < n and tex[pos].isspace():
                pos += 1
            if pos >= n or tex[pos] != "{":
                ok = False
                break
            d = 1
            pos += 1
            while pos < n and d > 0:
                if tex[pos] == "\\" and pos + 1 < n:
                    pos += 2
                    continue
                if tex[pos] == "{":
                    d += 1
                elif tex[pos] == "}":
                    d -= 1
                pos += 1
            if d != 0:
                ok = False
                break
        if not ok:
            issues.append(Issue("latex", "ERROR", f"Malformed \\frac arguments in {label}", tex[m.start():m.start()+80]))

    # Verify \text has braced group
    for m in re.finditer(r"\\text\b(?![A-Za-z])", tex):
        pos = m.end()
        while pos < n and tex[pos].isspace():
            pos += 1
        if pos >= n or tex[pos] != "{":
            issues.append(Issue("latex", "ERROR", f"Malformed \\text{{...}} in {label}", tex[m.start():m.start()+60]))

    # Verify \begin / \end balance
    begins = re.findall(r"\\begin\{([^}]+)\}", tex)
    ends = re.findall(r"\\end\{([^}]+)\}", tex)
    if sorted(begins) != sorted(ends):
        issues.append(Issue(
            "latex", "ERROR",
            f"Mismatched \\begin/\\end in {label}: {begins} vs {ends}",
        ))

    # Verify \left / \right balance
    lefts = len(re.findall(r"\\left(?![A-Za-z])", tex))
    rights = len(re.findall(r"\\right(?![A-Za-z])", tex))
    if lefts != rights:
        issues.append(Issue(
            "latex", "ERROR",
            f"Mismatched \\left ({lefts}) vs \\right ({rights}) in {label}",
        ))

    # Check for fullwidth Chinese punctuation outside \text{...} (STYLE_GUIDE Section 5)
    outside_text = _strip_text_cmds(tex)
    fw = re.findall(r"[，。；：（）＝＋－×÷]", outside_text)
    if fw:
        issues.append(Issue(
            "latex", "ERROR",
            f"Fullwidth CJK punctuation/operator {fw} outside \\text{{...}} in {label}",
            tex[:120],
        ))

    return issues


def check_latex(
    zh_display_math: List[str],
    zh_inline_math: List[str],
    delim_errors: List[str],
) -> List[Issue]:
    issues: List[Issue] = []
    for err in delim_errors:
        issues.append(Issue("latex", "ERROR", err))
    for idx, tex in enumerate(zh_display_math, start=1):
        issues.extend(_check_single_latex(tex, f"display equation #{idx}"))
    for idx, tex in enumerate(zh_inline_math, start=1):
        issues.extend(_check_single_latex(tex, f"inline math #{idx}"))
    return issues


# ---------------------------------------------------------------------------
# Check 5: Anchor & Link Integrity
# ---------------------------------------------------------------------------

MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def _extract_anchors(body: str) -> Set[str]:
    anchors = set(HEADING_ID_RE.findall(body))
    anchors.update(ATTR_ID_RE.findall(body))
    return anchors


def _extract_links(body: str) -> Tuple[Counter, Counter]:
    """Return (internal_links_counter, external_urls_counter)."""
    internal = Counter()
    external = Counter()

    def classify(href: str) -> None:
        href = html_lib.unescape(href).strip()
        if not href:
            return
        if href.startswith(("http://", "https://")):
            external[href] += 1
        elif href.startswith(("#", "doc:")):
            internal[href] += 1

    for m in MD_LINK_RE.finditer(body):
        classify(m.group(1))
    p = StructureHTMLParser()
    p.feed(body)
    for href in p.a_hrefs:
        classify(href)

    return internal, external


def check_anchors_and_links(en_body: str, zh_body: str) -> List[Issue]:
    issues: List[Issue] = []

    en_anchors = _extract_anchors(en_body)
    zh_anchors = _extract_anchors(zh_body)

    missing_anchors = sorted(en_anchors - zh_anchors)
    if missing_anchors:
        issues.append(Issue(
            "anchors", "ERROR",
            f"Missing {len(missing_anchors)} anchor ID(s) from source_en",
            ", ".join(missing_anchors[:15]),
        ))

    en_int, en_ext = _extract_links(en_body)
    zh_int, zh_ext = _extract_links(zh_body)

    missing_int = dict(en_int - zh_int)
    if missing_int:
        issues.append(Issue(
            "anchors", "ERROR",
            f"Missing internal link target(s): {missing_int}",
        ))

    # Check intra-module #target links resolve to existing anchors
    for href in zh_int:
        if href.startswith("#") and len(href) > 1:
            tid = href[1:]
            if tid not in zh_anchors:
                issues.append(Issue(
                    "anchors", "ERROR",
                    f"Broken intra-module anchor link '{href}' (no matching id in module)",
                ))

    missing_ext = dict(en_ext - zh_ext)
    if missing_ext:
        issues.append(Issue(
            "anchors", "WARN",
            f"External URL(s) missing or modified vs source_en: {list(missing_ext.keys())[:5]}",
        ))

    return issues


# ---------------------------------------------------------------------------
# Check 6: Untranslated English Residual & XML Leakage Scan
# ---------------------------------------------------------------------------

def _strip_allowed_english(para: str) -> str:
    """Remove URLs, HTML tags/attrs, parenthetical English glosses, and inline credits."""
    s = re.sub(r"```.*?```", " ", para, flags=re.DOTALL)
    s = re.sub(r"`[^`]+`", " ", s)
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"\]\([^)]+\)", "]", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\{#[^}]+\}", " ", s)
    # Remove parenthetical bilingual glosses like （price elasticity of demand） or (Credit: ...)
    s = re.sub(r"[（(]\s*[A-Za-z][^）)]{0,140}[）)]", " ", s)
    # Remove explicit Credit / Source attributions inside captions
    s = re.sub(r"[（(](?:图片来源|资料来源|数据来源|Credit)[：:][^）)]*[）)]", " ", s, flags=re.I)
    return s


def check_residual_and_leaks(zh_body: str, zh_stripped_math: str) -> List[Issue]:
    issues: List[Issue] = []

    # 1. XML / CNXML / MathML tag leakage
    leaks = sorted(set(XML_LEAK_RE.findall(zh_body)))
    if leaks:
        issues.append(Issue(
            "residual", "ERROR",
            f"Leaked CNXML/MathML XML tag(s) detected: {leaks}",
        ))

    # 2. Remove References section & figure-legend divs before English prose scan
    scan_text = re.sub(
        r'<section\s+class="references"[^>]*>.*?</section>',
        "",
        zh_stripped_math,
        flags=re.DOTALL | re.IGNORECASE,
    )
    scan_text = re.sub(
        r'<div\s+class="figure-legend"[^>]*>.*?</div>',
        "",
        scan_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    # Also ignore preface reviewer/author bio lists if present; normal chapters have none
    # Split into paragraphs
    en_word_run_re = re.compile(r"\b(?:[A-Za-z]+(?:['’-][A-Za-z]+)?\s+){11,}[A-Za-z]+\b")

    for p_idx, raw_para in enumerate(re.split(r"\n\s*\n", scan_text), start=1):
        stripped_line = raw_para.strip()
        if not stripped_line or stripped_line.startswith(":::") or stripped_line.startswith("<!--"):
            continue
        cleaned = _strip_allowed_english(stripped_line)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        if len(cleaned) < 25:
            continue

        # Check for long consecutive English prose run (>= 12 words)
        m_run = en_word_run_re.search(cleaned)
        if m_run:
            issues.append(Issue(
                "residual", "ERROR",
                f"Untranslated English prose run detected in paragraph #{p_idx}",
                m_run.group(0)[:120],
            ))
            continue

        # Check overall ASCII-letter dominance in substantial paragraphs
        cjk_chars = len(CJK_RE.findall(cleaned))
        ascii_letters = len(re.findall(r"[A-Za-z]", cleaned))
        non_ws = len(re.sub(r"\s+", "", cleaned))
        if non_ws >= 60 and ascii_letters / non_ws > 0.65 and cjk_chars < 5:
            issues.append(Issue(
                "residual", "ERROR",
                f"Paragraph #{p_idx} appears predominantly untranslated English ({ascii_letters} Latin chars, {cjk_chars} CJK chars)",
                cleaned[:120],
            ))

    # 3. Check <img alt="..."> was translated
    p_zh = StructureHTMLParser()
    p_zh.feed(zh_body)
    for fname, alt in p_zh.img_alts:
        if alt and not CJK_RE.search(alt) and len(re.findall(r"\b[A-Za-z]{3,}\b", alt)) >= 8:
            issues.append(Issue(
                "residual", "WARN",
                f"Image alt attribute for {fname!r} appears untranslated",
                alt[:100],
            ))

    return issues


# ---------------------------------------------------------------------------
# Module Validation Orchestrator
# ---------------------------------------------------------------------------

def validate_pair(
    module_id: str,
    source_path: Path,
    target_path: Path,
    glossary: Dict[str, Dict[str, Any]],
) -> ModuleReport:
    report = ModuleReport(
        module_id=module_id,
        source_path=str(source_path),
        target_path=str(target_path),
    )

    if not source_path.is_file():
        report.issues.append(Issue("structure", "ERROR", f"Source file not found: {source_path}"))
        return report
    if not target_path.is_file():
        report.issues.append(Issue("structure", "ERROR", f"Translated file not found: {target_path}"))
        return report

    en_text = source_path.read_text(encoding="utf-8")
    zh_text = target_path.read_text(encoding="utf-8")

    en_meta, en_body = parse_frontmatter(en_text)
    zh_meta, zh_body = parse_frontmatter(zh_text)

    en_disp, en_inl, _, _ = extract_math_spans(en_body)
    zh_disp, zh_inl, zh_delim_errs, zh_stripped_math = extract_math_spans(zh_body)

    # Run all 6 checks
    report.issues.extend(check_structure(en_meta, zh_meta, en_body, zh_body, en_disp, zh_disp, en_inl, zh_inl))
    report.issues.extend(check_glossary(en_body, zh_body, zh_stripped_math, glossary))
    report.issues.extend(check_numeric(en_body, zh_body))
    report.issues.extend(check_latex(zh_disp, zh_inl, zh_delim_errs))
    report.issues.extend(check_anchors_and_links(en_body, zh_body))
    report.issues.extend(check_residual_and_leaks(zh_body, zh_stripped_math))

    return report


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Simplified Chinese translations against source_en/.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--module", help="Module ID(s) to validate (e.g. m63580 or m63580,m63916)")
    group.add_argument("--all", action="store_true", help="Validate all translated modules present in translated_zh/")
    group.add_argument("--source", help="Explicit source_en Markdown file (use with --target)")
    parser.add_argument("--target", help="Explicit translated_zh Markdown file (use with --source)")
    parser.add_argument("--glossary", help="Override path to canonical_glossary.json")
    parser.add_argument("--require-all", action="store_true", help="With --all, fail if any manifest module is untranslated")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON report to stdout")
    args = parser.parse_args(argv)

    project_root = Path(__file__).resolve().parent.parent
    glossary_path = Path(args.glossary) if args.glossary else (project_root / "glossary" / "canonical_glossary.json")
    glossary = load_canonical_glossary(glossary_path)

    reports: List[ModuleReport] = []
    skipped_untranslated = 0

    if args.source:
        if not args.target:
            parser.error("--source requires --target")
        src_p = Path(args.source)
        tgt_p = Path(args.target)
        mod_id = src_p.stem
        reports.append(validate_pair(mod_id, src_p, tgt_p, glossary))
    else:
        manifest_path = project_root / "progress" / "manifest.json"
        if not manifest_path.is_file():
            print(f"[ERROR] Manifest not found: {manifest_path}", file=sys.stderr)
            return 2
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        mods_by_id = {m["module_id"]: m for m in manifest["modules"]}

        if args.module:
            req_ids = [x.strip() for x in args.module.split(",") if x.strip()]
            for mid in req_ids:
                if mid not in mods_by_id:
                    rep = ModuleReport(mid, "", "")
                    rep.issues.append(Issue("structure", "ERROR", f"Unknown module_id {mid!r} not in manifest.json"))
                    reports.append(rep)
                    continue
                m = mods_by_id[mid]
                reports.append(validate_pair(mid, project_root / m["source_path"], project_root / m["zh_path"], glossary))
        else:
            for m in manifest["modules"]:
                src_p = project_root / m["source_path"]
                tgt_p = project_root / m["zh_path"]
                if not tgt_p.is_file():
                    if args.require_all:
                        reports.append(validate_pair(m["module_id"], src_p, tgt_p, glossary))
                    else:
                        skipped_untranslated += 1
                    continue
                reports.append(validate_pair(m["module_id"], src_p, tgt_p, glossary))

    total_errors = sum(r.error_count for r in reports)
    total_warns = sum(r.warn_count for r in reports)
    passed_mods = sum(1 for r in reports if r.passed and (not args.strict or r.warn_count == 0))
    failed_mods = len(reports) - passed_mods

    if args.as_json:
        out = {
            "checked_modules": len(reports),
            "skipped_untranslated": skipped_untranslated,
            "passed_modules": passed_mods,
            "failed_modules": failed_mods,
            "total_errors": total_errors,
            "total_warnings": total_warns,
            "glossary_entries_loaded": len(glossary),
            "reports": [r.to_dict() for r in reports],
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(
            f"=== VALIDATION SUMMARY ===\n"
            f"  checked: {len(reports)} (passed: {passed_mods}, failed: {failed_mods}, skipped_untranslated: {skipped_untranslated})\n"
            f"  errors: {total_errors}, warnings: {total_warns} | glossary_terms: {len(glossary)}"
        )
        for r in reports:
            status = "PASS" if (r.passed and (not args.strict or r.warn_count == 0)) else "FAIL"
            print(f"\n[{status}] {r.module_id} (errors={r.error_count}, warnings={r.warn_count})")
            for iss in r.issues:
                det = f" :: {iss.detail}" if iss.detail else ""
                print(f"  - [{iss.severity}][{iss.check}] {iss.message}{det}")

    if total_errors > 0 or (args.strict and total_warns > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
