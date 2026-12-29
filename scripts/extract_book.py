#!/usr/bin/env python3
"""Extract OpenStax Principles of Economics 3e CNXML modules to clean Markdown + KaTeX + HTML tables.

Parses:
  upstream/collections/principles-economics-3e.collection.xml
  upstream/modules/<module_id>/index.cnxml (all 182 modules)

Writes:
  source_en/00_preface/00_m64268.md
  source_en/ch{NN}/{MM}_{module_id}.md (ch01..ch34)
  source_en/appendices/app{A..E}_{module_id}.md
  progress/manifest.json
"""
from __future__ import annotations

import hashlib
import html as html_lib
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


NS_COLL = "http://cnx.rice.edu/collxml"
NS_MD = "http://cnx.rice.edu/mdml"
NS_CNX = "http://cnx.rice.edu/cnxml"
NS_MATH = "http://www.w3.org/1998/Math/MathML"

COL_NS = {"col": NS_COLL, "md": NS_MD}

# Unicode / LaTeX operator replacements for MathML
MATH_OP_MAP = {
    "\u2013": "-",       # en dash
    "\u2014": "-",       # em dash
    "\u2212": "-",       # minus sign
    "\u00d7": r"\times", # multiplication sign
    "\u00f7": r"\div",   # division sign
    "\u2264": r"\le",
    "\u2265": r"\ge",
    "\u2260": r"\ne",
    "\u2248": r"\approx",
    "\u00b1": r"\pm",
    "\u221e": r"\infty",
    "\u00b7": r"\cdot",
    "\u22c5": r"\cdot",
    "\u0394": r"\Delta",
    "\u03c0": r"\pi",
    "\u2192": r"\to",
    "\u2190": r"\leftarrow",
    "\u2194": r"\leftrightarrow",
    "\u21d2": r"\Rightarrow",
}

SPECIAL_SECTION_CLASSES = {
    "summary",
    "self-check-questions",
    "review-questions",
    "critical-thinking",
    "problems",
    "references",
    "sr-contrib-auth",
    "contrib-auth",
}


def local_tag(tag: str) -> str:
    return tag.split("}", 1)[1] if "}" in tag else tag


def tag_ns(tag: str) -> str:
    if tag.startswith("{") and "}" in tag:
        return tag[1:].split("}", 1)[0]
    return ""


def normalize_ws(text: str) -> str:
    if not text:
        return ""
    text = text.replace("\u00a0", " ").replace("\u2009", " ")
    return re.sub(r"\s+", " ", text)


def normalize_term_key(text: str) -> str:
    return normalize_ws(text).strip().lower()


def yaml_quote(value: str) -> str:
    escaped = (
        value.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", " ")
        .replace("\r", " ")
    )
    return f'"{escaped}"'


def escape_html_attr(value: str) -> str:
    return html_lib.escape(normalize_ws(value).strip(), quote=True)


def escape_html_text(value: str) -> str:
    return html_lib.escape(value, quote=False)


# ---------------------------------------------------------------------------
# MathML -> KaTeX-compatible LaTeX converter
# ---------------------------------------------------------------------------

def _clean_math_spaces(s: str) -> str:
    return s.replace("\u00a0", " ").replace("\u2009", " ")


def _escape_latex_text(s: str) -> str:
    """Escape plain text for KaTeX \\text{...}."""
    s = _clean_math_spaces(s)
    s = re.sub(r"\s+", " ", s).strip()
    if not s:
        return ""
    # Replace en-dash / unicode minus with ASCII hyphen-minus
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
    out: List[str] = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash ")
        elif ch == "$":
            out.append(r"\$")
        elif ch == "%":
            out.append(r"\%")
        elif ch == "&":
            out.append(r"\&")
        elif ch == "#":
            out.append(r"\#")
        elif ch == "_":
            out.append(r"\_")
        elif ch == "{":
            out.append(r"\{")
        elif ch == "}":
            out.append(r"\}")
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        else:
            out.append(ch)
    return "".join(out)


def _convert_math_token_chars(s: str) -> str:
    """Convert raw text inside <m:mn>, <m:mo>, <m:mi> to safe KaTeX tokens."""
    s = _clean_math_spaces(s)
    s = re.sub(r"\s+", " ", s).strip()
    if not s:
        return ""
    # Replace unicode math symbols carefully
    parts: List[str] = []
    for ch in s:
        if ch in MATH_OP_MAP:
            rep = MATH_OP_MAP[ch]
            if rep.startswith("\\"):
                parts.append(f" {rep} ")
            else:
                parts.append(rep)
        elif ch == "$":
            parts.append(r"\$")
        elif ch == "%":
            parts.append(r"\%")
        elif ch == "&":
            parts.append(r"\&")
        elif ch == "#":
            parts.append(r"\#")
        elif ch == "_":
            parts.append(r"\_")
        elif ch == "{":
            parts.append(r"\{")
        elif ch == "}":
            parts.append(r"\}")
        else:
            parts.append(ch)
    res = "".join(parts)
    res = re.sub(r" {2,}", " ", res).strip()
    return res


def _is_pure_math_op(s: str) -> Optional[str]:
    """If an <m:mtext> contains only a pure operator like ' = ' or ' × ', return LaTeX op."""
    cleaned = re.sub(r"\s+", " ", _clean_math_spaces(s)).strip()
    if not cleaned:
        return ""
    if cleaned in ("=", "+", "-", "<", ">", ":", ",", ";"):
        return cleaned
    if cleaned in MATH_OP_MAP:
        return MATH_OP_MAP[cleaned]
    if cleaned in ("=", "+ ", "- ", "–", "−"):
        return _convert_math_token_chars(cleaned)
    return None


def _needs_braces(token: str) -> bool:
    t = token.strip()
    if not t:
        return True
    if len(t) == 1 and t.isalnum():
        return False
    return True


def _colalign_char(word: str) -> str:
    w = word.strip().lower()
    if w.startswith("r"):
        return "r"
    if w.startswith("c"):
        return "c"
    return "l"


def mathml_to_latex(elem: ET.Element) -> str:
    """Recursively convert a MathML element tree into clean KaTeX-compatible LaTeX."""
    tag = local_tag(elem.tag)

    if tag in ("math", "mrow", "mstyle", "mpadded", "mphantom"):
        parts: List[str] = []
        if elem.text and elem.text.strip():
            parts.append(_convert_math_token_chars(elem.text))
        for ch in elem:
            c = mathml_to_latex(ch)
            if c:
                parts.append(c)
            if ch.tail and ch.tail.strip():
                parts.append(_convert_math_token_chars(ch.tail))
        return _join_math_parts(parts)

    if tag == "mtext":
        raw = "".join(elem.itertext())
        op = _is_pure_math_op(raw)
        if op is not None:
            return op
        esc = _escape_latex_text(raw)
        if not esc:
            return ""
        # Handle inline × or ÷ cleanly inside \text{...}
        esc = esc.replace("\u00d7", r"} \times \text{").replace("\u00f7", r"} \div \text{")
        # Clean empty \text{} segments if × was at start/end
        res = r"\text{" + esc + "}"
        res = re.sub(r"\\text\{\s*\}", "", res).strip()
        return res

    if tag == "mn":
        return _convert_math_token_chars("".join(elem.itertext()))

    if tag == "mi":
        raw = re.sub(r"\s+", " ", _clean_math_spaces("".join(elem.itertext()))).strip()
        if not raw:
            return ""
        if raw in MATH_OP_MAP:
            return MATH_OP_MAP[raw]
        conv = _convert_math_token_chars(raw)
        if len(raw) > 1 and raw.isalpha():
            return r"\mathrm{" + conv + "}"
        return conv

    if tag == "mo":
        raw = re.sub(r"\s+", " ", _clean_math_spaces("".join(elem.itertext()))).strip()
        if not raw:
            return ""
        return _convert_math_token_chars(raw)

    if tag == "mspace":
        if elem.attrib.get("linebreak") == "newline":
            return r" \\ "
        w = elem.attrib.get("width", "")
        if w:
            return r"\,"
        return ""

    if tag == "mfrac":
        children = list(elem)
        num = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        den = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        return rf"\frac{{{num}}}{{{den}}}"

    if tag == "msqrt":
        inner = _join_math_parts([mathml_to_latex(c) for c in elem if mathml_to_latex(c)])
        return rf"\sqrt{{{inner}}}"

    if tag == "mroot":
        children = list(elem)
        base = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        idx = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        return rf"\sqrt[{idx}]{{{base}}}"

    if tag == "msub":
        children = list(elem)
        base = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        sub = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        if not base:
            return f"_{{{sub}}}"
        base_str = f"{{{base}}}" if _needs_braces(base) and not base.startswith("\\text{") else base
        return f"{base_str}_{{{sub}}}"

    if tag == "msup":
        children = list(elem)
        base = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        sup = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        if not base:
            return f"^{{{sup}}}"
        # Wrap complex bases like (1 + .07) or \text{...} cleanly
        if base.startswith("(") and base.endswith(")"):
            return f"{base}^{{{sup}}}"
        base_str = f"{{{base}}}" if _needs_braces(base) else base
        return f"{base_str}^{{{sup}}}"

    if tag == "msubsup":
        children = list(elem)
        base = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        sub = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        sup = mathml_to_latex(children[2]) if len(children) >= 3 else ""
        base_str = f"{{{base}}}" if _needs_braces(base) else base
        return f"{base_str}_{{{sub}}}^{{{sup}}}"

    if tag == "mfenced":
        open_d = elem.attrib.get("open", "(")
        close_d = elem.attrib.get("close", ")")
        seps = elem.attrib.get("separators", ",")
        child_strs = [mathml_to_latex(c) for c in elem]
        child_strs = [c for c in child_strs if c]
        if len(child_strs) > 1 and seps:
            sep_ch = seps[0]
            body = f"{sep_ch} ".join(child_strs)
        else:
            body = " ".join(child_strs)
        # Escape brace delimiters if any
        od = r"\{" if open_d == "{" else (r"\}" if open_d == "}" else open_d)
        cd = r"\}" if close_d == "}" else (r"\{" if close_d == "{" else close_d)
        if not od:
            od = "."
        if not cd:
            cd = "."
        return rf"\left{od}{body}\right{cd}"

    if tag == "munder":
        children = list(elem)
        base = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        under_raw = "".join(children[1].itertext()).strip() if len(children) >= 2 else ""
        # OpenStax accounting underline: <m:munder><m:mtext>+$35,000</m:mtext><m:mtext>____________</m:mtext></m:munder>
        if under_raw and set(under_raw) <= {"_", "-", "\u2013", "\u2014", "\u2212"}:
            return rf"\underline{{{base}}}"
        under = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        return rf"\underset{{{under}}}{{{base}}}"

    if tag == "mover":
        children = list(elem)
        base = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        over_raw = "".join(children[1].itertext()).strip() if len(children) >= 2 else ""
        if over_raw in ("-", "\u2212", "\u2013", "\u00af", "_"):
            if len(base) == 1 and base.isalnum():
                return rf"\bar{{{base}}}"
            return rf"\overline{{{base}}}"
        over = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        return rf"\overset{{{over}}}{{{base}}}"

    if tag == "munderover":
        children = list(elem)
        base = mathml_to_latex(children[0]) if len(children) >= 1 else ""
        under = mathml_to_latex(children[1]) if len(children) >= 2 else ""
        over = mathml_to_latex(children[2]) if len(children) >= 3 else ""
        return rf"{base}_{{{under}}}^{{{over}}}"

    if tag == "menclose":
        inner = _join_math_parts([mathml_to_latex(c) for c in elem if mathml_to_latex(c)])
        return rf"\boxed{{{inner}}}"

    if tag == "mtable":
        return _convert_mtable(elem)

    if tag in ("mtr", "mtd"):
        return _join_math_parts([mathml_to_latex(c) for c in elem if mathml_to_latex(c)])

    # Fallback for any unknown MathML tag: convert children or text
    parts = [mathml_to_latex(c) for c in elem]
    parts = [p for p in parts if p]
    if parts:
        return _join_math_parts(parts)
    return _convert_math_token_chars("".join(elem.itertext()))


def _join_math_parts(parts: List[str]) -> str:
    """Join adjacent MathML tokens cleanly without gluing identifiers to commands."""
    clean = [p.strip() for p in parts if p and p.strip()]
    if not clean:
        return ""
    out = clean[0]
    for nxt in clean[1:]:
        # Avoid breaking LaTeX commands like \times followed by 100 or \Delta followed by P
        if (
            out.endswith(("(", "[", "{", "_", "."))
            or nxt.startswith((")", "]", "}", ",", ".", ";", ":", "'", "/"))
        ):
            # Still separate if out ends with backslash-word and nxt starts with alpha
            if re.search(r"\\[A-Za-z]+$", out) and nxt and nxt[0].isalpha():
                out += " " + nxt
            else:
                out += nxt
        else:
            out += " " + nxt
    return out.strip()


def _convert_mtable(elem: ET.Element) -> str:
    raw_rows: List[List[str]] = []
    for tr in elem:
        if local_tag(tr.tag) != "mtr":
            continue
        cells: List[str] = []
        for td in tr:
            if local_tag(td.tag) != "mtd":
                continue
            cell_str = mathml_to_latex(td).strip()
            # Treat standalone \, (from empty <m:mspace/>) as empty cell
            if cell_str == r"\,":
                cell_str = ""
            cells.append(cell_str)
        if any(c for c in cells):
            raw_rows.append(cells)

    if not raw_rows:
        return ""

    max_cols = max(len(r) for r in raw_rows)
    if max_cols == 0:
        return ""

    # Pad rows to uniform width
    rows = [r + [""] * (max_cols - len(r)) for r in raw_rows]

    # Drop trailing all-empty columns
    while max_cols > 1 and all(not r[-1] for r in rows):
        rows = [r[:-1] for r in rows]
        max_cols -= 1

    # Single cell table -> unwrap directly!
    if len(rows) == 1 and max_cols == 1:
        return rows[0][0]

    # Single column table
    if max_cols == 1:
        cells = [r[0] for r in rows]
        # If inner cells already have environments, wrap in gathered
        if any(r"\begin{" in c for c in cells):
            body = " \\\\\n".join(cells)
            return "\\begin{gathered}\n" + body + "\n\\end{gathered}"
        colalign = elem.attrib.get("columnalign", "left").strip()
        align_c = _colalign_char(colalign.split()[0]) if colalign else "l"
        body = " \\\\\n".join(cells)
        return f"\\begin{{array}}{{{align_c}}}\n{body}\n\\end{{array}}"

    # 3-column aligned equation pattern (most common in OpenStax Economics: LHS | = | RHS)
    rel_ops = {"=", r"\approx", "<", ">", r"\le", r"\ge", r"\ne", r"\Rightarrow", ""}
    colalign_attr = elem.attrib.get("columnalign", "").strip().lower()
    if (
        max_cols == 3
        and all(r[1] in rel_ops for r in rows)
        and not any(r"\begin{aligned}" in c for r in rows for c in r)
        and ("right center" in colalign_attr or colalign_attr in ("", "left", "center center left", "left center left"))
    ):
        lines: List[str] = []
        for c0, c1, c2 in rows:
            if c1 == "=":
                lhs = f"{c0} " if c0 else ""
                rhs = f" {c2}" if c2 else ""
                lines.append(f"{lhs}&={rhs}".rstrip())
            elif c1:
                lhs = f"{c0} " if c0 else ""
                rhs = f" {c2}" if c2 else ""
                lines.append(f"{lhs}&{c1}{rhs}".rstrip())
            else:
                lhs = f"{c0} " if c0 else ""
                rhs = f" {c2}" if c2 else ""
                lines.append(f"{lhs}&{rhs}".rstrip())
        return "\\begin{aligned}\n" + " \\\\\n".join(lines) + "\n\\end{aligned}"

    # General N-column array
    align_words = colalign_attr.split() if colalign_attr else ["l"]
    spec_chars: List[str] = []
    for i in range(max_cols):
        w = align_words[i] if i < len(align_words) else align_words[-1]
        spec_chars.append(_colalign_char(w))
    spec = "".join(spec_chars)
    lines = [" & ".join(r) for r in rows]
    return f"\\begin{{array}}{{{spec}}}\n" + " \\\\\n".join(lines) + "\n\\end{array}"


def validate_latex(tex: str) -> List[str]:
    """Quick deterministic syntax sanity checks on converted KaTeX LaTeX."""
    errs: List[str] = []
    if re.search(r"</?(?:m:|math|mrow|mfrac|mtable|mtext|mn|mo|mi)\b", tex):
        errs.append("leaked MathML tag")
    # Check unescaped $ or %
    i = 0
    n = len(tex)
    depth = 0
    while i < n:
        ch = tex[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "$":
            errs.append("unescaped $")
        elif ch == "%":
            errs.append("unescaped %")
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                errs.append("extra }")
                depth = 0
        i += 1
    if depth != 0:
        errs.append(f"unbalanced braces (depth={depth})")
    begins = re.findall(r"\\begin\{([^}]+)\}", tex)
    ends = re.findall(r"\\end\{([^}]+)\}", tex)
    if begins != list(reversed(ends)) and sorted(begins) != sorted(ends):
        errs.append(f"mismatched begin/end: {begins} vs {ends}")
    lefts = len(re.findall(r"\\left(?![A-Za-z])", tex))
    rights = len(re.findall(r"\\right(?![A-Za-z])", tex))
    if lefts != rights:
        errs.append(f"mismatched \\left ({lefts}) vs \\right ({rights})")
    return errs


# ---------------------------------------------------------------------------
# Collection & Global Numbering Pass
# ---------------------------------------------------------------------------

def parse_collection(upstream_dir: Path) -> List[Dict[str, Any]]:
    coll_path = upstream_dir / "collections" / "principles-economics-3e.collection.xml"
    tree = ET.parse(coll_path)
    root = tree.getroot()
    content = root.find("col:content", COL_NS)
    if content is None:
        raise RuntimeError("Missing <col:content> in collection XML")

    modules: List[Dict[str, Any]] = []
    chapter_num = 0
    appendix_idx = 0
    seen_chapters = False

    for child in content:
        tag = local_tag(child.tag)
        if tag == "module":
            mod_id = child.attrib["document"]
            if not seen_chapters:
                # Preface
                modules.append({
                    "module_id": mod_id,
                    "part": "front",
                    "chapter_num": 0,
                    "chapter_slug": "00_preface",
                    "chapter_title_en": "Preface",
                    "section_num": "0",
                    "source_path": f"source_en/00_preface/00_{mod_id}.md",
                    "zh_path": f"translated_zh/00_preface/00_{mod_id}.md",
                })
            else:
                # Appendix A..E
                letter = "ABCDE"[appendix_idx]
                cnum = 101 + appendix_idx
                appendix_idx += 1
                modules.append({
                    "module_id": mod_id,
                    "part": "appendix",
                    "chapter_num": cnum,
                    "chapter_slug": f"app{letter}",
                    "chapter_title_en": f"Appendix {letter}",
                    "section_num": f"App {letter}",
                    "source_path": f"source_en/appendices/app{letter}_{mod_id}.md",
                    "zh_path": f"translated_zh/appendices/app{letter}_{mod_id}.md",
                })
        elif tag == "subcollection":
            seen_chapters = True
            chapter_num += 1
            ch_title_el = child.find("md:title", COL_NS)
            ch_title = normalize_ws(ch_title_el.text or "").strip() if ch_title_el is not None else f"Chapter {chapter_num}"
            part = "micro" if chapter_num <= 18 else "macro"
            sub_content = child.find("col:content", COL_NS)
            sub_mods = sub_content.findall("col:module", COL_NS) if sub_content is not None else []
            for idx, m_el in enumerate(sub_mods):
                mod_id = m_el.attrib["document"]
                mm = f"{idx + 1:02d}"
                sec_num = f"{chapter_num}.{idx}"
                modules.append({
                    "module_id": mod_id,
                    "part": part,
                    "chapter_num": chapter_num,
                    "chapter_slug": f"ch{chapter_num:02d}",
                    "chapter_title_en": ch_title,
                    "section_num": sec_num,
                    "source_path": f"source_en/ch{chapter_num:02d}/{mm}_{mod_id}.md",
                    "zh_path": f"translated_zh/ch{chapter_num:02d}/{mm}_{mod_id}.md",
                })

    return modules


def build_global_index(
    upstream_dir: Path, modules: List[Dict[str, Any]]
) -> Tuple[Dict[Tuple[str, str], str], Dict[Tuple[str, str], int], Dict[str, str], set]:
    """Pass 1: compute exact Figure/Table/Exercise numbering and collect all referenced target IDs."""
    id_labels: Dict[Tuple[str, str], str] = {}
    exercise_nums: Dict[Tuple[str, str], int] = {}
    module_titles: Dict[str, str] = {}
    linked_ids: set = set()

    fig_counters: Dict[int, int] = defaultdict(int)
    tab_counters: Dict[int, int] = defaultdict(int)
    ex_counters: Dict[int, int] = defaultdict(int)

    for info in modules:
        mod_id = info["module_id"]
        ch_num = info["chapter_num"]
        cnxml_path = upstream_dir / "modules" / mod_id / "index.cnxml"
        root = ET.parse(cnxml_path).getroot()

        title_el = root.find(f"{{{NS_CNX}}}title")
        mod_title = normalize_ws("".join(title_el.itertext())).strip() if title_el is not None else mod_id
        module_titles[mod_id] = mod_title

        for el in root.iter():
            tag = local_tag(el.tag)
            if tag_ns(el.tag) != NS_CNX:
                continue
            eid = el.attrib.get("id", "")
            cls = normalize_ws(el.attrib.get("class", "")).strip().lower()

            if tag == "link":
                tid = el.attrib.get("target-id", "").strip()
                doc = el.attrib.get("document", "").strip()
                if tid:
                    linked_ids.add((doc if doc else mod_id, tid))
            elif tag == "figure":
                if cls != "unnumbered":
                    fig_counters[ch_num] += 1
                    n = fig_counters[ch_num]
                    if ch_num == 0:
                        label = f"Figure P.{n}"
                    elif 1 <= ch_num <= 34:
                        label = f"Figure {ch_num}.{n}"
                    else:
                        letter = "ABCDE"[ch_num - 101]
                        label = f"Figure {letter}{n}"
                    if eid:
                        id_labels[(mod_id, eid)] = label
            elif tag == "table":
                if cls != "unnumbered":
                    tab_counters[ch_num] += 1
                    n = tab_counters[ch_num]
                    if ch_num == 0:
                        label = f"Table P.{n}"
                    elif 1 <= ch_num <= 34:
                        label = f"Table {ch_num}.{n}"
                    else:
                        letter = "ABCDE"[ch_num - 101]
                        label = f"Table {letter}{n}"
                    if eid:
                        id_labels[(mod_id, eid)] = label
            elif tag == "exercise":
                ex_counters[ch_num] += 1
                n = ex_counters[ch_num]
                if eid:
                    exercise_nums[(mod_id, eid)] = n
                    id_labels[(mod_id, eid)] = f"Exercise {n}"

    return id_labels, exercise_nums, module_titles, linked_ids


# ---------------------------------------------------------------------------
# CNXML -> Markdown / HTML Module Converter
# ---------------------------------------------------------------------------

class ModuleConverter:
    def __init__(
        self,
        mod_info: Dict[str, Any],
        cnxml_path: Path,
        id_labels: Dict[Tuple[str, str], str],
        exercise_nums: Dict[Tuple[str, str], int],
        module_titles: Dict[str, str],
        linked_ids: set,
    ):
        self.mod_info = mod_info
        self.mod_id = mod_info["module_id"]
        self.cnxml_path = cnxml_path
        self.id_labels = id_labels
        self.exercise_nums = exercise_nums
        self.module_titles = module_titles
        self.linked_ids = linked_ids

        # Stats
        self.figures: List[str] = []
        self.term_count = 0
        self.glossary_count = 0
        self.table_count = 0
        self.equation_count = 0
        self.inline_math_count = 0
        self.exercise_count = 0
        self.solution_count = 0
        self.callout_count = 0
        self.footnotes: List[Tuple[str, int, str]] = []  # (id, num, html_body)
        self.latex_errors: List[str] = []

    def convert(self) -> Tuple[str, Dict[str, Any]]:
        raw_bytes = self.cnxml_path.read_bytes()
        sha256 = hashlib.sha256(raw_bytes).hexdigest()
        root = ET.fromstring(raw_bytes)

        # Metadata
        title_el = root.find(f"{{{NS_CNX}}}title")
        title_en = normalize_ws("".join(title_el.itertext())).strip() if title_el is not None else self.mod_id
        meta_el = root.find(f"{{{NS_CNX}}}metadata")
        uuid_str = ""
        abstract_el = None
        if meta_el is not None:
            uuid_el = meta_el.find(f"{{{NS_MD}}}uuid")
            if uuid_el is not None and uuid_el.text:
                uuid_str = uuid_el.text.strip()
            abstract_el = meta_el.find(f"{{{NS_MD}}}abstract")

        # YAML Frontmatter
        fm_lines = [
            "---",
            f"module_id: {yaml_quote(self.mod_id)}",
            f"part: {yaml_quote(self.mod_info['part'])}",
            f"chapter_num: {self.mod_info['chapter_num']}",
            f"chapter_slug: {yaml_quote(self.mod_info['chapter_slug'])}",
            f"section_num: {yaml_quote(self.mod_info['section_num'])}",
            f"title_en: {yaml_quote(title_en)}",
            'title_zh: ""',
            f"uuid: {yaml_quote(uuid_str)}",
            f"source_sha256: {yaml_quote(sha256)}",
            'lang: "en"',
            "---",
        ]

        blocks: List[str] = ["\n".join(fm_lines), f"# {title_en}"]

        # Abstract -> :::learning-objectives
        if abstract_el is not None:
            abs_md = self._render_abstract(abstract_el)
            if abs_md:
                self.callout_count += 1
                blocks.append(f":::learning-objectives\n{abs_md}\n:::")

        # Main <content>
        content_el = root.find(f"{{{NS_CNX}}}content")
        if content_el is not None:
            content_blocks = self._render_block_children(content_el, heading_level=2)
            blocks.extend(content_blocks)

        # Footnotes (if any)
        if self.footnotes:
            fn_lines = ["## Footnotes {#footnotes}", ""]
            for fn_id, fn_num, fn_html in self.footnotes:
                fn_lines.append(f'<p id="{escape_html_attr(fn_id)}"><sup>[{fn_num}]</sup> {fn_html}</p>')
            blocks.append("\n".join(fn_lines))

        # Glossary
        glossary_el = root.find(f"{{{NS_CNX}}}glossary")
        if glossary_el is not None:
            gloss_md = self._render_glossary(glossary_el)
            if gloss_md:
                blocks.append(gloss_md)

        md_text = "\n\n".join(b.strip() for b in blocks if b and b.strip()) + "\n"

        manifest_entry = {
            "module_id": self.mod_id,
            "part": self.mod_info["part"],
            "chapter_num": self.mod_info["chapter_num"],
            "chapter_slug": self.mod_info["chapter_slug"],
            "section_num": self.mod_info["section_num"],
            "title_en": title_en,
            "source_path": self.mod_info["source_path"],
            "zh_path": self.mod_info["zh_path"],
            "cnxml_bytes": len(raw_bytes),
            "figures": list(self.figures),
            "term_count": self.term_count,
            "glossary_count": self.glossary_count,
            "table_count": self.table_count,
            "equation_count": self.equation_count,
            "inline_math_count": self.inline_math_count,
            "exercise_count": self.exercise_count,
            "solution_count": self.solution_count,
            "callout_count": self.callout_count,
            "status": "extracted",
        }
        return md_text, manifest_entry

    # --- Block rendering ---

    def _render_abstract(self, abstract_el: ET.Element) -> str:
        parts: List[str] = []
        lead = normalize_ws(abstract_el.text or "").strip()
        if lead:
            parts.append(lead)
        for ch in abstract_el:
            tag = local_tag(ch.tag)
            if tag == "para":
                p = self._render_para(ch, heading_level=3)
                if p:
                    parts.append(p)
            elif tag == "list":
                l = self._render_list(ch)
                if l:
                    parts.append(l)
            else:
                b = self._render_block(ch, heading_level=3)
                if b:
                    parts.append(b)
            tail = normalize_ws(ch.tail or "").strip()
            if tail:
                parts.append(tail)
        return "\n\n".join(p for p in parts if p)

    def _render_block_children(self, parent: ET.Element, heading_level: int) -> List[str]:
        blocks: List[str] = []
        if parent.text and parent.text.strip():
            blocks.append(normalize_ws(parent.text).strip())
        for ch in parent:
            rendered = self._render_block(ch, heading_level=heading_level)
            if rendered:
                blocks.append(rendered)
            if ch.tail and ch.tail.strip():
                blocks.append(normalize_ws(ch.tail).strip())
        return blocks

    def _render_block(self, el: ET.Element, heading_level: int) -> str:
        tag = local_tag(el.tag)
        ns = tag_ns(el.tag)

        if ns == NS_MATH and tag == "math":
            return self._render_display_math(el, eq_id="")

        if tag == "title":
            # Handled by parent container
            return ""
        if tag == "para":
            return self._render_para(el, heading_level=heading_level)
        if tag == "section":
            return self._render_section(el, heading_level=heading_level)
        if tag == "note":
            return self._render_note(el, heading_level=heading_level)
        if tag == "figure":
            return self._render_figure(el)
        if tag == "media":
            return self._render_standalone_media(el)
        if tag == "table":
            return self._render_table(el)
        if tag == "equation":
            return self._render_equation(el)
        if tag == "list":
            return self._render_list(el)
        if tag == "quote":
            return self._render_quote(el, heading_level=heading_level)
        if tag == "exercise":
            return self._render_exercise(el, heading_level=heading_level)
        if tag == "problem":
            return "\n\n".join(self._render_block_children(el, heading_level=heading_level))
        if tag == "solution":
            return self._render_solution(el, heading_level=heading_level)
        if tag == "newline":
            return "<br />"
        if tag == "label":
            return ""

        # Fallback: render inline
        return self._render_inline_element(el, html_mode=False)

    def _render_section(self, el: ET.Element, heading_level: int) -> str:
        sec_id = el.attrib.get("id", "").strip()
        cls = normalize_ws(el.attrib.get("class", "")).strip().lower()
        lvl = min(heading_level, 6)
        hashes = "#" * lvl

        title_el = el.find(f"{{{NS_CNX}}}title")
        title_txt = ""
        if title_el is not None:
            title_txt = self._render_inline_children(title_el, html_mode=False).strip()

        parts: List[str] = []
        if title_txt:
            id_suffix = f" {{#{sec_id}}}" if sec_id else ""
            parts.append(f"{hashes} {title_txt}{id_suffix}")
        elif sec_id:
            parts.append(f"{{#{sec_id}}}")

        for ch in el:
            if local_tag(ch.tag) == "title":
                continue
            rendered = self._render_block(ch, heading_level=lvl + 1)
            if rendered:
                parts.append(rendered)
            if ch.tail and ch.tail.strip():
                parts.append(normalize_ws(ch.tail).strip())

        body = "\n\n".join(p for p in parts if p)
        if cls in SPECIAL_SECTION_CLASSES:
            return f'<section class="{escape_html_attr(cls)}">\n\n{body}\n\n</section>'
        return body

    def _render_note(self, el: ET.Element, heading_level: int) -> str:
        cls = normalize_ws(el.attrib.get("class", "")).strip().lower()
        if "bringhome" in cls:
            ctype = "bring-it-home"
        elif "clearup" in cls:
            ctype = "clear-it-up"
        elif "workout" in cls:
            ctype = "work-it-out"
        elif "linkup" in cls:
            ctype = "link-it-up"
        elif "chapter-objectives" in cls:
            ctype = "learning-objectives"
        else:
            ctype = "note"

        self.callout_count += 1
        title_el = el.find(f"{{{NS_CNX}}}title")
        title_txt = ""
        if title_el is not None:
            title_txt = self._render_inline_children(title_el, html_mode=False).strip()
            # Avoid brackets inside [Title] breaking FENCE_OPEN_RE
            title_txt = title_txt.replace("[", "(").replace("]", ")")

        header = f":::{ctype}[{title_txt}]" if title_txt else f":::{ctype}"

        inner_parts: List[str] = []
        if el.text and el.text.strip():
            inner_parts.append(normalize_ws(el.text).strip())
        for ch in el:
            if local_tag(ch.tag) == "title":
                continue
            rendered = self._render_block(ch, heading_level=min(heading_level + 1, 6))
            if rendered:
                inner_parts.append(rendered)
            if ch.tail and ch.tail.strip():
                inner_parts.append(normalize_ws(ch.tail).strip())

        inner = "\n\n".join(p for p in inner_parts if p)
        note_id = el.attrib.get("id", "").strip()
        prefix = f"{{#{note_id}}}\n\n" if (note_id and (self.mod_id, note_id) in self.linked_ids) else ""
        return f"{prefix}{header}\n{inner}\n:::"

    def _render_para(self, el: ET.Element, heading_level: int) -> str:
        """Render <para>, cleanly splitting out any nested block elements if present."""
        para_id = el.attrib.get("id", "").strip()
        anchor_prefix = f"{{#{para_id}}}\n\n" if (para_id and (self.mod_id, para_id) in self.linked_ids) else ""
        block_tags = {"figure", "table", "list", "equation", "note", "quote", "section", "media"}
        has_block = any(local_tag(c.tag) in block_tags for c in el)
        if not has_block:
            txt = self._render_inline_children(el, html_mode=False).strip()
            return f"{anchor_prefix}{txt}" if txt else ""

        out_blocks: List[str] = []
        inline_buf: List[str] = []

        def flush_inline() -> None:
            txt = "".join(inline_buf).strip()
            txt = re.sub(r"[ \t]{2,}", " ", txt)
            if txt:
                out_blocks.append(txt)
            inline_buf.clear()

        if el.text:
            inline_buf.append(normalize_ws(el.text))
        for ch in el:
            if local_tag(ch.tag) in block_tags:
                flush_inline()
                b = self._render_block(ch, heading_level=heading_level)
                if b:
                    out_blocks.append(b)
            else:
                inline_buf.append(self._render_inline_element(ch, html_mode=False))
            if ch.tail:
                inline_buf.append(normalize_ws(ch.tail))
        flush_inline()
        joined = "\n\n".join(out_blocks)
        return f"{anchor_prefix}{joined}" if joined else ""

    def _render_figure(self, el: ET.Element) -> str:
        fig_id = el.attrib.get("id", "").strip()
        cls = normalize_ws(el.attrib.get("class", "")).strip().lower()
        fig_label = self.id_labels.get((self.mod_id, fig_id), "")

        media_el = el.find(f"{{{NS_CNX}}}media")
        alt_text = ""
        img_filename = ""
        if media_el is not None:
            alt_text = normalize_ws(media_el.attrib.get("alt", "")).strip()
            img_el = media_el.find(f"{{{NS_CNX}}}image")
            if img_el is not None:
                src = img_el.attrib.get("src", "").strip()
                img_filename = os.path.basename(src)
                if img_filename:
                    self.figures.append(img_filename)

        title_el = el.find(f"{{{NS_CNX}}}title")
        title_html = self._render_inline_children(title_el, html_mode=True).strip() if title_el is not None else ""

        cap_el = el.find(f"{{{NS_CNX}}}caption")
        cap_html = self._render_inline_children(cap_el, html_mode=True).strip() if cap_el is not None else ""

        attrs = []
        if fig_id:
            attrs.append(f'id="{escape_html_attr(fig_id)}"')
        if cls:
            attrs.append(f'class="{escape_html_attr(cls)}"')
        attr_str = (" " + " ".join(attrs)) if attrs else ""

        img_html = ""
        if img_filename:
            img_html = f'<img src="../../media/{escape_html_attr(img_filename)}" alt="{escape_html_attr(alt_text)}" />'

        cap_parts: List[str] = []
        if fig_label and title_html:
            cap_parts.append(f"<strong>{escape_html_text(fig_label)} {title_html}</strong>")
        elif fig_label:
            cap_parts.append(f"<strong>{escape_html_text(fig_label)}</strong>")
        elif title_html:
            cap_parts.append(f"<strong>{title_html}</strong>")

        if cap_html:
            cap_parts.append(cap_html)

        figcaption = f"<figcaption>{' '.join(cap_parts)}</figcaption>" if cap_parts else ""
        return f"<figure{attr_str}>{img_html}{figcaption}</figure>"

    def _render_standalone_media(self, el: ET.Element) -> str:
        """Render standalone <media> elements (the 11 FRED interactive <iframe> graphs)."""
        media_id = el.attrib.get("id", "").strip()
        alt_text = normalize_ws(el.attrib.get("alt", "")).strip()
        iframe_el = el.find(f"{{{NS_CNX}}}iframe")
        if iframe_el is not None:
            src = iframe_el.attrib.get("src", "").strip()
            w = iframe_el.attrib.get("width", "660").strip()
            h = iframe_el.attrib.get("height", "371").strip()
            id_attr = f' id="{escape_html_attr(media_id)}"' if media_id else ""
            cap_parts = []
            if alt_text:
                cap_parts.append(escape_html_text(alt_text))
            if src:
                cap_parts.append(f'(<a href="{escape_html_attr(src)}">FRED Interactive Graph</a>)')
            cap = f"<figcaption>{' '.join(cap_parts)}</figcaption>" if cap_parts else ""
            return (
                f'<figure{id_attr} class="interactive-embed">'
                f'<iframe src="{escape_html_attr(src)}" width="{escape_html_attr(w)}" '
                f'height="{escape_html_attr(h)}" title="{escape_html_attr(alt_text or "Interactive Graph")}" '
                f'loading="lazy"></iframe>{cap}</figure>'
            )
        img_el = el.find(f"{{{NS_CNX}}}image")
        if img_el is not None:
            fname = os.path.basename(img_el.attrib.get("src", "").strip())
            if fname:
                self.figures.append(fname)
                id_attr = f' id="{escape_html_attr(media_id)}"' if media_id else ""
                return f'<figure{id_attr}><img src="../../media/{escape_html_attr(fname)}" alt="{escape_html_attr(alt_text)}" /></figure>'
        return ""

    def _render_table(self, el: ET.Element) -> str:
        self.table_count += 1
        tab_id = el.attrib.get("id", "").strip()
        cls = normalize_ws(el.attrib.get("class", "")).strip().lower()
        tab_label = self.id_labels.get((self.mod_id, tab_id), "")

        attrs = []
        if tab_id:
            attrs.append(f'id="{escape_html_attr(tab_id)}"')
        if cls:
            attrs.append(f'class="{escape_html_attr(cls)}"')
        attr_str = (" " + " ".join(attrs)) if attrs else ""

        lines: List[str] = [f"<table{attr_str}>"]

        # Caption & optional title
        title_el = el.find(f"{{{NS_CNX}}}title")
        title_html = self._render_inline_children(title_el, html_mode=True).strip() if title_el is not None else ""
        cap_el = el.find(f"{{{NS_CNX}}}caption")
        cap_html = self._render_inline_children(cap_el, html_mode=True).strip() if cap_el is not None else ""

        cap_parts: List[str] = []
        if tab_label and title_html:
            cap_parts.append(f"<strong>{escape_html_text(tab_label)} {title_html}</strong>")
        elif tab_label:
            cap_parts.append(f"<strong>{escape_html_text(tab_label)}</strong>")
        elif title_html:
            cap_parts.append(f"<strong>{title_html}</strong>")
        if cap_html:
            cap_parts.append(cap_html)
        if cap_parts:
            lines.append(f"<caption>{' '.join(cap_parts)}</caption>")

        tgroup = el.find(f"{{{NS_CNX}}}tgroup")
        if tgroup is not None:
            col_map: Dict[str, int] = {}
            for idx, cs in enumerate(tgroup.findall(f"{{{NS_CNX}}}colspec"), start=1):
                cname = cs.attrib.get("colname", "")
                cnum_str = cs.attrib.get("colnum", "")
                cnum = int(cnum_str) if cnum_str.isdigit() else idx
                if cname:
                    col_map[cname] = cnum

            thead = tgroup.find(f"{{{NS_CNX}}}thead")
            if thead is not None:
                lines.append("<thead>")
                for row in thead.findall(f"{{{NS_CNX}}}row"):
                    lines.append(self._render_table_row(row, "th", col_map))
                lines.append("</thead>")

            tbody = tgroup.find(f"{{{NS_CNX}}}tbody")
            if tbody is not None:
                lines.append("<tbody>")
                for row in tbody.findall(f"{{{NS_CNX}}}row"):
                    lines.append(self._render_table_row(row, "td", col_map))
                lines.append("</tbody>")

        lines.append("</table>")
        return "\n".join(lines)

    def _render_table_row(self, row: ET.Element, cell_tag: str, col_map: Dict[str, int]) -> str:
        cells: List[str] = []
        for entry in row.findall(f"{{{NS_CNX}}}entry"):
            attrs: List[str] = []
            namest = entry.attrib.get("namest", "")
            nameend = entry.attrib.get("nameend", "")
            if namest and nameend and namest in col_map and nameend in col_map:
                span = col_map[nameend] - col_map[namest] + 1
                if span > 1:
                    attrs.append(f'colspan="{span}"')
            morerows = entry.attrib.get("morerows", "")
            if morerows.isdigit() and int(morerows) > 0:
                attrs.append(f'rowspan="{int(morerows) + 1}"')
            align = entry.attrib.get("align", "").strip().lower()
            if align in ("left", "center", "right", "justify"):
                attrs.append(f'style="text-align: {align};"')
            attr_str = (" " + " ".join(attrs)) if attrs else ""
            inner = self._render_cell_content(entry)
            cells.append(f"<{cell_tag}{attr_str}>{inner}</{cell_tag}>")
        return "<tr>" + "".join(cells) + "</tr>"

    def _render_cell_content(self, entry: ET.Element) -> str:
        # Handle <para>, <list>, or <equation> inside table cells cleanly as inline/block HTML
        has_block = any(local_tag(c.tag) in ("para", "list", "equation") for c in entry)
        if not has_block:
            return self._render_inline_children(entry, html_mode=True).strip()
        parts: List[str] = []
        if entry.text and entry.text.strip():
            parts.append(escape_html_text(normalize_ws(entry.text).strip()))
        for ch in entry:
            tag = local_tag(ch.tag)
            if tag == "para":
                p = self._render_inline_children(ch, html_mode=True).strip()
                if p:
                    parts.append(p)
            elif tag == "list":
                items = [
                    f"<li>{self._render_inline_children(it, html_mode=True).strip()}</li>"
                    for it in ch.findall(f"{{{NS_CNX}}}item")
                ]
                if items:
                    parts.append("<ul>" + "".join(items) + "</ul>")
            elif tag == "equation":
                eq_id = ch.attrib.get("id", "").strip()
                math_el = ch.find(f"{{{NS_MATH}}}math")
                if math_el is not None:
                    latex = mathml_to_latex(math_el).strip()
                    if latex:
                        self.equation_count += 1
                        errs = validate_latex(latex)
                        if errs:
                            self.latex_errors.append(
                                f"{self.mod_id} (cell eq {eq_id}): {', '.join(errs)} :: {latex[:120]}"
                            )
                        id_span = f'<span id="{escape_html_attr(eq_id)}"></span>' if eq_id else ""
                        latex_one = re.sub(r"\s*\n\s*", " ", latex).strip()
                        parts.append(f"{id_span}$${latex_one}$$")
                else:
                    p = self._render_inline_children(ch, html_mode=True).strip()
                    if p:
                        parts.append(p)
            else:
                parts.append(self._render_inline_element(ch, html_mode=True))
            if ch.tail and ch.tail.strip():
                parts.append(escape_html_text(normalize_ws(ch.tail).strip()))
        return "<br />".join(p for p in parts if p)

    def _render_equation(self, el: ET.Element) -> str:
        eq_id = el.attrib.get("id", "").strip()
        math_el = el.find(f"{{{NS_MATH}}}math")
        if math_el is not None:
            return self._render_display_math(math_el, eq_id=eq_id)
        # Rare fallback: equation without <m:math>
        inner = self._render_inline_children(el, html_mode=False).strip()
        if not inner:
            return ""
        self.equation_count += 1
        prefix = f"{{#{eq_id}}}\n\n" if eq_id else ""
        return f"{prefix}$$\n{inner}\n$$"

    def _render_display_math(self, math_el: ET.Element, eq_id: str = "") -> str:
        latex = mathml_to_latex(math_el).strip()
        if not latex:
            return ""
        self.equation_count += 1
        errs = validate_latex(latex)
        if errs:
            self.latex_errors.append(f"{self.mod_id} (display {eq_id}): {', '.join(errs)} :: {latex[:120]}")
        prefix = f"{{#{eq_id}}}\n\n" if eq_id else ""
        return f"{prefix}$$\n{latex}\n$$"

    def _render_inline_math(self, math_el: ET.Element) -> str:
        latex = mathml_to_latex(math_el).strip()
        if not latex:
            return ""
        self.inline_math_count += 1
        errs = validate_latex(latex)
        if errs:
            self.latex_errors.append(f"{self.mod_id} (inline): {', '.join(errs)} :: {latex[:120]}")
        # Collapse newlines inside inline math
        latex_inline = re.sub(r"\s*\n\s*", " ", latex).strip()
        return f"${latex_inline}$"

    def _render_list(self, el: ET.Element, indent: int = 0) -> str:
        ltype = el.attrib.get("list-type", "").strip().lower()
        nstyle = el.attrib.get("number-style", "").strip().lower()
        cls = el.attrib.get("class", "").strip().lower()
        is_ordered = (ltype == "enumerated")
        is_alpha = is_ordered and (nstyle == "lower-alpha" or cls == "lower-alpha")

        lines: List[str] = []
        prefix_pad = "  " * indent
        alpha_letters = "abcdefghijklmnopqrstuvwxyz"

        for idx, item in enumerate(el.findall(f"{{{NS_CNX}}}item")):
            # Handle nested lists and block elements (<figure>, <table>, <equation>, <quote>, <note>) inside <item>
            nested_blocks: List[str] = []
            inline_parts: List[str] = []
            if item.text:
                inline_parts.append(normalize_ws(item.text))
            for ch in item:
                ctag = local_tag(ch.tag)
                if ctag == "list":
                    nested_blocks.append(self._render_list(ch, indent=indent + 1))
                elif ctag in ("figure", "table", "equation", "quote", "note", "media"):
                    blk = self._render_block(ch, heading_level=4)
                    if blk:
                        nested_blocks.append(blk)
                elif ctag == "para":
                    inline_parts.append(self._render_inline_children(ch, html_mode=False))
                else:
                    inline_parts.append(self._render_inline_element(ch, html_mode=False))
                if ch.tail:
                    inline_parts.append(normalize_ws(ch.tail))

            body = re.sub(r"[ \t]{2,}", " ", "".join(inline_parts)).strip()
            if is_alpha:
                letter = alpha_letters[idx] if idx < 26 else str(idx + 1)
                marker = f"{idx + 1}. "
                body = f"**({letter})** {body}" if body else f"**({letter})**"
            elif is_ordered:
                marker = f"{idx + 1}. "
            else:
                marker = "- "
            lines.append(f"{prefix_pad}{marker}{body}")
            for nb in nested_blocks:
                if nb:
                    if nb.startswith(("  ", "- ", "1. ")):
                        lines.append(nb)
                    else:
                        # Keep nested figures/tables/equations cleanly separated inside list item
                        cont_pad = prefix_pad + "   "
                        indented = "\n".join(
                            (cont_pad + ln) if ln.strip() else "" for ln in nb.splitlines()
                        )
                        lines.append("")
                        lines.append(indented)
                        lines.append("")

        return "\n".join(lines)

    def _render_quote(self, el: ET.Element, heading_level: int) -> str:
        inner_blocks = self._render_block_children(el, heading_level=heading_level)
        text = "\n\n".join(b for b in inner_blocks if b)
        quoted_lines = [f"> {line}" if line.strip() else ">" for line in text.splitlines()]
        return "\n".join(quoted_lines)

    def _render_exercise(self, el: ET.Element, heading_level: int) -> str:
        self.exercise_count += 1
        ex_id = el.attrib.get("id", "").strip()
        ex_num = self.exercise_nums.get((self.mod_id, ex_id), self.exercise_count)

        prob_el = el.find(f"{{{NS_CNX}}}problem")
        sol_el = el.find(f"{{{NS_CNX}}}solution")

        parts: List[str] = []
        if prob_el is not None:
            prob_blocks = self._render_block_children(prob_el, heading_level=heading_level)
            if prob_blocks:
                # Prepend bold exercise number to first paragraph if it's plain prose
                first = prob_blocks[0]
                if not first.startswith(("<", "$$", ":::", "#", "-", ">")):
                    prob_blocks[0] = f"**{ex_num}.** {first}"
                else:
                    prob_blocks.insert(0, f"**{ex_num}.**")
            parts.extend(prob_blocks)

        if sol_el is not None:
            sol_md = self._render_solution(sol_el, heading_level=heading_level)
            if sol_md:
                parts.append(sol_md)

        id_attr = f' id="{escape_html_attr(ex_id)}"' if ex_id else ""
        body = "\n\n".join(p for p in parts if p)
        return f'<div class="exercise"{id_attr} data-num="{ex_num}">\n\n{body}\n\n</div>'

    def _render_solution(self, el: ET.Element, heading_level: int) -> str:
        self.solution_count += 1
        sol_id = el.attrib.get("id", "").strip()
        sol_blocks = self._render_block_children(el, heading_level=heading_level)
        body = "\n\n".join(b for b in sol_blocks if b)
        id_attr = f' id="{escape_html_attr(sol_id)}"' if sol_id else ""
        return f'<details class="solution"{id_attr}>\n<summary>Solution</summary>\n\n{body}\n\n</details>'

    def _render_glossary(self, el: ET.Element) -> str:
        entries: List[str] = []
        for defn in el.findall(f"{{{NS_CNX}}}definition"):
            term_el = defn.find(f"{{{NS_CNX}}}term")
            mean_el = defn.find(f"{{{NS_CNX}}}meaning")
            if term_el is None:
                continue
            term_raw = normalize_ws("".join(term_el.itertext())).strip()
            if not term_raw:
                continue
            self.glossary_count += 1
            term_key = normalize_term_key(term_raw)
            mean_html = self._render_inline_children(mean_el, html_mode=True).strip() if mean_el is not None else ""
            entries.append(
                f'<dt data-en="{escape_html_attr(term_key)}">{escape_html_text(term_raw)}</dt>\n'
                f"<dd>{mean_html}</dd>"
            )
        if not entries:
            return ""
        return "## Glossary {#glossary}\n\n<dl>\n" + "\n".join(entries) + "\n</dl>"

    # --- Inline rendering ---

    def _render_inline_children(self, el: ET.Element, html_mode: bool) -> str:
        parts: List[str] = []
        if el.text:
            t = normalize_ws(el.text)
            parts.append(escape_html_text(t) if html_mode else t)
        for ch in el:
            parts.append(self._render_inline_element(ch, html_mode=html_mode))
            if ch.tail:
                t = normalize_ws(ch.tail)
                parts.append(escape_html_text(t) if html_mode else t)
        res = "".join(parts)
        return re.sub(r"[ \t]{2,}", " ", res)

    def _render_inline_element(self, el: ET.Element, html_mode: bool) -> str:
        tag = local_tag(el.tag)
        ns = tag_ns(el.tag)

        if ns == NS_MATH and tag == "math":
            return self._render_inline_math(el)

        if tag == "term":
            self.term_count += 1
            raw_text = normalize_ws("".join(el.itertext())).strip()
            norm_en = normalize_term_key(raw_text)
            inner_html = self._render_inline_children(el, html_mode=True).strip()
            return f'<span class="term" data-en="{escape_html_attr(norm_en)}">{inner_html}</span>'

        if tag == "emphasis":
            effect = el.attrib.get("effect", "").strip().lower()
            inner = self._render_inline_children(el, html_mode=html_mode)
            # Push leading/trailing whitespace outside emphasis markers
            m = re.match(r"^(\s*)(.*?)(\s*)$", inner, re.DOTALL)
            lead, core, trail = m.group(1), m.group(2), m.group(3)
            if not core:
                return inner
            if effect == "italics":
                return f"{lead}<em>{core}</em>{trail}" if html_mode else f"{lead}*{core}*{trail}"
            # bold / strong / default
            return f"{lead}<strong>{core}</strong>{trail}" if html_mode else f"{lead}**{core}**{trail}"

        if tag == "sub":
            inner = self._render_inline_children(el, html_mode=html_mode).strip()
            return f"<sub>{inner}</sub>"

        if tag == "sup":
            inner = self._render_inline_children(el, html_mode=html_mode).strip()
            return f"<sup>{inner}</sup>"

        if tag == "newline":
            cnt_str = el.attrib.get("count", "1")
            cnt = int(cnt_str) if cnt_str.isdigit() else 1
            return "<br />" * max(1, min(cnt, 3))

        if tag == "link":
            return self._render_link(el, html_mode=html_mode)

        if tag == "footnote":
            fn_id = el.attrib.get("id", f"fn-{len(self.footnotes) + 1}").strip()
            fn_num = len(self.footnotes) + 1
            fn_html = self._render_inline_children(el, html_mode=True).strip()
            self.footnotes.append((fn_id, fn_num, fn_html))
            return f'<sup class="footnote-ref"><a href="#{escape_html_attr(fn_id)}">[{fn_num}]</a></sup>'

        if tag == "label":
            return ""

        # Fallback: render inner text/children
        return self._render_inline_children(el, html_mode=html_mode)

    def _render_link(self, el: ET.Element, html_mode: bool) -> str:
        url = el.attrib.get("url", "").strip()
        target_id = el.attrib.get("target-id", "").strip()
        doc = el.attrib.get("document", "").strip()
        inner = self._render_inline_children(el, html_mode=html_mode).strip()

        if url:
            label = inner or (escape_html_text(url) if html_mode else url)
            if html_mode:
                return f'<a href="{escape_html_attr(url)}">{label}</a>'
            return f"[{label}]({url})"

        target_mod = doc if doc else self.mod_id
        if doc and doc != self.mod_id:
            href = f"doc:{doc}#{target_id}" if target_id else f"doc:{doc}"
        elif target_id:
            href = f"#{target_id}"
        else:
            href = "#"

        if not inner:
            if target_id:
                resolved = self.id_labels.get((target_mod, target_id))
                if not resolved:
                    # Try searching all modules if doc omitted
                    for (m, tid), lbl in self.id_labels.items():
                        if tid == target_id:
                            resolved = lbl
                            if m != self.mod_id:
                                href = f"doc:{m}#{target_id}"
                            break
                inner = resolved or target_id
            elif doc:
                inner = self.module_titles.get(doc, doc)
            else:
                inner = "link"
            if html_mode:
                inner = escape_html_text(inner)

        if html_mode:
            return f'<a href="{escape_html_attr(href)}">{inner}</a>'
        return f"[{inner}]({href})"


# ---------------------------------------------------------------------------
# Main Driver & Post-Extraction Verification
# ---------------------------------------------------------------------------

def main() -> int:
    project_root = Path(__file__).resolve().parent.parent
    upstream_dir = project_root / "upstream"
    media_dir = project_root / "media"
    progress_dir = project_root / "progress"
    progress_dir.mkdir(parents=True, exist_ok=True)

    modules = parse_collection(upstream_dir)
    if len(modules) != 182:
        print(f"[WARN] Expected 182 modules, found {len(modules)}", file=sys.stderr)

    id_labels, exercise_nums, module_titles, linked_ids = build_global_index(upstream_dir, modules)

    manifest_modules: List[Dict[str, Any]] = []
    all_latex_errors: List[str] = []
    leaked_tags: List[Tuple[str, List[str]]] = []
    missing_media: List[Tuple[str, str]] = []
    all_referenced_media = set()

    leak_re = re.compile(
        r"</?(?:m:[a-z]+|para|tgroup|colspec|entry|row|thead_cnx|definition|meaning|md:[a-z]+|cnx:[a-z]+|equation|exercise|problem|note|term)\b",
        re.IGNORECASE,
    )

    for info in modules:
        mod_id = info["module_id"]
        cnxml_path = upstream_dir / "modules" / mod_id / "index.cnxml"
        conv = ModuleConverter(info, cnxml_path, id_labels, exercise_nums, module_titles, linked_ids)
        md_text, entry = conv.convert()

        out_path = project_root / info["source_path"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(md_text)

        manifest_modules.append(entry)
        all_latex_errors.extend(conv.latex_errors)

        # Leak check
        hits = leak_re.findall(md_text)
        if hits:
            leaked_tags.append((mod_id, sorted(set(hits))))

        # Media check
        for fname in entry["figures"]:
            all_referenced_media.add(fname)
            if not (media_dir / fname).is_file():
                missing_media.append((mod_id, fname))

    manifest = {
        "book": {
            "title_en": "Principles of Economics 3e",
            "slug": "principles-economics-3e",
            "license": "CC BY-NC-SA 4.0",
            "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "total_modules": len(manifest_modules),
            "total_figures": sum(len(m["figures"]) for m in manifest_modules),
            "unique_media_files": len(all_referenced_media),
            "total_tables": sum(m["table_count"] for m in manifest_modules),
            "total_equations": sum(m["equation_count"] for m in manifest_modules),
            "total_inline_math": sum(m["inline_math_count"] for m in manifest_modules),
            "total_terms": sum(m["term_count"] for m in manifest_modules),
            "total_glossary_defs": sum(m["glossary_count"] for m in manifest_modules),
            "total_exercises": sum(m["exercise_count"] for m in manifest_modules),
            "total_solutions": sum(m["solution_count"] for m in manifest_modules),
            "total_callouts": sum(m["callout_count"] for m in manifest_modules),
        },
        "modules": manifest_modules,
    }

    manifest_path = progress_dir / "manifest.json"
    with open(manifest_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")

    print("=== EXTRACTION COMPLETE ===")
    for k, v in manifest["book"].items():
        print(f"  {k}: {v}")
    print(f"  latex_errors: {len(all_latex_errors)}")
    for e in all_latex_errors[:20]:
        print(f"    [LATEX] {e}")
    print(f"  leaked_xml_modules: {len(leaked_tags)}")
    for mid, hits in leaked_tags[:20]:
        print(f"    [LEAK] {mid}: {hits}")
    print(f"  missing_media: {len(missing_media)}")
    for mid, fn in missing_media[:20]:
        print(f"    [MEDIA] {mid}: {fn}")

    return 1 if (all_latex_errors or leaked_tags or missing_media) else 0


if __name__ == "__main__":
    sys.exit(main())
