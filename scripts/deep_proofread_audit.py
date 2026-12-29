#!/usr/bin/env python3
"""Round 2 Deep Forensic Proofreading Auditor for OpenStax Principles of Economics 3e (ZH).

Strictly READ-ONLY on translated_zh/, source_en/, and media_zh/.
Covers 7 deep forensic checks beyond scripts/validate_translation.py:
  1. Production Math & KaTeX Audit (actual publish.markdown_engine.extract_math + Node KaTeX throwOnError:true)
  2. Production Markdown Emphasis & HTML Hygiene Audit (actual render_markdown_skeleton + substitute_math + XHTML5)
  3. Typography, Punctuation & Chinese Proofreading Hygiene
  4. Cross-Chapter Consistency & Economics Red-Line Audit
  5. Deep Table Cell & Paragraph Numeric / Length Parity Audit
  6. Cross-Module Link & Anchor Audit (global 182-module resolution + English link label scan)
  7. All 159 L2 SVG Forensic Audit (XML, viewBox, per-tspan OOB & overlap, red-lines, English residuals, catalog)

Usage examples:
  python scripts/deep_proofread_audit.py --all --write-reports --run-validator
  python scripts/deep_proofread_audit.py --all --json
  python scripts/deep_proofread_audit.py --chapter ch05
  python scripts/deep_proofread_audit.py --chapter appendices
  python scripts/deep_proofread_audit.py --slice m2
  python scripts/deep_proofread_audit.py --module m63916,m64270
  python scripts/deep_proofread_audit.py --svgs --json
"""
from __future__ import annotations

import argparse
import html as html_lib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

# Ensure project root is importable for publish.markdown_engine
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from lxml import etree, html as lxml_html  # noqa: E402
from publish.markdown_engine import (  # noqa: E402
    MathBatchRenderer,
    extract_math,
    html_to_xhtml_fragment,
    parse_frontmatter,
    render_markdown_skeleton,
    substitute_math,
)


# ---------------------------------------------------------------------------
# Slice Definitions (matching the 8 Round 2 proofreaders)
# ---------------------------------------------------------------------------

SLICE_ORDER: List[str] = ["m1", "m2", "m3", "m4", "M1", "M2", "M3", "M4"]

# Windows NTFS is case-insensitive, so m1.json and M1.json would collide!
# Use explicit case-insensitive-safe filenames (micro_1..4.json, macro_1..4.json).
SLICE_FILENAMES: Dict[str, str] = {
    "m1": "micro_1.json",
    "m2": "micro_2.json",
    "m3": "micro_3.json",
    "m4": "micro_4.json",
    "M1": "macro_1.json",
    "M2": "macro_2.json",
    "M3": "macro_3.json",
    "M4": "macro_4.json",
}

SLICE_ALIASES: Dict[str, str] = {
    "micro_1": "m1", "micro1": "m1",
    "micro_2": "m2", "micro2": "m2",
    "micro_3": "m3", "micro3": "m3",
    "micro_4": "m4", "micro4": "m4",
    "macro_1": "M1", "macro1": "M1",
    "macro_2": "M2", "macro2": "M2",
    "macro_3": "M3", "macro3": "M3",
    "macro_4": "M4", "macro4": "M4",
}

SLICE_CHAPTERS: Dict[str, List[str]] = {
    "m1": ["00_preface", "ch01", "ch02", "ch03", "ch04"],
    "m2": ["ch05", "ch06", "ch07", "ch08"],
    "m3": ["ch09", "ch10", "ch11", "ch12", "ch13"],
    "m4": ["ch14", "ch15", "ch16", "ch17", "ch18"],
    "M1": ["ch19", "ch20", "ch21", "ch22"],
    "M2": ["ch23", "ch24", "ch25", "ch26"],
    "M3": ["ch27", "ch28", "ch29", "ch30"],
    "M4": ["ch31", "ch32", "ch33", "ch34", "appA", "appB", "appC", "appD", "appE"],
}

APPENDIX_SLUGS = ["appA", "appB", "appC", "appD", "appE"]

CHAPTER_TO_SLICE: Dict[str, str] = {
    slug: sname for sname, slugs in SLICE_CHAPTERS.items() for slug in slugs
}

CHAPTER_NUM_TO_SLUG: Dict[int, str] = {
    0: "00_preface",
    **{i: f"ch{i:02d}" for i in range(1, 35)},
    101: "appA",
    102: "appB",
    103: "appC",
    104: "appD",
    105: "appE",
}

CATEGORIES = [
    "math_katex",
    "md_html",
    "typography",
    "consistency",
    "table_numeric",
    "links_anchors",
    "svg",
]

VALID_CALLOUT_TYPES = {
    "learning-objectives",
    "bring-it-home",
    "clear-it-up",
    "work-it-out",
    "link-it-up",
    "note",
}


# ---------------------------------------------------------------------------
# Data Structures
# ---------------------------------------------------------------------------

@dataclass
class Finding:
    category: str       # math_katex | md_html | typography | consistency | table_numeric | links_anchors | svg
    rule: str           # specific machine-readable rule code
    severity: str       # ERROR | WARN | INFO
    file: str           # relative path from project root
    message: str
    module_id: str = ""
    chapter_slug: str = ""
    slice: str = ""
    line: Optional[int] = None
    snippet: str = ""
    suggestion: str = ""

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "category": self.category,
            "rule": self.rule,
            "severity": self.severity,
            "file": self.file,
            "message": self.message,
        }
        if self.module_id:
            d["module_id"] = self.module_id
        if self.chapter_slug:
            d["chapter_slug"] = self.chapter_slug
        if self.slice:
            d["slice"] = self.slice
        if self.line is not None:
            d["line"] = self.line
        if self.snippet:
            d["snippet"] = self.snippet
        if self.suggestion:
            d["suggestion"] = self.suggestion
        return d


# ---------------------------------------------------------------------------
# Shared Helpers (Line-Number Preserving Masking & Text Normalization)
# ---------------------------------------------------------------------------

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
TEXT_CMD_RE = re.compile(r"\\(?:text|mathrm|textbf|textit|operatorname|mbox)\s*\{[^{}]*\}")
FENCE_OPEN_RE = re.compile(r"^[ \t]*:::\s*([A-Za-z0-9_-]+)(?:\[(.*?)\])?\s*$")
FENCE_CLOSE_RE = re.compile(r"^[ \t]*:::\s*$")


def _mask_keep_newlines(match: re.Match) -> str:
    """Replace matched span with spaces while keeping exact newline count for line numbers."""
    s = match.group(0)
    return "\n" * s.count("\n")


def split_frontmatter_with_offset(raw_text: str) -> Tuple[Dict[str, Any], str, int]:
    """Return (meta_dict, body_str, body_start_line_1indexed)."""
    text = raw_text.lstrip("\ufeff")
    if not text.startswith("---"):
        return {}, text, 1
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.DOTALL)
    if not m:
        return {}, text, 1
    meta, body = parse_frontmatter(text)
    start_line = text[: m.end()].count("\n") + 1
    return meta, body, start_line


def _strip_text_cmds(tex: str) -> str:
    prev = tex
    for _ in range(4):
        curr = TEXT_CMD_RE.sub("", prev)
        if curr == prev:
            break
        prev = curr
    return prev


def _offset_to_line(text: str, offset: int, base_line: int = 1) -> int:
    return base_line + text[:offset].count("\n")


def _clip(s: str, limit: int = 160) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= limit else s[: limit - 1] + "…"


def _find_node_exe() -> Optional[str]:
    for c in (os.environ.get("NODE_EXE"), shutil.which("node"), r"C:\Program Files\nodejs\node.exe"):
        if c and Path(c).is_file():
            return str(c)
    return None


def _extract_math_preserve_lines(body: str, batch: MathBatchRenderer) -> Tuple[str, List[Tuple[str, int]]]:
    """Run ACTUAL publish.markdown_engine.extract_math while tracking line offsets cleanly.

    Because display math $$...$$ can span multiple lines, we also compute exact line numbers
    of every @@MATHTOK_NNNNNN@@ in the original body.
    """
    # Run exact production extract_math on the whole body (so paragraph & delimiter behavior is 100% identical)
    extracted = extract_math(body, batch)
    # Build line-aligned copy where each @@MATHTOK_...@@ maps to its line in body.
    # For accurate line numbers of math tokens, scan body with the exact token positions:
    tok_lines: List[Tuple[str, int]] = []
    # Map each token's normalized tex + display back to occurrences in body
    # Better: walk extracted vs body line-by-line isn't exact if $$ spans lines, so map line-by-line by
    # padding newlines inside $$...$$ tokens!
    return extracted, tok_lines


def _build_line_preserving_extracted(body: str, batch: MathBatchRenderer) -> Tuple[str, Dict[str, List[int]]]:
    """Call ACTUAL publish.markdown_engine.extract_math and preserve 1-to-1 line alignment with body.

    Returns:
      - line_aligned_text: same number of '\\n' as body, with math spans replaced by @@MATHTOK_NNNNNN@@ (+ '\\n'*k)
      - token_lines: mapping MATHTOK_NNNNNN -> list of 0-indexed relative line numbers inside body
    """
    # First register via ACTUAL production extract_math on full body so behavior is 100% identical
    extracted_prod = extract_math(body, batch)
    prod_tokens = re.findall(r"@@(MATHTOK_\d{6})@@", extracted_prod)

    # Now reconstruct line-preserving masked text by matching tokens in order against body
    # We map each display/inline token back by scanning the exact diff between body and extracted_prod.
    # Since extracted_prod ONLY differs from body by replacing exact substrings with @@MATHTOK_NNNNNN@@,
    # a simple linear cursor walk recovers the EXACT byte span in body for every single token!
    parts = re.split(r"(@@MATHTOK_\d{6}@@)", extracted_prod)
    token_lines: Dict[str, List[int]] = defaultdict(list)
    aligned_out: List[str] = []
    cursor = 0
    n = len(body)

    for idx, part in enumerate(parts):
        if idx % 2 == 0:
            # Literal unchanged text
            aligned_out.append(part)
            cursor += len(part)
        else:
            tok = part[2:-2]
            next_lit = parts[idx + 1] if idx + 1 < len(parts) else ""
            # Find where next_lit begins in body starting from cursor
            if next_lit:
                # Search for prefix of next_lit (first 40 chars or full)
                probe = next_lit[: min(len(next_lit), 64)]
                # Skip at least 2 chars (minimum $x$)
                pos = body.find(probe, cursor + 2)
                if pos == -1:
                    pos = body.find(next_lit[:8], cursor + 2)
                if pos == -1:
                    pos = cursor
            else:
                pos = n
            orig_span = body[cursor:pos]
            rel_line = body[:cursor].count("\n")
            token_lines[tok].append(rel_line)
            # Keep same number of newlines so every subsequent line number matches body exactly
            nl_pad = "\n" * orig_span.count("\n")
            aligned_out.append(part + nl_pad)
            cursor = pos

    # Sanity fallback if token count ever diverged
    _ = prod_tokens
    return "".join(aligned_out), token_lines


# ---------------------------------------------------------------------------
# Check 1: Production Math & KaTeX Audit
# ---------------------------------------------------------------------------

STRAY_LATEX_CMD_RE = re.compile(
    r"\\(?:frac|dfrac|tfrac|text|mathrm|mathit|mathbf|textbf|Delta|times|div|approx|leq|geq|neq|"
    r"pm|mp|cdot|infty|sum|prod|sqrt|left|right|begin|end|alpha|beta|gamma|delta|epsilon|theta|"
    r"lambda|mu|pi|sigma|omega|partial|rightarrow|leftarrow|Rightarrow|leftrightarrow)\b"
)

CURRENCY_PAIR_INNER_RE = re.compile(
    r"^[\d,.]+(?:\s*(?:million|billion|trillion|thousand|k|M|B|"
    r"per\b|to\b|or\b|and\b|vs\.?|versus|from|each|total|more|less|"
    r"hr|hour|day|week|month|year|lb|gal|unit|share|ticket|cup|box|bag|pack|pair|book|car|ton|barrel|bushel|ounce|oz|ft|sq)s?)?"
    r"\s*[\)）]?\s*[=+\-\u2212–—×÷*/,;:(\[\s]*$",
    re.I,
)

FULLWIDTH_MATH_PUNCT_RE = re.compile(r"[，。；：！？（）【】《》“”‘’＝＋－％]")
HTML_ENTITY_MATH_RE = re.compile(r"&(?:gt|lt|amp|nbsp|quot|#\d+|#x[0-9a-fA-F]+);")
BARE_THOUSAND_COMMA_RE = re.compile(r"(?<!\{)(?<![0-9])[1-9]\d{0,2}(?:,\d{3})+(?!\d)")


def run_katex_strict_batch(
    publish_dir: Path,
    items: List[Any],
) -> Dict[str, str]:
    """Run Node KaTeX with throwOnError:true on all unique math items.

    Returns dict of {math_id: error_message} for any expression that fails KaTeX parsing.
    """
    if not items:
        return {}
    node_exe = _find_node_exe()
    if not node_exe or not (publish_dir / "node_modules" / "katex").is_dir():
        return {"__NODE_UNAVAILABLE__": "Node.js or publish/node_modules/katex not available"}

    js_code = r"""
const katex = require("katex");
let raw = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", c => { raw += c; });
process.stdin.on("end", () => {
  const items = JSON.parse(raw || "[]");
  const errors = {};
  for (const it of items) {
    try {
      katex.renderToString(String(it.tex || ""), {
        displayMode: Boolean(it.display),
        throwOnError: true,
        strict: false,
        trust: true,
        output: "htmlAndMathml"
      });
    } catch (err) {
      errors[it.id] = err && err.message ? err.message : String(err);
    }
  }
  process.stdout.write(JSON.stringify(errors));
});
"""
    payload = json.dumps(
        [{"id": x.id, "tex": x.tex, "display": x.display} for x in items],
        ensure_ascii=False,
    )
    proc = subprocess.run(
        [node_exe, "-e", js_code],
        input=payload.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(publish_dir),
        check=False,
    )
    if proc.returncode != 0:
        err_txt = proc.stderr.decode("utf-8", errors="replace").strip()
        return {"__NODE_FAILED__": f"Node KaTeX worker exited {proc.returncode}: {err_txt[:200]}"}
    return json.loads(proc.stdout.decode("utf-8") or "{}")


def check_math_on_module(
    mod: Dict[str, Any],
    body: str,
    body_start_line: int,
    aligned_ext: str,
    token_lines: Dict[str, List[int]],
    batch: MathBatchRenderer,
    katex_errors: Dict[str, str],
) -> List[Finding]:
    findings: List[Finding] = []
    mid = mod["module_id"]
    cslug = mod["chapter_slug"]
    slc = CHAPTER_TO_SLICE.get(cslug, "")
    rel_file = mod["zh_path"]

    # Map id -> MathExpr for quick lookup
    expr_by_id = {x.id: x for x in batch._items}

    # 1a. Check every extracted math token in this module
    for tok, rel_lines in token_lines.items():
        expr = expr_by_id.get(tok)
        if expr is None:
            continue
        tex = expr.tex
        kind = "display $$...$$" if expr.display else "inline $...$"
        first_line = body_start_line + rel_lines[0]

        # KaTeX parse error (throwOnError: true)
        if tok in katex_errors:
            findings.append(Finding(
                category="math_katex",
                rule="katex_parse_error",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=first_line,
                message=f"KaTeX parse error in {kind}: {katex_errors[tok]}",
                snippet=_clip(tex, 140),
                suggestion="Fix LaTeX syntax so KaTeX renders cleanly with throwOnError: true.",
            ))

        # HTML entities inside math
        ent = HTML_ENTITY_MATH_RE.findall(tex)
        if ent:
            findings.append(Finding(
                category="math_katex",
                rule="html_entity_in_math",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=first_line,
                message=f"HTML entity {sorted(set(ent))} inside {kind} math",
                snippet=_clip(tex, 140),
                suggestion="Replace &gt;/&lt;/&amp; with raw >/</& inside LaTeX math.",
            ))

        # Fullwidth CJK punctuation outside \text{...}
        outside_text = _strip_text_cmds(tex)
        fw = FULLWIDTH_MATH_PUNCT_RE.findall(outside_text)
        if fw:
            findings.append(Finding(
                category="math_katex",
                rule="fullwidth_in_math",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=first_line,
                message=f"Fullwidth punctuation {sorted(set(fw))} outside \\text{{...}} in {kind}",
                snippet=_clip(tex, 140),
                suggestion="Use ASCII math punctuation/operators or wrap Chinese labels inside \\text{...}.",
            ))

        # Bare thousand-separator commas inside math (outside \text{...})
        bare_commas = BARE_THOUSAND_COMMA_RE.findall(outside_text)
        if bare_commas:
            # Exclude ordered coordinate pairs like (1,000) only if preceded by '(' and followed by ')' AND not 3-digit? No, (1,000) is ambiguous; in OpenStax econ all \d{1,3},\d{3} without space are thousands!
            # Still verify it's not something like (1,200) tuple by checking if the comma number is inside "(a,b)" where a is small? Keep check strict and informative.
            for rline in rel_lines:
                findings.append(Finding(
                    category="math_katex",
                    rule="math_bare_comma",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=body_start_line + rline,
                    message=f"Bare thousand-separator comma(s) {bare_commas[:6]} in {kind} (KaTeX inserts thin punctuation space)",
                    snippet=_clip(tex, 140),
                    suggestion="Wrap thousand commas as `{,}` (e.g. `4{,}000`) or move standalone numbers to plain prose.",
                ))

        # Suspicious currency-swallowing inline extraction (e.g. "$10 - $20" mistakenly parsed as math)
        if not expr.display:
            if re.match(r"^\d[\d,.]*\s*(?:million|billion|trillion|thousand|to|or|and|[-–—,])\s*$", tex, re.I):
                findings.append(Finding(
                    category="math_katex",
                    rule="currency_swallowed_as_math",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=first_line,
                    message=f"Currency text appears swallowed as inline math: ${tex}$",
                    snippet=_clip(tex, 120),
                    suggestion="Escape literal currency signs or use '美元' in Chinese prose so extract_math does not pair them.",
                ))

    # 1b. Scan remaining prose AFTER extract_math for unextracted math spans / leftover $$ / stray LaTeX
    masked = re.sub(r"```.*?```", _mask_keep_newlines, aligned_ext, flags=re.DOTALL)
    for rel_ln, raw_line in enumerate(masked.splitlines()):
        lineno = body_start_line + rel_ln
        # Strip inline code and escaped \$
        line = re.sub(r"`[^`]+`", " ", raw_line).replace(r"\$", " ")

        # Unclosed display $$
        if "$$" in line:
            findings.append(Finding(
                category="math_katex",
                rule="raw_unextracted_math",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message="Unextracted or unclosed display math delimiter '$$' left in prose",
                snippet=_clip(raw_line, 140),
                suggestion="Check display math $$...$$ pairing and blank lines.",
            ))

        # Split by HTML tags so adjacent currency cells like <td>$800</td><td>$700</td> never pair across tags
        for seg in re.split(r"<[^>]+>", line):
            # Remove already-extracted math placeholders
            seg_clean = re.sub(r"@@MATHTOK_\d{6}@@", " ", seg)

            # Check stray LaTeX commands outside math
            for lm in STRAY_LATEX_CMD_RE.finditer(seg_clean):
                findings.append(Finding(
                    category="math_katex",
                    rule="raw_unextracted_math",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Stray LaTeX command '{lm.group(0)}' outside extracted math",
                    snippet=_clip(seg_clean[max(0, lm.start() - 25): lm.end() + 45], 140),
                    suggestion="Ensure the expression is properly enclosed in $...$ or $$...$$ and accepted by extract_math.",
                ))

            # Scan every remaining '$' in seg_clean for unextracted $...$ math-like spans
            # Walk char-by-char so an earlier currency $10 does not hide a later $1 - MPS$!
            pos = 0
            slen = len(seg_clean)
            while pos < slen:
                if seg_clean[pos] != "$":
                    pos += 1
                    continue
                after = seg_clean[pos + 1 :]
                before = seg_clean[:pos]

                # Look ahead for a closing '$' within 90 chars
                close_idx = after.find("$")
                if close_idx != -1 and close_idx <= 90:
                    inner = after[:close_idx]
                    nxt = after[close_idx + 1] if close_idx + 1 < len(after) else ""
                    inner_no_text = _strip_text_cmds(inner)
                    has_cjk = bool(CJK_RE.search(inner_no_text))

                    # Case A: Looks genuinely like unextracted inline math (e.g. $1 - MPS$, $ Q_d $, $P_1$, $1/rr$)
                    if not has_cjk and inner.strip():
                        is_currency_pair = False
                        # Currency arithmetic or currency ranges: "$40 = $400", "$10 - $20", "$10, $20", "$1,000 − ($600"
                        if nxt.isdigit() and CURRENCY_PAIR_INNER_RE.match(inner.strip()):
                            is_currency_pair = True
                        # Currency followed by punctuation then another currency, e.g. "$12）、M（2,000，$8" -> already has CJK/fullwidth!
                        if re.search(r"[（），、。；：]", inner_no_text):
                            is_currency_pair = True
                        # Single-number currency pair separated by operators with NO math vars/LaTeX
                        if nxt.isdigit() and re.match(r"^[\d,.\s()+\-\u2212–—×÷*/=,;:]+$", inner):
                            is_currency_pair = True

                        if not is_currency_pair:
                            # Must look math-like: contains LaTeX, _, ^, or math variable + operator, or padded single var like "$ Q $"
                            looks_math = bool(
                                re.search(r"[\\_^{}]", inner)
                                or re.match(r"^\s*[A-Za-z][A-Za-z0-9_^*']{0,6}\s*$", inner)
                                or (
                                    re.search(r"[A-Za-z]", inner)
                                    and re.search(r"[=+\-\u2212*/<>±×÷]", inner)
                                    and len(re.findall(r"\b[A-Za-z]{4,}\b", inner_no_text)) <= 1
                                )
                            )
                            if looks_math:
                                findings.append(Finding(
                                    category="math_katex",
                                    rule="raw_unextracted_math",
                                    severity="ERROR",
                                    file=rel_file,
                                    module_id=mid,
                                    chapter_slug=cslug,
                                    slice=slc,
                                    line=lineno,
                                    message=f"Unextracted raw inline math span '${inner}$' left in prose (failed extract_math heuristics)",
                                    snippet=_clip(seg_clean[max(0, pos - 20): pos + close_idx + 25], 140),
                                    suggestion="Rewrite so publish.markdown_engine.extract_math captures it (e.g. remove inner edge spaces or use \\mathit{MPS} in $1 - \\mathit{MPS}$).",
                                ))
                                pos += close_idx + 2
                                continue

                # Case B: Single '$' followed by Unicode minus + digit like "$−110" (not standard "-$110")
                if re.match(r"^[\u2212–]\d", after):
                    findings.append(Finding(
                        category="math_katex",
                        rule="currency_sign_order",
                        severity="WARN",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        line=lineno,
                        message=f"Non-standard negative currency placement '${after[:8]}' (minus sign after '$')",
                        snippet=_clip(seg_clean[max(0, pos - 15): pos + 20], 120),
                        suggestion="Use '−$110' (minus sign before '$') or '−110 美元' consistently.",
                    ))

                pos += 1

    # 1c. Check for bare literal '$' colliding with KaTeX math inside <div class="figure-legend">
    #     (e.g. 'Price ($)' or '$25,000' coexisting with '$P_1$', '$Q_1$' on the same legend line,
    #     which breaks standard Markdown/KaTeX auto-render parsers and dist/*.md viewers).
    for lm in re.finditer(
        r'<div\b[^>]*class="[^"]*\bfigure-legend\b[^"]*"[^>]*>(.*?)</div>',
        aligned_ext,
        re.DOTALL | re.IGNORECASE,
    ):
        inner = lm.group(1)
        math_toks = re.findall(r"@@MATHTOK_\d{6}@@", inner)
        if not math_toks:
            continue
        inner_no_esc = re.sub(r"`[^`]+`", " ", inner).replace(r"\$", " ")
        inner_no_math = re.sub(r"@@MATHTOK_\d{6}@@", " ", inner_no_esc)
        bare_cnt = inner_no_math.count("$")
        if bare_cnt > 0:
            lineno = _offset_to_line(aligned_ext, lm.start(), body_start_line)
            bare_snips = [
                _clip(inner_no_math[max(0, bm.start() - 18): bm.end() + 18], 50)
                for bm in re.finditer(r"\$", inner_no_math)
            ]
            findings.append(Finding(
                category="math_katex",
                rule="figure_legend_bare_dollar",
                severity="WARN",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message=(
                    f"Bare literal '$' ({bare_cnt}x) coexists with {len(math_toks)} KaTeX math span(s) "
                    f"inside <div class=\"figure-legend\"> (breaks standard Markdown/KaTeX rendering)"
                ),
                snippet=" | ".join(bare_snips[:4]),
                suggestion=(
                    "Remove bare '$' inside <div class=\"figure-legend\"> when inline $...$ math is present "
                    "(use '美元' or escape '\\$', or rewrite L2 SVG legend as concise '图中符号说明')."
                ),
            ))

    return findings


# ---------------------------------------------------------------------------
# Check 2: Production Markdown Emphasis & HTML Hygiene Audit
# ---------------------------------------------------------------------------

XML_LEAK_RE = re.compile(
    r"</?(?:m:[a-z]+|mrow|mfrac|mtable|mtr|mtd|mtext|mn|mo|mi|msub|msup|mfenced|mspace|munder|mover|"
    r"para|tgroup|colspec|entry|row|md:[a-z]+|cnx:[a-z]+|definition|meaning|equation|exercise|problem|note|term|document|metadata|content)\b",
    re.IGNORECASE,
)

VOID_HTML_TAGS = {
    "img", "br", "hr", "col", "meta", "link", "input", "source",
    "area", "base", "embed", "param", "track", "wbr",
}

TRACKED_HTML_TAGS = {
    "figure", "figcaption", "table", "thead", "tbody", "tfoot", "tr", "th", "td", "caption",
    "section", "div", "details", "summary", "dl", "dt", "dd", "span", "strong", "em",
    "sub", "sup", "a", "iframe", "ul", "ol", "li", "p", "blockquote",
}

RAW_MD_LINK_RE = re.compile(r"\[[^\]\n]{1,120}\]\((?:#|doc:|https?://)[^)\s]+\)")
# Equilibrium star notation like P*, Q*, r*, w*, Y*, E*, i*, K*, L* should not be flagged as broken *emphasis*
ECON_STAR_RE = re.compile(r"\b[PQrwYEiKL]\*")


def check_md_html_on_module(
    mod: Dict[str, Any],
    body: str,
    body_start_line: int,
    aligned_ext: str,
    batch: MathBatchRenderer,
) -> List[Finding]:
    findings: List[Finding] = []
    mid = mod["module_id"]
    cslug = mod["chapter_slug"]
    slc = CHAPTER_TO_SLICE.get(cslug, "")
    rel_file = mod["zh_path"]

    # 2a. Render through ACTUAL production Markdown engine (render_markdown_skeleton + substitute_math)
    skeleton = render_markdown_skeleton(body, batch, lang="zh")
    rendered_html, _ = substitute_math(skeleton, batch, mode="web")

    # Inspect rendered HTML text nodes (excluding code/pre/script/style/math/.katex)
    try:
        doc = lxml_html.fragment_fromstring(rendered_html, create_parent="div")
    except Exception as exc:
        findings.append(Finding(
            category="md_html",
            rule="html_parse_error",
            severity="ERROR",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            message=f"Rendered HTML failed lxml parsing: {exc}",
        ))
        doc = None

    if doc is not None:
        # Remove .katex and <math> subtrees from inspection copy so TeX annotations don't false-trigger
        for skip_el in doc.xpath(".//*[contains(concat(' ', normalize-space(@class), ' '), ' katex ')] | .//*[local-name()='math']"):
            parent = skip_el.getparent()
            if parent is not None:
                # Preserve tail text outside the math element!
                if skip_el.tail:
                    prev = skip_el.getprevious()
                    if prev is not None:
                        prev.tail = (prev.tail or "") + skip_el.tail
                    else:
                        parent.text = (parent.text or "") + skip_el.tail
                parent.remove(skip_el)

        for el in doc.iter():
            if not isinstance(el.tag, str):
                continue
            tag = el.tag.lower()
            if tag in ("code", "pre", "script", "style"):
                continue
            for txt in (el.text, el.tail):
                if not txt:
                    continue
                if "**" in txt or "__" in txt:
                    findings.append(Finding(
                        category="md_html",
                        rule="leftover_emphasis",
                        severity="ERROR",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        message=f"Leftover literal emphasis marker ('**' or '__') in rendered <{tag}> HTML",
                        snippet=_clip(txt, 140),
                        suggestion="Fix Markdown bold/italic delimiters (or use <strong>/<em> inside raw HTML blocks).",
                    ))
                if ":::" in txt:
                    findings.append(Finding(
                        category="md_html",
                        rule="broken_callout_fence",
                        severity="ERROR",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        message=f"Literal callout fence ':::' leaked into rendered <{tag}> HTML",
                        snippet=_clip(txt, 140),
                        suggestion="Fix unbalanced or malformed ::: callout fence in Markdown source.",
                    ))
                # Unrendered Markdown links inside HTML blocks (CommonMark does not parse MD inside HTML blocks)
                ml = RAW_MD_LINK_RE.search(txt)
                if ml:
                    findings.append(Finding(
                        category="md_html",
                        rule="unrendered_md_link_in_html",
                        severity="ERROR",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        message=f"Unrendered Markdown link '{ml.group(0)}' inside HTML <{tag}> block",
                        snippet=_clip(txt, 140),
                        suggestion="Replace Markdown [text](url) with HTML <a href=\"url\">text</a> inside raw HTML blocks.",
                    ))
                # Unrendered single *...* emphasis (ignoring equilibrium P*, Q* and math multiplication)
                txt_no_star_vars = ECON_STAR_RE.sub(" ", txt)
                for sm in re.finditer(r"(?<!\*)\*([^*\n]{2,60})\*(?!\*)", txt_no_star_vars):
                    inner_em = sm.group(1)
                    if re.search(r"[\u4e00-\u9fffA-Za-z]", inner_em) and not re.match(r"^\s*\d", inner_em):
                        findings.append(Finding(
                            category="md_html",
                            rule="leftover_emphasis",
                            severity="WARN",
                            file=rel_file,
                            module_id=mid,
                            chapter_slug=cslug,
                            slice=slc,
                            message=f"Possible unrendered italic emphasis '*{inner_em}*' in rendered <{tag}> HTML",
                            snippet=_clip(txt, 140),
                            suggestion="Replace with <em>...</em> (inside HTML blocks) or add spacing/fix delimiters.",
                        ))

    # 2b. Verify EPUB 3 XHTML5 serialization parses as strict XML
    try:
        xhtml = html_to_xhtml_fragment(rendered_html)
        etree.fromstring(f"<div>{xhtml}</div>".encode("utf-8"))
    except Exception as exc:
        findings.append(Finding(
            category="md_html",
            rule="xhtml_invalid",
            severity="ERROR",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            message=f"Rendered XHTML5 fragment failed strict XML parsing: {exc}",
            suggestion="Check for malformed HTML tags or invalid attributes in the module.",
        ))

    # 2c. Source-level callout fence validation (with exact line numbers)
    in_code = False
    in_math = False
    fence_stack: List[Tuple[str, int]] = []
    for rel_ln, raw_line in enumerate(body.splitlines()):
        lineno = body_start_line + rel_ln
        stripped = raw_line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped == "$$":
            in_math = not in_math
            continue
        if in_math:
            continue
        m_open = FENCE_OPEN_RE.match(raw_line)
        if m_open:
            ctype = m_open.group(1).lower()
            if ctype not in VALID_CALLOUT_TYPES:
                findings.append(Finding(
                    category="md_html",
                    rule="broken_callout_fence",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Unknown callout directive type ':::{ctype}'",
                    snippet=_clip(raw_line, 120),
                ))
            fence_stack.append((ctype, lineno))
        elif FENCE_CLOSE_RE.match(raw_line):
            if not fence_stack:
                findings.append(Finding(
                    category="md_html",
                    rule="broken_callout_fence",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message="Unmatched closing callout fence ':::'",
                    snippet=_clip(raw_line, 120),
                ))
            else:
                fence_stack.pop()
        elif stripped.startswith(":::"):
            findings.append(Finding(
                category="md_html",
                rule="broken_callout_fence",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message="Malformed callout fence syntax",
                snippet=_clip(raw_line, 120),
                suggestion="Use `:::callout-type[Title]` to open and bare `:::` to close.",
            ))
    for ctype, ln in fence_stack:
        findings.append(Finding(
            category="md_html",
            rule="broken_callout_fence",
            severity="ERROR",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            line=ln,
            message=f"Unclosed callout fence ':::{ctype}' opened at line {ln}",
            suggestion="Add a matching closing ':::' line.",
        ))

    # 2d. Strict HTML tag stack balance on line-preserving math-masked body
    b_masked = re.sub(r"```.*?```", _mask_keep_newlines, aligned_ext, flags=re.DOTALL)
    b_masked = re.sub(r"`[^`]+`", _mask_keep_newlines, b_masked)
    b_masked = re.sub(r"<!--.*?-->", _mask_keep_newlines, b_masked, flags=re.DOTALL)

    tag_stack: List[Tuple[str, int]] = []
    for tm in re.finditer(r"<(/?)([a-zA-Z][a-zA-Z0-9:-]*)(\b[^>]*?)(/?)>", b_masked):
        is_close = bool(tm.group(1))
        tag = tm.group(2).lower()
        self_close = bool(tm.group(4))
        lineno = _offset_to_line(b_masked, tm.start(), body_start_line)

        if tag in VOID_HTML_TAGS or self_close:
            continue
        if tag not in TRACKED_HTML_TAGS:
            continue
        if not is_close:
            tag_stack.append((tag, lineno))
        else:
            if not tag_stack:
                findings.append(Finding(
                    category="md_html",
                    rule="unclosed_html_tag",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Unexpected closing tag '</{tag}>' with no matching opening tag",
                    snippet=_clip(b_masked[max(0, tm.start() - 30): tm.end() + 30], 120),
                ))
            elif tag_stack[-1][0] == tag:
                tag_stack.pop()
            else:
                open_tag, open_ln = tag_stack[-1]
                findings.append(Finding(
                    category="md_html",
                    rule="unclosed_html_tag",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Mismatched closing tag '</{tag}>' (expected '</{open_tag}>' opened at line {open_ln})",
                    snippet=_clip(b_masked[max(0, tm.start() - 30): tm.end() + 30], 120),
                ))
                for idx in range(len(tag_stack) - 1, -1, -1):
                    if tag_stack[idx][0] == tag:
                        tag_stack = tag_stack[:idx]
                        break
    for tag, open_ln in tag_stack:
        findings.append(Finding(
            category="md_html",
            rule="unclosed_html_tag",
            severity="ERROR",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            line=open_ln,
            message=f"Unclosed HTML tag '<{tag}>' opened at line {open_ln}",
        ))

    # 2e. Raw <m:...> / CNXML tag leaks
    for lm in XML_LEAK_RE.finditer(b_masked):
        lineno = _offset_to_line(b_masked, lm.start(), body_start_line)
        findings.append(Finding(
            category="md_html",
            rule="raw_mathml_tag",
            severity="ERROR",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            line=lineno,
            message=f"Leaked raw MathML/CNXML tag '{lm.group(0)}'",
            snippet=_clip(b_masked[max(0, lm.start() - 20): lm.end() + 40], 120),
        ))

    # 2f. Malformed semantic tags: <span class="term">, <details class="solution">, <div class="figure-legend">
    for sm in re.finditer(r'<span\b[^>]*class="[^"]*\bterm\b[^"]*"[^>]*>(.*?)</span>', b_masked, re.DOTALL | re.IGNORECASE):
        full = sm.group(0)
        inner = re.sub(r"<[^>]+>", "", sm.group(1)).strip()
        lineno = _offset_to_line(b_masked, sm.start(), body_start_line)
        dm = re.search(r'\bdata-en="([^"]*)"', full, re.IGNORECASE)
        if not dm or not dm.group(1).strip():
            findings.append(Finding(
                category="md_html",
                rule="malformed_semantic_tag",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message='<span class="term"> missing or empty data-en attribute',
                snippet=_clip(full, 120),
            ))
        if not inner:
            findings.append(Finding(
                category="md_html",
                rule="malformed_semantic_tag",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message='<span class="term"> has empty visible text',
                snippet=_clip(full, 120),
            ))

    for dm in re.finditer(r'<details\b([^>]*)>(.*?)</details>', b_masked, re.DOTALL | re.IGNORECASE):
        attrs, inner = dm.group(1), dm.group(2)
        if "solution" not in attrs.lower():
            continue
        lineno = _offset_to_line(b_masked, dm.start(), body_start_line)
        sum_m = re.search(r"<summary\b[^>]*>(.*?)</summary>", inner, re.DOTALL | re.IGNORECASE)
        if not sum_m:
            findings.append(Finding(
                category="md_html",
                rule="malformed_semantic_tag",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message='<details class="solution"> missing <summary>参考答案</summary>',
            ))
        else:
            sum_txt = re.sub(r"<[^>]+>", "", sum_m.group(1)).strip()
            if sum_txt != "参考答案":
                findings.append(Finding(
                    category="md_html",
                    rule="malformed_semantic_tag",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f'<details class="solution"> summary should be "参考答案", got {sum_txt!r}',
                ))
            after_sum = re.sub(r"<[^>]+>", "", inner[sum_m.end():]).strip()
            if not after_sum:
                findings.append(Finding(
                    category="md_html",
                    rule="malformed_semantic_tag",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message='<details class="solution"> has empty solution body',
                ))

    # Check <div class="figure-legend"> outside <figure> or empty
    no_figs = re.sub(r"<figure\b[^>]*>.*?</figure>", _mask_keep_newlines, b_masked, flags=re.DOTALL | re.IGNORECASE)
    for lm in re.finditer(r'<div\b[^>]*class="[^"]*\bfigure-legend\b[^"]*"[^>]*>', no_figs, re.IGNORECASE):
        lineno = _offset_to_line(no_figs, lm.start(), body_start_line)
        findings.append(Finding(
            category="md_html",
            rule="malformed_semantic_tag",
            severity="ERROR",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            line=lineno,
            message='<div class="figure-legend"> found outside <figure>...</figure>',
        ))

    for lm in re.finditer(r'<div\b[^>]*class="[^"]*\bfigure-legend\b[^"]*"[^>]*>(.*?)</div>', b_masked, re.DOTALL | re.IGNORECASE):
        inner = re.sub(r"<[^>]+>", "", lm.group(1)).strip()
        if not inner:
            lineno = _offset_to_line(b_masked, lm.start(), body_start_line)
            findings.append(Finding(
                category="md_html",
                rule="malformed_semantic_tag",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message='<div class="figure-legend"> is empty',
            ))

    return findings


# ---------------------------------------------------------------------------
# Check 3: Typography, Punctuation & Chinese Proofreading Hygiene
# ---------------------------------------------------------------------------

# Grammatical particles / function chars that are almost never validly duplicated
DUP_PARTICLE_RE = re.compile(
    r"(的的|了了|在在|是是|为为|与与|和和|中中|不不|将将|被被|把把|从从|对对|向向|于于|"
    r"而而|且且|或或|但但|因因|所所|以以|之之|其其|也也|都都|就就|又又|再再|很很|更更|最最|该该|此此|这这|那那)"
)

# Verified legitimate Chinese idioms & cross-word collocations containing doubled particles
DUP_WHITELIST_CONTEXTS = (
    "认为为什么",
    "目的的",
    "参与与",
    "在在线",
    "实实在在",
    "因为为了",
    "对对外",
    "行为为",
    "不了了之",
    "大是大非",
    "实事求是",
    "不知不觉",
    "自以为是",
    "总和和",
    "中和和",
    "温和和",
    "高中中",
    "初中中",
    "发展中中",
    "其中中",
    "相对对",
    "绝对对",
    "面对对",
    "反对对",
    "方向向",
    "倾向向",
    "趋向向",
    "等于于",
    "大于于",
    "小于于",
    "高于于",
    "低于于",
    "位于于",
    "属于于",
    "所以以",
    "得以以",
    "加以以",
    "予以以",
    "由于于",
    "鉴于于",
    "基于于",
    "关于于",
    "对于于",
    "与之之",
    "在其其",
    "使其其",
    "可以以",
    "交易所所",
    "成因因",
)

DUP_WORD_RE = re.compile(r"([\u4e00-\u9fff]{2,3})\1")
DUP_WORD_WHITELIST = {
    "一步一步", "一点一点", "一年一年", "一天一天", "一代一代", "一层一层", "一项一项",
    "一个一个", "一次一次", "一种一种", "一家一家", "研究研究", "讨论讨论", "思考思考",
    "计算计算", "分析分析", "比较比较", "考虑考虑", "休息休息", "活动活动", "检查检查",
    "越来越", "可口可乐", "乒乓", "人每人每", "一对一对", "想一想一",
}

YIZHU_BAD_RE = re.compile(r"(?:［\s*译注|译注\s*］|\[\s*译注\s*:|【\s*译注|（\s*译注|\(\s*译注)")
YIZHU_OPEN_RE = re.compile(r"\[译注：")

HALFWIDTH_ADJ_CJK_RE = re.compile(r"[\u4e00-\u9fff][,;:?!()]|[,;:?!()][\u4e00-\u9fff]")
STRAIGHT_QUOTE_CJK_RE = re.compile(r'[\u4e00-\u9fff]"|"[\u4e00-\u9fff]|[\u4e00-\u9fff]\'|\'[\u4e00-\u9fff]')


def _mask_tag_keep_space_and_newlines(match: re.Match) -> str:
    """Replace HTML tag with space + preserved newlines so adjacent cells/tags never glue together."""
    s = match.group(0)
    nls = s.count("\n")
    return (" " + "\n" * nls) if nls else " "


def _mask_prose_for_typography(aligned_ext: str) -> str:
    """Strip code, references, HTML tags, link destinations, URLs, math tokens while preserving newlines."""
    s = re.sub(r'<section\s+class="references"[^>]*>.*?</section>', _mask_keep_newlines, aligned_ext, flags=re.DOTALL | re.IGNORECASE)
    s = re.sub(r"```.*?```", _mask_keep_newlines, s, flags=re.DOTALL)
    s = re.sub(r"`[^`]+`", _mask_keep_newlines, s)
    s = re.sub(r"@@MATHTOK_\d{6}@@", " ", s)
    # Strip HTML tags FIRST (inserting space) so tags/attributes never merge with URLs or adjacent cells!
    s = re.sub(r"<[^>]+>", _mask_tag_keep_space_and_newlines, s)
    s = re.sub(r"\]\([^)]+\)", "]", s)
    s = re.sub(r"\{#[^}]+\}", " ", s)
    # Stop URL stripping before closing CJK punctuation (）, 》, ”, ’, ，, 。, ；, ])
    s = re.sub(r"https?://[^\s）)》”’>,;\]】]+", " ", s)
    return s


def check_typography_on_module(
    mod: Dict[str, Any],
    zh_meta: Dict[str, Any],
    en_body: str,
    zh_body: str,
    body_start_line: int,
    aligned_ext: str,
    media_cat_by_mod_file: Dict[Tuple[str, str], str],
    media_cat_by_file: Dict[str, str],
) -> Tuple[List[Finding], List[Tuple[str, str, int]], List[Tuple[str, str, int]]]:
    """Return (findings, figure_numbers_in_module, table_numbers_in_module)."""
    findings: List[Finding] = []
    mid = mod["module_id"]
    cslug = mod["chapter_slug"]
    slc = CHAPTER_TO_SLICE.get(cslug, "")
    rel_file = mod["zh_path"]

    # 3a. Frontmatter lang: "zh-CN" parity
    lang_val = str(zh_meta.get("lang", "")).strip()
    if lang_val != "zh-CN":
        findings.append(Finding(
            category="typography",
            rule="frontmatter_lang",
            severity="ERROR",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            line=1,
            message=f"Frontmatter lang should be 'zh-CN', got {lang_val!r}",
            suggestion='Set `lang: "zh-CN"` in YAML frontmatter.',
        ))

    prose = _mask_prose_for_typography(aligned_ext)

    # 3b. Straight ASCII quotes in Chinese prose
    for rel_ln, line in enumerate(prose.splitlines()):
        lineno = body_start_line + rel_ln
        if not line.strip():
            continue

        # Direct CJK-adjacent ' or "
        found_line_sq = False
        for qm in STRAIGHT_QUOTE_CJK_RE.finditer(line):
            findings.append(Finding(
                category="typography",
                rule="straight_quote",
                severity="WARN",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message=f"Straight ASCII quote adjacent to Chinese text: {qm.group(0)!r}",
                snippet=_clip(line[max(0, qm.start() - 20): qm.end() + 20], 120),
                suggestion="Use Chinese curly quotes “...” or ‘...’.",
            ))
            found_line_sq = True

        # Also check straight double-quote pairs "..." inside Chinese sentences (e.g. （"On Computable Numbers..."）)
        if not found_line_sq and '"' in line and CJK_RE.search(line):
            qm = re.search(r'"[^"\n]{1,120}"', line)
            if qm:
                findings.append(Finding(
                    category="typography",
                    rule="straight_quote",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Straight ASCII double quotes inside Chinese prose: {_clip(qm.group(0), 60)!r}",
                    snippet=_clip(line[max(0, qm.start() - 20): qm.end() + 20], 140),
                    suggestion="Use Chinese curly quotes “...” for consistent typography.",
                ))

        # 3c. Half-width punctuation adjacent to CJK
        for pm in HALFWIDTH_ADJ_CJK_RE.finditer(line):
            ctx = line[max(0, pm.start() - 10): pm.end() + 10]
            # Whitelist genuine token-internal notations
            if any(tok in ctx for tok in ("401(k)", "501(c)", "译注:", "http:", "https:", "doc:")):
                continue
            # Whitelist math function notation like f(x) or P(Q) if parens only wrap ASCII? Here one side is CJK!
            findings.append(Finding(
                category="typography",
                rule="halfwidth_punct",
                severity="WARN",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message=f"Half-width punctuation adjacent to Chinese text: {pm.group(0)!r}",
                snippet=_clip(line[max(0, pm.start() - 20): pm.end() + 25], 120),
                suggestion="Use fullwidth Chinese punctuation (，；：？！（）) in Chinese prose.",
            ))

        # 3d. Duplicated Chinese grammatical particles & duplicated 2-3 char words
        for dm in DUP_PARTICLE_RE.finditer(line):
            win = line[max(0, dm.start() - 4): dm.end() + 4]
            if any(wl in win for wl in DUP_WHITELIST_CONTEXTS):
                continue
            findings.append(Finding(
                category="typography",
                rule="dup_cjk_char",
                severity="WARN",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message=f"Possible accidental duplicated Chinese character '{dm.group(1)}'",
                snippet=_clip(line[max(0, dm.start() - 15): dm.end() + 15], 100),
                suggestion="Review for typo/stutter duplication.",
            ))

        for wm in DUP_WORD_RE.finditer(line):
            full_dup = wm.group(0)
            if full_dup in DUP_WORD_WHITELIST:
                continue
            # Skip cross-word "A一A一" pattern like 想一想一群 / 一对一对应
            if len(wm.group(1)) == 2 and "一" in wm.group(1):
                continue
            findings.append(Finding(
                category="typography",
                rule="dup_cjk_char",
                severity="WARN",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message=f"Repeated Chinese phrase '{full_dup}'",
                snippet=_clip(line[max(0, wm.start() - 15): wm.end() + 15], 100),
                suggestion="Verify whether repetition is intentional or an accidental duplicate.",
            ))

        # 3e. [译注] bracket/colon consistency
        for ym in YIZHU_BAD_RE.finditer(line):
            findings.append(Finding(
                category="typography",
                rule="yizhu_format",
                severity="WARN",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message=f"Inconsistent [译注] formatting: {ym.group(0)!r}",
                snippet=_clip(line[max(0, ym.start() - 10): ym.end() + 30], 120),
                suggestion="Standardize to `[译注：...]` (ASCII brackets + fullwidth colon).",
            ))
        # Check unclosed [译注： on same paragraph/line
        for ym in YIZHU_OPEN_RE.finditer(line):
            rest = line[ym.end():]
            if "]" not in rest:
                findings.append(Finding(
                    category="typography",
                    rule="yizhu_format",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message="Possibly unclosed `[译注：...` bracket",
                    snippet=_clip(line[ym.start(): ym.start() + 90], 120),
                    suggestion="Ensure `[译注：...]` is closed with ASCII `]`.",
                ))

    # 3f. Unbalanced Chinese quotes / guillemets / fullwidth parens per paragraph (using REAL math-masked prose!)
    para_cursor = 0
    for para in re.split(r"\n\s*\n", prose):
        p_idx = prose.find(para, para_cursor)
        para_cursor = p_idx + len(para) if p_idx != -1 else para_cursor
        p_line = body_start_line + prose[: max(0, p_idx)].count("\n")
        p_clean = para.strip()
        if not p_clean:
            continue
        for op, cl, name in [("“", "”", "curly_quotes"), ("《", "》", "book_title_marks"), ("（", "）", "fullwidth_parens")]:
            c_op = p_clean.count(op)
            c_cl = p_clean.count(cl)
            if c_op != c_cl:
                # Allow list markers a） b） c） 1） 2） where ） appears without opening （
                if op == "（" and c_cl > c_op:
                    list_markers = len(re.findall(r"(?<![A-Za-z0-9])[a-zA-Z0-9]）", p_clean))
                    if c_op == c_cl - list_markers:
                        continue
                findings.append(Finding(
                    category="typography",
                    rule="unbalanced_cjk_punct",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=p_line,
                    message=f"Unbalanced {name}: '{op}' x{c_op} vs '{cl}' x{c_cl}",
                    snippet=_clip(p_clean, 140),
                    suggestion="Check for missing pair or misused prime symbol (e.g., E” instead of $E''$).",
                ))

    # 3g. Figure & Table numbering parity vs source_en + collect for chapter sequential check
    fig_nums: List[Tuple[str, str, int]] = []
    tab_nums: List[Tuple[str, str, int]] = []

    en_figcaps = re.findall(r"<figcaption[^>]*>(.*?)</figcaption>", en_body, re.DOTALL | re.IGNORECASE)
    zh_figcap_matches = list(re.finditer(r"<figcaption[^>]*>(.*?)</figcaption>", zh_body, re.DOTALL | re.IGNORECASE))
    for i, zm in enumerate(zh_figcap_matches):
        zf = re.sub(r"<[^>]+>", "", zm.group(1)).strip()
        lineno = _offset_to_line(zh_body, zm.start(), body_start_line)
        z_num_m = re.search(r"图\s*([A-Z]?\d+(?:\.\d+)?|[A-Z]\.\d+)", zf)
        z_num = z_num_m.group(1) if z_num_m else ""
        if z_num:
            fig_nums.append((z_num, mid, lineno))
        if i < len(en_figcaps):
            ef = re.sub(r"<[^>]+>", "", en_figcaps[i]).strip()
            e_num_m = re.search(r"\bFigure\s+([A-Z]?\d+(?:\.\d+)?|[A-Z]\.\d+)", ef)
            e_num = e_num_m.group(1) if e_num_m else ""
            if e_num != z_num:
                findings.append(Finding(
                    category="typography",
                    rule="fig_table_seq",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Figure number mismatch vs source_en: expected '图 {e_num}', got '图 {z_num}'",
                    snippet=_clip(zf, 120),
                ))

    en_tabcaps = re.findall(r"<caption[^>]*>(.*?)</caption>", en_body, re.DOTALL | re.IGNORECASE)
    zh_tabcap_matches = list(re.finditer(r"<caption[^>]*>(.*?)</caption>", zh_body, re.DOTALL | re.IGNORECASE))
    for i, zm in enumerate(zh_tabcap_matches):
        zt = re.sub(r"<[^>]+>", "", zm.group(1)).strip()
        lineno = _offset_to_line(zh_body, zm.start(), body_start_line)
        z_num_m = re.search(r"表\s*([A-Z]?\d+(?:\.\d+)?|[A-Z]\.\d+)", zt)
        z_num = z_num_m.group(1) if z_num_m else ""
        if z_num:
            tab_nums.append((z_num, mid, lineno))
        if i < len(en_tabcaps):
            et = re.sub(r"<[^>]+>", "", en_tabcaps[i]).strip()
            e_num_m = re.search(r"\bTable\s+([A-Z]?\d+(?:\.\d+)?|[A-Z]\.\d+)", et)
            e_num = e_num_m.group(1) if e_num_m else ""
            if e_num != z_num:
                findings.append(Finding(
                    category="typography",
                    rule="fig_table_seq",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Table number mismatch vs source_en: expected '表 {e_num}', got '表 {z_num}'",
                    snippet=_clip(zt, 120),
                ))

    # 3h. Missing or empty <div class="figure-legend"> on non-photo figures per media_catalog.json
    for fm in re.finditer(r"<figure\b([^>]*)>(.*?)</figure>", zh_body, re.DOTALL | re.IGNORECASE):
        attrs, inner = fm.group(1), fm.group(2)
        # Skip interactive FRED iframe embeds (no raster image)
        if "interactive-embed" in attrs.lower() or "<iframe" in inner.lower():
            continue
        im = re.search(r'<img\b[^>]*\bsrc="[^"]*/([^"/]+)"', inner, re.IGNORECASE)
        if not im:
            continue
        fname = im.group(1)
        cat = media_cat_by_mod_file.get((mid, fname)) or media_cat_by_file.get(fname, "unknown")
        if cat == "photo":
            continue
        leg_m = re.search(r'<div\b[^>]*class="[^"]*\bfigure-legend\b[^"]*"[^>]*>(.*?)</div>', inner, re.DOTALL | re.IGNORECASE)
        lineno = _offset_to_line(zh_body, fm.start(), body_start_line)
        if not leg_m:
            sev = "ERROR" if cat == "l1_data_chart" else "WARN"
            findings.append(Finding(
                category="typography",
                rule="missing_figure_legend",
                severity=sev,
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                line=lineno,
                message=f"Missing <div class=\"figure-legend\"> on non-photo figure {fname} (category={cat})",
                suggestion="Add Chinese <div class=\"figure-legend\"> per STYLE_GUIDE.md §7.3–7.4.",
            ))
        else:
            leg_txt = re.sub(r"<[^>]+>", "", leg_m.group(1)).strip()
            if len(leg_txt) < 8:
                findings.append(Finding(
                    category="typography",
                    rule="missing_figure_legend",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Empty or trivial <div class=\"figure-legend\"> on {fname} (category={cat})",
                    snippet=_clip(leg_txt, 80),
                ))

    return findings, fig_nums, tab_nums


def check_chapter_fig_table_sequences(
    chapter_figs: Dict[str, List[Tuple[str, str, int, str]]],
    chapter_tabs: Dict[str, List[Tuple[str, str, int, str]]],
) -> List[Finding]:
    """Verify sequential numbering of 图 X.Y and 表 X.Y across each chapter."""
    findings: List[Finding] = []

    def _parse_seq(num_str: str) -> Optional[Tuple[str, int]]:
        m = re.match(r"^([A-Z]?\d+)\.(\d+)$", num_str)
        if m:
            return (m.group(1), int(m.group(2)))
        m2 = re.match(r"^([A-Z])(\d+)$", num_str)
        if m2:
            return (m2.group(1), int(m2.group(2)))
        return None

    for label, store in (("图", chapter_figs), ("表", chapter_tabs)):
        for cslug, entries in store.items():
            slc = CHAPTER_TO_SLICE.get(cslug, "")
            prev_prefix: Optional[str] = None
            prev_n: Optional[int] = None
            seen_nums: Set[str] = set()
            for num_str, mid, lineno, rel_file in entries:
                if num_str in seen_nums:
                    findings.append(Finding(
                        category="typography",
                        rule="fig_table_seq",
                        severity="WARN",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        line=lineno,
                        message=f"Duplicate caption number '{label} {num_str}' within {cslug}",
                    ))
                seen_nums.add(num_str)
                parsed = _parse_seq(num_str)
                if parsed:
                    pref, n = parsed
                    if prev_prefix == pref and prev_n is not None and n != prev_n + 1:
                        findings.append(Finding(
                            category="typography",
                            rule="fig_table_seq",
                            severity="INFO",
                            file=rel_file,
                            module_id=mid,
                            chapter_slug=cslug,
                            slice=slc,
                            line=lineno,
                            message=f"Non-sequential '{label} {num_str}' after '{label} {prev_prefix}.{prev_n}' in {cslug} (verify vs OpenStax source)",
                        ))
                    prev_prefix, prev_n = pref, n
    return findings


# ---------------------------------------------------------------------------
# Check 4: Cross-Chapter Consistency & Economics Red-Line Audit
# ---------------------------------------------------------------------------

UNAMBIGUOUS_REDLINES: List[Tuple[re.Pattern, str, str]] = [
    (re.compile(r"粘性"), "粘性", "黏性 (STYLE_GUIDE.md §3)"),
    (re.compile(r"死重损失|净重损失"), "死重损失/净重损失", "无谓损失"),
    (re.compile(r"价格需求弹性"), "价格需求弹性", "需求价格弹性"),
    (re.compile(r"价格供给弹性"), "价格供给弹性", "供给价格弹性"),
    (re.compile(r"真实\s*(?:GDP|国内生产总值|利率|工资|汇率|产出|收入|价格|回报|收益率|消费|投资|余额|货币)"), "真实 + 宏观/价格变量", "实际... (STYLE_GUIDE.md §3)"),
    (re.compile(r"价格天花板"), "价格天花板", "价格上限"),
    (re.compile(r"价格地板"), "价格地板", "价格下限"),
    (re.compile(r"机遇成本"), "机遇成本", "机会成本"),
    (re.compile(r"下沉成本"), "下沉成本", "沉没成本"),
    (re.compile(r"规模失调"), "规模失调", "规模不经济"),
    (re.compile(r"排挤效应|拥挤效应"), "排挤/拥挤效应", "挤出效应"),
    (re.compile(r"反向选择"), "反向选择", "逆向选择"),
    (re.compile(r"伦理危机"), "伦理危机", "道德风险"),
    (re.compile(r"僵硬工资"), "僵硬工资", "黏性工资"),
    (re.compile(r"其余相等"), "其余相等", "其他条件不变"),
    (re.compile(r"相对优势"), "相对优势", "比较优势"),
    (re.compile(r"公益品"), "公益品", "公共物品"),
]

CONSISTENCY_VARIANTS: List[Tuple[re.Pattern, str, str, str]] = [
    # (regex, variant_label, canonical_label, default_severity)
    (re.compile(r"凯恩斯视角"), "凯恩斯视角", "凯恩斯主义视角", "WARN"),
    (re.compile(r"新古典视角"), "新古典视角", "新古典主义视角", "WARN"),
    (re.compile(r"厂商"), "厂商", "企业", "WARN"),
    (re.compile(r"消费者物价指数"), "消费者物价指数", "消费者价格指数", "WARN"),
    (re.compile(r"生产者物价指数"), "生产者物价指数", "生产者价格指数", "WARN"),
    (re.compile(r"联储局"), "联储局", "美联储", "WARN"),
    (re.compile(r"劳动统计局"), "劳动统计局", "劳工统计局", "WARN"),
    (re.compile(r"经济分析署"), "经济分析署", "经济分析局", "WARN"),
    (re.compile(r"国会预算局"), "国会预算局", "国会预算办公室", "WARN"),
    (re.compile(r"菲利浦斯曲线"), "菲利浦斯曲线", "菲利普斯曲线", "WARN"),
    (re.compile(r"凯因斯"), "凯因斯", "凯恩斯", "WARN"),
    (re.compile(r"亚当斯密"), "亚当斯密", "亚当·斯密", "WARN"),
    (re.compile(r"大卫李嘉图"), "大卫李嘉图", "大卫·李嘉图", "WARN"),
    (re.compile(r"折现现值"), "折现现值", "贴现现值", "WARN"),
]

MILLION_NUM_RE = re.compile(r"(?<![A-Za-z0-9.])\d+(?:,\d{3})*(?:\.\d+)?\s*百万(?!分之)")
BILLION_NUM_RE = re.compile(r"(?<![A-Za-z0-9.])\d+(?:,\d{3})*(?:\.\d+)?\s*十亿(?!分之)")
FX_CHAPTERS = {"ch23", "ch29", "ch33", "ch34"}
FX_CONTEXT_RE = re.compile(r"(?:汇率|外汇|美元|欧元|日元|比索|英镑|货币贬值|货币升值|本币|外币)")

# Track book-wide variant counts for executive summary
TALLY_TERMS = [
    ("企业", re.compile(r"企业")),
    ("厂商", re.compile(r"厂商")),
    ("黏性", re.compile(r"黏性")),
    ("粘性", re.compile(r"粘性")),
    ("无谓损失", re.compile(r"无谓损失")),
    ("死重损失", re.compile(r"死重损失")),
    ("需求价格弹性", re.compile(r"需求价格弹性")),
    ("价格需求弹性", re.compile(r"价格需求弹性")),
    ("凯恩斯主义视角", re.compile(r"凯恩斯主义视角")),
    ("凯恩斯视角", re.compile(r"凯恩斯视角")),
    ("新古典主义视角", re.compile(r"新古典主义视角")),
    ("新古典视角", re.compile(r"新古典视角")),
    ("实际 GDP", re.compile(r"实际\s*GDP")),
    ("真实 GDP", re.compile(r"真实\s*GDP")),
    ("消费者价格指数", re.compile(r"消费者价格指数")),
    ("消费者物价指数", re.compile(r"消费者物价指数")),
    ("边际收益", re.compile(r"边际收益")),
    ("边际收入", re.compile(r"边际收入")),
    ("N 百万", MILLION_NUM_RE),
    ("N 十亿", BILLION_NUM_RE),
]


def check_consistency_on_module(
    mod: Dict[str, Any],
    en_body: str,
    zh_body: str,
    body_start_line: int,
    aligned_ext: str,
    variant_tally: Dict[str, Counter],
) -> List[Finding]:
    findings: List[Finding] = []
    mid = mod["module_id"]
    cslug = mod["chapter_slug"]
    slc = CHAPTER_TO_SLICE.get(cslug, "")
    rel_file = mod["zh_path"]

    # Exclude references section from terminology/unit scans
    zh_no_ref = re.sub(r'<section\s+class="references"[^>]*>.*?</section>', _mask_keep_newlines, zh_body, flags=re.DOTALL | re.IGNORECASE)
    en_no_ref = re.sub(r'<section\s+class="references"[^>]*>.*?</section>', "", en_body, flags=re.DOTALL | re.IGNORECASE)

    # Update book-wide tally
    for label, rx in TALLY_TERMS:
        cnt = len(rx.findall(zh_no_ref))
        if cnt:
            variant_tally[slc][label] += cnt

    # Line-by-line scan (keeping HTML attributes like alt="" too, because alt text is visible to screen readers & QA!)
    for rel_ln, line in enumerate(zh_no_ref.splitlines()):
        lineno = body_start_line + rel_ln
        if not line.strip():
            continue

        # 4a. Unambiguous red-line forbidden terms
        for rx, bad_label, good_label in UNAMBIGUOUS_REDLINES:
            for m in rx.finditer(line):
                findings.append(Finding(
                    category="consistency",
                    rule="redline_term",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Economics red-line mistranslation '{m.group(0)}' ({bad_label})",
                    snippet=_clip(line[max(0, m.start() - 20): m.end() + 25], 130),
                    suggestion=f"Replace with canonical term: {good_label}.",
                ))

        # Context-sensitive "真实价值": only warn if EN mentions "real value" (not "true value")
        for m in re.finditer(r"真实价值", line):
            if re.search(r"\breal\s+value\b", en_no_ref, re.I):
                findings.append(Finding(
                    category="consistency",
                    rule="redline_term",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message="Found '真实价值' in module containing English 'real value' (verify vs '实际价值')",
                    snippet=_clip(line[max(0, m.start() - 20): m.end() + 25], 130),
                    suggestion="Use '实际价值' for inflation-adjusted real value; '真实价值' is only for 'true value'.",
                ))

        # Context-sensitive "边际收入": only warn if EN mentions "marginal revenue"
        for m in re.finditer(r"边际收入", line):
            if re.search(r"\bmarginal\s+revenue\b", en_no_ref, re.I):
                findings.append(Finding(
                    category="consistency",
                    rule="term_variant",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message="Found '边际收入' in module containing 'marginal revenue' (canonical is '边际收益')",
                    snippet=_clip(line[max(0, m.start() - 20): m.end() + 25], 130),
                    suggestion="Use '边际收益' for marginal revenue; '边际收入' is only for marginal income.",
                ))

        # 4b. Cross-chapter variant drift
        for rx, bad_label, good_label, sev in CONSISTENCY_VARIANTS:
            for m in rx.finditer(line):
                eff_sev = sev
                # Explicit definitional gloss like "（又称厂商或公司）" in ch07 is informational
                if bad_label == "厂商" and re.search(r"又称.*厂商", line[max(0, m.start() - 8): m.end() + 6]):
                    eff_sev = "INFO"
                findings.append(Finding(
                    category="consistency",
                    rule="term_variant",
                    severity=eff_sev,
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Cross-chapter variant '{m.group(0)}' (book canonical is '{good_label}')",
                    snippet=_clip(line[max(0, m.start() - 20): m.end() + 25], 130),
                    suggestion=f"Standardize to '{good_label}' for cross-chapter consistency.",
                ))

        # 4c. Unit style: N 百万 / N 十亿 (STYLE_GUIDE.md §4.1)
        for rx, unit_name, rule_name, sug in (
            (MILLION_NUM_RE, "百万", "unit_style_million", "Convert >= 1 million to 万/亿 per STYLE_GUIDE.md §4.1 (e.g. 4.7 million -> 470 万, 262 million -> 2.62 亿)."),
            (BILLION_NUM_RE, "十亿", "unit_style_billion", "Convert billion in prose to 亿/万亿 per STYLE_GUIDE.md §4.1 (e.g. 2.5 billion -> 25 亿, 20,000 billion -> 20 万亿)."),
        ):
            for m in rx.finditer(line):
                ctx_before = line[max(0, m.start() - 24): m.start()]
                ctx_full = line[max(0, m.start() - 24): m.end() + 24]
                # Skip explicit table unit header notations like "单位：十亿美元"
                if re.search(r"单位[：:]\s*$", ctx_before):
                    continue
                # Classify parenthetical dual equivalence or [译注] as INFO; standalone prose/alt as WARN
                is_dual_or_note = bool(
                    re.search(r"[（(](?:即\s*)?$", ctx_before)
                    or re.search(r"亿[^，。；]{0,12}[（(]", ctx_before)
                    or re.search(r"万[^，。；]{0,12}[（(]", ctx_before)
                    or "[译注：" in line[: m.start()] and "]" not in line[line[: m.start()].rfind("[译注："): m.start()]
                )
                eff_sev = "INFO" if is_dual_or_note else "WARN"
                findings.append(Finding(
                    category="consistency",
                    rule=rule_name,
                    severity=eff_sev,
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Numeric '{m.group(0)}' uses '{unit_name}' instead of standard 万/亿/万亿 ({'parenthetical/note' if is_dual_or_note else 'primary prose/alt'})",
                    snippet=_clip(ctx_full, 130),
                    suggestion=sug,
                ))

        # 4d. FX/currency depreciation vs capital 折旧 mixup
        for m in re.finditer(r"折旧", line):
            win = line[max(0, m.start() - 60): m.end() + 60]
            if cslug in FX_CHAPTERS or FX_CONTEXT_RE.search(win):
                # Allow if EN clearly discusses capital depreciation / GNP-NNP / fixed capital
                if not re.search(r"\b(?:capital\s+depreciation|depreciation\s+of\s+(?:capital|equipment|machinery|physical)|consumption\s+of\s+fixed\s+capital|NNP)\b", en_no_ref, re.I):
                    findings.append(Finding(
                        category="consistency",
                        rule="fx_depreciation_mixup",
                        severity="ERROR" if cslug in FX_CHAPTERS else "WARN",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        line=lineno,
                        message=f"Found '折旧' in FX/currency context ({cslug}) — currency depreciation must be '贬值'",
                        snippet=_clip(win, 140),
                        suggestion="Use '贬值' for currency depreciation; reserve '折旧' strictly for physical capital depreciation.",
                    ))

    # 4e. Module-level deficit vs debt parity check
    en_def = len(re.findall(r"\bdeficits?\b", en_no_ref, re.I))
    en_debt = len(re.findall(r"\bdebts?\b", en_no_ref, re.I))
    zh_def = len(re.findall(r"赤字|逆差", zh_no_ref))
    zh_debt = len(re.findall(r"债务|负债|国债|公债|外债|欠债|债台", zh_no_ref))
    if en_def >= 3 and zh_def < en_def * 0.55:
        findings.append(Finding(
            category="consistency",
            rule="deficit_debt_mixup",
            severity="WARN",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            message=f"Possible deficit/debt mixup: EN 'deficit'={en_def} vs ZH '赤字/逆差'={zh_def} (EN 'debt'={en_debt}, ZH '债务*'={zh_debt})",
            suggestion="Verify every 'deficit' is translated as 赤字/逆差 and not conflated with 债务.",
        ))
    if en_debt >= 3 and zh_debt < en_debt * 0.55:
        findings.append(Finding(
            category="consistency",
            rule="deficit_debt_mixup",
            severity="WARN",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            message=f"Possible deficit/debt mixup: EN 'debt'={en_debt} vs ZH '债务*'={zh_debt} (EN 'deficit'={en_def}, ZH '赤字/逆差'={zh_def})",
            suggestion="Verify every 'debt' is translated as 债务/国债/负债 and not conflated with 赤字.",
        ))

    # 4f. Percentage points vs 百分点 parity
    en_pp = len(re.findall(r"\bpercentage\s+points?\b", en_no_ref, re.I))
    zh_pp = len(re.findall(r"百分点", zh_no_ref))
    if en_pp > zh_pp:
        findings.append(Finding(
            category="consistency",
            rule="pct_points_parity",
            severity="WARN",
            file=rel_file,
            module_id=mid,
            chapter_slug=cslug,
            slice=slc,
            message=f"EN 'percentage point(s)' appears {en_pp}x but ZH '百分点' appears only {zh_pp}x",
            suggestion="Ensure 'percentage points' is translated as '个百分点', never '%'.",
        ))

    # 4g. Disinflation vs deflation red-line check
    if re.search(r"\bdisinflation\b", en_no_ref, re.I):
        if not re.search(r"反通货膨胀|通胀回落|通胀率下降|反通胀", zh_no_ref):
            findings.append(Finding(
                category="consistency",
                rule="disinflation_check",
                severity="ERROR",
                file=rel_file,
                module_id=mid,
                chapter_slug=cslug,
                slice=slc,
                message="Source mentions 'disinflation' but ZH lacks '反通货膨胀/通胀回落' (possible deflation conflation)",
                suggestion="Translate 'disinflation' as '反通货膨胀（通胀回落）', never '通货紧缩'.",
            ))

    return findings


# ---------------------------------------------------------------------------
# Check 5: Deep Table Cell & Paragraph Numeric / Length Parity Audit
# ---------------------------------------------------------------------------

class TableCellExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: List[Dict[str, Any]] = []
        self._t: Optional[Dict[str, Any]] = None
        self._sec = "tbody"
        self._row: Optional[List[Tuple[str, int]]] = None
        self._cell: Optional[List[str]] = None
        self._cell_line: int = 0

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        ad = {k.lower(): (v or "") for k, v in attrs}
        if t == "table":
            self._t = {"id": ad.get("id", ""), "line": self.getpos()[0], "thead": [], "tbody": []}
            self.tables.append(self._t)
            self._sec = "tbody"
        elif t in ("thead", "tbody") and self._t is not None:
            self._sec = t
        elif t == "tr" and self._t is not None:
            self._row = []
            self._t[self._sec].append(self._row)
        elif t in ("th", "td") and self._row is not None:
            self._cell = []
            self._cell_line = self.getpos()[0]

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "table":
            self._t = None
        elif t == "tr":
            self._row = None
        elif t in ("th", "td") and self._cell is not None and self._row is not None:
            self._row.append(("".join(self._cell).strip(), self._cell_line))
            self._cell = None

    def handle_data(self, data: str) -> None:
        if self._cell is not None:
            self._cell.append(data)


EN_MONTH_MAP = {
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8,
    "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12,
}
EN_SMALL_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5,
    "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10,
}
EN_SINGULAR_UNITS_RE = re.compile(
    r"^\s*(?:a\s+|an\s+|per\s+)?(?:pound|gallon|dozen|loaf|ton|bushel|bar|bottle|cup|box|bag|pair|quart|pint|ounce|liter|kilogram|hour|day|week|month|year|unit)\b",
    re.I,
)
EN_MAG_CELL_RE = re.compile(
    r"([-\u2212])?\s*\$?\s*(\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)\s*(trillion|billion|million|thousand)\b",
    re.I,
)
ZH_MAG_CELL_RE = re.compile(
    r"([-\u2212])?\s*\$?\s*(\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)\s*(万亿|十亿|百万|亿|万|千)"
)
CELL_NUM_RE = re.compile(
    r"(?<![A-Za-z0-9_.])([-\u2212])?\s*\$?\s*(\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)(?![0-9_])"
)
EN_MULT = {"thousand": 1e3, "million": 1e6, "billion": 1e9, "trillion": 1e12}
ZH_MULT = {"千": 1e3, "万": 1e4, "百万": 1e6, "亿": 1e8, "十亿": 1e9, "万亿": 1e12}


def _expand_abbrev_year_ranges(text: str) -> str:
    """Expand '1960–61' or '1986-94' to '1960-1961' so year parity works cleanly."""
    def _repl(m: re.Match) -> str:
        century = m.group(1)[:2]
        return f"{m.group(1)}-{century}{m.group(2)}"
    return re.sub(r"\b((?:18|19|20)\d{2})\s*[–—-]\s*(\d{2})\b", _repl, text)


def _extract_cell_numbers(text: str, is_zh: bool) -> List[float]:
    s = text.replace("\u2212", "-").replace("–", "-").replace("—", "-").replace("{,}", ",")
    if not is_zh:
        s = _expand_abbrev_year_ranges(s)
    if is_zh:
        s = re.sub(r"\[译注[：:][^\]]*\]", "", s)
        # Strip pure ASCII parenthetical bilingual glosses like （Standard & Poor's 500）
        s = re.sub(r"（[A-Za-z0-9\s'’&.,:/()\-]+）", "", s)
        # Strip parenthetical dual magnitude equivalents like （262.029 百万） or （162.052 百万，61.8%） keeping %
        s = re.sub(r"（(\d+(?:,\d{3})*(?:\.\d+)?)\s*(?:百万|十亿)(?=[），,])", "（", s)
    s = re.sub(r"https?://\S+", "", s)
    s = re.sub(r"\\text\{([^{}]*)\}", r"\1", s)
    s = s.replace(r"\$", "$").replace(r"\%", "%")

    vals: List[float] = []
    rx = ZH_MAG_CELL_RE if is_zh else EN_MAG_CELL_RE
    mult = ZH_MULT if is_zh else EN_MULT

    def _sub_mag(m: re.Match) -> str:
        sign = -1.0 if m.group(1) else 1.0
        unit_key = m.group(3) if is_zh else m.group(3).lower()
        vals.append(sign * float(m.group(2).replace(",", "")) * mult[unit_key])
        return " "

    s = rx.sub(_sub_mag, s)
    if is_zh:
        for pat, val in ((r"每千(?![万亿])", 1000.0), (r"每百万", 1e6), (r"每十万", 1e5), (r"每万", 1e4)):
            if re.search(pat, s):
                s = re.sub(pat, lambda _: (vals.append(val) or " "), s)

    for m in CELL_NUM_RE.finditer(s):
        sign = -1.0 if m.group(1) else 1.0
        # If '-' directly follows a digit or letter/close-paren (e.g. "2008-2009", "10-20"), it's a range dash, not a negative sign
        if m.group(1) and m.start() > 0 and re.match(r"[0-9A-Za-z)）]", s[m.start() - 1]):
            sign = 1.0
        raw = m.group(2).replace(",", "")
        try:
            vals.append(sign * float(raw))
        except ValueError:
            pass
    return vals


def _compare_table_cell(ce: str, cz: str) -> Tuple[str, List[float], List[float]]:
    """Return (status: 'ok'|'errata_note'|'mismatch', missing_en_nums, extra_zh_nums)."""
    has_errata = bool(re.search(r"\[译注[：:][^\]]*(?:误印|有误|笔误|应为|实为|勘误)", cz))
    ev = _extract_cell_numbers(ce, is_zh=False)
    zv = _extract_cell_numbers(cz, is_zh=True)

    en_opt: List[float] = []
    for w in re.findall(r"\b[A-Za-z]+\b", ce.lower()):
        if w in EN_MONTH_MAP:
            en_opt.append(float(EN_MONTH_MAP[w]))
        elif w in EN_SMALL_WORDS:
            en_opt.append(float(EN_SMALL_WORDS[w]))
    if EN_SINGULAR_UNITS_RE.match(ce):
        en_opt.append(1.0)
    # Also allow index/brand numbers referenced in prose explanation (e.g. Wilshire "5000")
    for qn in re.findall(r"“(\d{3,6})”", cz):
        en_opt.append(float(qn))

    rem_z = list(zv)
    missing_en: List[float] = []
    for x in ev:
        hit = -1
        for i, z in enumerate(rem_z):
            if (x == 0 and z == 0) or (x != 0 and abs(x - z) / max(abs(x), 1e-9) <= 0.002):
                hit = i
                break
        if hit != -1:
            rem_z.pop(hit)
        else:
            missing_en.append(x)

    extra_z: List[float] = []
    rem_opt = list(en_opt)
    for z in rem_z:
        hit = -1
        for i, o in enumerate(rem_opt):
            if abs(z - o) < 1e-6:
                hit = i
                break
        if hit != -1:
            rem_opt.pop(hit)
        else:
            extra_z.append(z)

    if not missing_en and not extra_z:
        return "ok", [], []
    if has_errata:
        return "errata_note", missing_en, extra_z
    return "mismatch", missing_en, extra_z


def _split_heading_sections(body: str) -> List[Tuple[str, str, int]]:
    """Split markdown body into (heading, content, rel_start_line) anchored by headings."""
    b = re.sub(r'<section\s+class="references"[^>]*>.*?</section>', _mask_keep_newlines, body, flags=re.DOTALL | re.IGNORECASE)
    matches = list(re.finditer(r"(?m)^(#{1,6}\s+.*)$", b))
    secs: List[Tuple[str, str, int]] = []
    if not matches:
        return [("INTRO", b, 0)]
    secs.append(("INTRO", b[: matches[0].start()], 0))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(b)
        rel_ln = b[: m.start()].count("\n")
        secs.append((m.group(1).strip(), b[m.end(): end], rel_ln))
    return secs


def _extract_prose_paragraphs_with_lines(sec_text: str, sec_rel_line: int) -> List[Tuple[str, int]]:
    t = re.sub(r"<figure\b[^>]*>.*?</figure>", _mask_keep_newlines, sec_text, flags=re.DOTALL | re.IGNORECASE)
    t = re.sub(r"<table\b[^>]*>.*?</table>", _mask_keep_newlines, t, flags=re.DOTALL | re.IGNORECASE)
    t = re.sub(r"<dl\b[^>]*>.*?</dl>", _mask_keep_newlines, t, flags=re.DOTALL | re.IGNORECASE)
    t = re.sub(r"\$\$.*?\$\$", _mask_keep_newlines, t, flags=re.DOTALL)
    paras: List[Tuple[str, int]] = []
    cursor = 0
    for chunk in re.split(r"\n\s*\n", t):
        pos = t.find(chunk, cursor)
        cursor = pos + len(chunk) if pos != -1 else cursor
        c = chunk.strip()
        if not c or c.startswith((":::", "#", "{#", "<div", "</div", "<details", "</details", "<summary", "<section", "</section", "<!--")):
            continue
        # Skip standalone translator note paragraphs
        if re.match(r"^\[译注[：:].*\]$", c, re.DOTALL):
            continue
        plain = re.sub(r"\[译注[：:][^\]]*\]", "", c)
        plain = re.sub(r"<[^>]+>", "", plain)
        plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", plain)
        plain = re.sub(r"\s+", " ", plain).strip()
        if len(plain) >= 20:
            ln = sec_rel_line + t[: max(0, pos)].count("\n")
            paras.append((plain, ln))
    return paras


def check_tables_and_paragraphs_on_module(
    mod: Dict[str, Any],
    en_body: str,
    zh_body: str,
    body_start_line: int,
) -> Tuple[List[Finding], int]:
    """Return (findings, table_cells_checked)."""
    findings: List[Finding] = []
    mid = mod["module_id"]
    cslug = mod["chapter_slug"]
    slc = CHAPTER_TO_SLICE.get(cslug, "")
    rel_file = mod["zh_path"]

    # 5a. Deep per-cell HTML <table> numeric parity
    pe, pz = TableCellExtractor(), TableCellExtractor()
    pe.feed(en_body)
    pz.feed(zh_body)

    cells_checked = 0
    for ti, (te, tz) in enumerate(zip(pe.tables, pz.tables), start=1):
        tid = te["id"] or f"table#{ti}"
        # Check whether a [译注] mentioning errata appears right after this table in zh_body
        tab_end_m = re.search(rf'<table\b[^>]*id="{re.escape(te["id"])}"[^>]*>.*?</table>(.{{0,320}})', zh_body, re.DOTALL) if te["id"] else None
        post_table_errata = bool(tab_end_m and re.search(r"\[译注[：:][^\]]*(?:误印|有误|笔误|应为|实为|勘误|更正)", tab_end_m.group(1)))

        for sec in ("thead", "tbody"):
            for ri, (re_row, rz_row) in enumerate(zip(te[sec], tz[sec]), start=1):
                for ci, ((ce, _), (cz, cz_line)) in enumerate(zip(re_row, rz_row), start=1):
                    cells_checked += 1
                    status, miss, extra = _compare_table_cell(ce, cz)
                    if status == "ok":
                        continue
                    lineno = body_start_line + cz_line - 1
                    if status == "errata_note" or post_table_errata:
                        findings.append(Finding(
                            category="table_numeric",
                            rule="table_cell_numeric_errata",
                            severity="INFO",
                            file=rel_file,
                            module_id=mid,
                            chapter_slug=cslug,
                            slice=slc,
                            line=lineno,
                            message=f"Table {tid} {sec} r{ri}c{ci}: documented errata adjustment (EN missing={miss}, ZH extra={extra})",
                            snippet=f"EN={_clip(ce, 55)} | ZH={_clip(cz, 55)}",
                        ))
                    else:
                        findings.append(Finding(
                            category="table_numeric",
                            rule="table_cell_numeric_mismatch",
                            severity="ERROR",
                            file=rel_file,
                            module_id=mid,
                            chapter_slug=cslug,
                            slice=slc,
                            line=lineno,
                            message=f"Table {tid} {sec} r{ri}c{ci} numeric mismatch (EN missing={miss}, ZH extra={extra})",
                            snippet=f"EN={_clip(ce, 55)} | ZH={_clip(cz, 55)}",
                            suggestion="Verify table cell value against OpenStax source_en (or add [译注：...] if correcting an upstream OpenStax typo).",
                        ))

    # 5b. Heading-anchored section & paragraph length ratio audit (UTF-8 byte ratio; empirical median ≈ 0.88)
    en_secs = _split_heading_sections(en_body)
    zh_secs = _split_heading_sections(zh_body)
    if len(en_secs) == len(zh_secs):
        for (_, et, _), (zh_h, zt, z_rel_ln) in zip(en_secs, zh_secs):
            ep = _extract_prose_paragraphs_with_lines(et, 0)
            zp = _extract_prose_paragraphs_with_lines(zt, z_rel_ln)
            en_bytes = sum(len(p.encode("utf-8")) for p, _ in ep)
            zh_bytes = sum(len(p.encode("utf-8")) for p, _ in zp)
            if en_bytes >= 220:
                s_ratio = zh_bytes / en_bytes
                if s_ratio < 0.35 or s_ratio > 2.8:
                    findings.append(Finding(
                        category="table_numeric",
                        rule="para_length_ratio",
                        severity="ERROR",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        line=body_start_line + z_rel_ln,
                        message=f"Section '{_clip(zh_h, 40)}' extreme length ratio {s_ratio:.2f}x (EN={en_bytes}B/{len(ep)}p vs ZH={zh_bytes}B/{len(zp)}p)",
                        suggestion="Check for omitted or duplicated sentences/paragraphs in this section.",
                    ))
                elif s_ratio < 0.50 or s_ratio > 2.1:
                    findings.append(Finding(
                        category="table_numeric",
                        rule="para_length_ratio",
                        severity="WARN",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        line=body_start_line + z_rel_ln,
                        message=f"Section '{_clip(zh_h, 40)}' unusual length ratio {s_ratio:.2f}x (EN={en_bytes}B/{len(ep)}p vs ZH={zh_bytes}B/{len(zp)}p)",
                        suggestion="Spot-check section for subtle omission or over-expansion.",
                    ))
            if len(ep) == len(zp):
                for (e_txt, _), (z_txt, z_pln) in zip(ep, zp):
                    eb = len(e_txt.encode("utf-8"))
                    zb = len(z_txt.encode("utf-8"))
                    if eb >= 120:
                        r = zb / eb
                        if r < 0.35 or r > 2.8:
                            findings.append(Finding(
                                category="table_numeric",
                                rule="para_length_ratio",
                                severity="ERROR",
                                file=rel_file,
                                module_id=mid,
                                chapter_slug=cslug,
                                slice=slc,
                                line=body_start_line + z_pln,
                                message=f"Paragraph extreme length ratio {r:.2f}x (EN={eb}B vs ZH={zb}B)",
                                snippet=f"EN={_clip(e_txt, 55)} | ZH={_clip(z_txt, 55)}",
                                suggestion="Check for accidental sentence omission (<0.35x) or duplication (>2.8x).",
                            ))
                        elif r < 0.45 or r > 2.2:
                            findings.append(Finding(
                                category="table_numeric",
                                rule="para_length_ratio",
                                severity="WARN",
                                file=rel_file,
                                module_id=mid,
                                chapter_slug=cslug,
                                slice=slc,
                                line=body_start_line + z_pln,
                                message=f"Paragraph unusual length ratio {r:.2f}x (EN={eb}B vs ZH={zb}B)",
                                snippet=f"EN={_clip(e_txt, 55)} | ZH={_clip(z_txt, 55)}",
                                suggestion="Review paragraph completeness against source_en.",
                            ))

    return findings, cells_checked


# ---------------------------------------------------------------------------
# Check 6: Cross-Module Link & Anchor Audit
# ---------------------------------------------------------------------------

UNTRANS_LINK_UI_RE = re.compile(
    r"^(?:Figure|Table|Appendix|Chapter|Section|Module|link|website|site|video|article|here|click\s+here|"
    r"read\s+more|this\s+(?:site|link|video|article|report|website|page|calculator)|"
    r"Work\s+It\s+Out|Clear\s+It\s+Up|Bring\s+It\s+Home|Link\s+It\s+Up)\b",
    re.I,
)


def build_global_anchor_index(project_root: Path, all_modules: List[Dict[str, Any]]) -> Dict[str, Set[str]]:
    anchors_by_mod: Dict[str, Set[str]] = {}
    for m in all_modules:
        zh_path = project_root / m["zh_path"]
        if not zh_path.is_file():
            anchors_by_mod[m["module_id"]] = set()
            continue
        txt = zh_path.read_text(encoding="utf-8")
        anc = set(re.findall(r"\{#([A-Za-z0-9_.:-]+)\}", txt))
        anc.update(re.findall(r'\bid="([^"]+)"', txt))
        anchors_by_mod[m["module_id"]] = anc
    return anchors_by_mod


def check_links_on_module(
    mod: Dict[str, Any],
    en_body: str,
    zh_body: str,
    body_start_line: int,
    anchors_by_mod: Dict[str, Set[str]],
) -> List[Finding]:
    findings: List[Finding] = []
    mid = mod["module_id"]
    cslug = mod["chapter_slug"]
    slc = CHAPTER_TO_SLICE.get(cslug, "")
    rel_file = mod["zh_path"]

    # Collect links from both Markdown [disp](href) and HTML <a href="...">disp</a>
    zh_no_ref = re.sub(r'<section\s+class="references"[^>]*>.*?</section>', _mask_keep_newlines, zh_body, flags=re.DOTALL | re.IGNORECASE)
    zh_masked = re.sub(r"```.*?```", _mask_keep_newlines, zh_no_ref, flags=re.DOTALL)

    links: List[Tuple[str, str, int]] = []
    for lm in re.finditer(r"\[([^\]\n]+)\]\(([^)\s]+)\)", zh_masked):
        links.append((lm.group(1).strip(), html_lib.unescape(lm.group(2).strip()), _offset_to_line(zh_masked, lm.start(), body_start_line)))
    for am in re.finditer(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>(.*?)</a>', zh_masked, re.DOTALL | re.IGNORECASE):
        disp = re.sub(r"<[^>]+>", "", am.group(2)).strip()
        links.append((disp, html_lib.unescape(am.group(1).strip()), _offset_to_line(zh_masked, am.start(), body_start_line)))

    en_no_ref = re.sub(r'<section\s+class="references"[^>]*>.*?</section>', _mask_keep_newlines, en_body, flags=re.DOTALL | re.IGNORECASE)
    en_masked = re.sub(r"```.*?```", _mask_keep_newlines, en_no_ref, flags=re.DOTALL)
    en_empty_hash_count = (
        len(re.findall(r"\[[^\]\n]+\]\(#\)", en_masked))
        + len(re.findall(r'<a\b[^>]*\bhref="#"[^>]*>', en_masked, re.IGNORECASE))
    )
    zh_empty_hash_seen = 0

    for disp, href, lineno in links:
        # 6a. Link target resolution
        if href == "#":
            zh_empty_hash_seen += 1
            if zh_empty_hash_seen <= en_empty_hash_count:
                findings.append(Finding(
                    category="links_anchors",
                    rule="upstream_empty_self_link",
                    severity="INFO",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Documented upstream OpenStax empty self-anchor link '[{disp}](#)' (1:1 parity with source_en per Ruling #306)",
                    snippet=f"[{disp}]({href})",
                    suggestion="Intentionally retained intact to preserve 1:1 link parity with source_en and validate_translation.py --strict.",
                ))
            else:
                findings.append(Finding(
                    category="links_anchors",
                    rule="broken_link_target",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Broken empty self-anchor link '[{disp}](#)' (no matching empty '#' link in source_en)",
                    snippet=f"[{disp}]({href})",
                    suggestion="Fix target anchor ID or remove broken '#' link.",
                ))
        elif href.startswith("#"):
            tid = href[1:]
            if tid not in anchors_by_mod.get(mid, set()):
                findings.append(Finding(
                    category="links_anchors",
                    rule="broken_link_target",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Broken intra-module anchor '[{disp}]({href})' — id '{tid}' not found in {mid}",
                    snippet=f"[{disp}]({href})",
                ))
        elif href.startswith("doc:"):
            dm = re.match(r"^doc:(m\d+)(?:#(.*))?$", href)
            if not dm:
                findings.append(Finding(
                    category="links_anchors",
                    rule="broken_link_target",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Malformed cross-module link target '{href}'",
                    snippet=f"[{disp}]({href})",
                ))
            else:
                tmod, tanc = dm.group(1), dm.group(2)
                if tmod not in anchors_by_mod:
                    findings.append(Finding(
                        category="links_anchors",
                        rule="broken_link_target",
                        severity="ERROR",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        line=lineno,
                        message=f"Cross-module link '[{disp}]({href})' targets unknown module '{tmod}'",
                        snippet=f"[{disp}]({href})",
                    ))
                elif tanc and tanc not in anchors_by_mod[tmod]:
                    findings.append(Finding(
                        category="links_anchors",
                        rule="broken_link_target",
                        severity="ERROR",
                        file=rel_file,
                        module_id=mid,
                        chapter_slug=cslug,
                        slice=slc,
                        line=lineno,
                        message=f"Cross-module anchor '[{disp}]({href})' — id '{tanc}' not found in {tmod}",
                        snippet=f"[{disp}]({href})",
                    ))

        # 6b. Leftover untranslated English link display text
        if disp and not CJK_RE.search(disp):
            # Ignore raw URLs as display text or pure numbers/footnote markers like [1], 1, 2.3
            if re.match(r"^(?:https?://|www\.|\[?\d+(?:\.\d+)?\]?$)", disp, re.I):
                continue
            if UNTRANS_LINK_UI_RE.match(disp):
                findings.append(Finding(
                    category="links_anchors",
                    rule="untranslated_link_text",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Untranslated English link display text '[{disp}]({href})'",
                    snippet=f"[{disp}]({href})",
                    suggestion="Translate display text to Chinese (e.g. 图 3.2 / 表 5.1 / 附录 A / 网站 / 视频).",
                ))
            elif href.startswith(("#", "doc:")):
                findings.append(Finding(
                    category="links_anchors",
                    rule="untranslated_link_text",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid,
                    chapter_slug=cslug,
                    slice=slc,
                    line=lineno,
                    message=f"Internal cross-reference link has zero Chinese characters: '[{disp}]({href})'",
                    snippet=f"[{disp}]({href})",
                    suggestion="Translate internal link label to Chinese.",
                ))

    return findings


# ---------------------------------------------------------------------------
# Check 7: All 159 L2 SVG Forensic Audit (media_zh/*.svg)
# ---------------------------------------------------------------------------

SVG_FORBIDDEN_TERMS: List[Tuple[str, str, str]] = [
    ("粘性", "黏性", "ERROR"),
    ("死重损失", "无谓损失", "ERROR"),
    ("净重损失", "无谓损失", "ERROR"),
    ("价格需求弹性", "需求价格弹性", "ERROR"),
    ("价格供给弹性", "供给价格弹性", "ERROR"),
    ("真实 GDP", "实际 GDP", "ERROR"),
    ("真实GDP", "实际 GDP", "ERROR"),
    ("真实利率", "实际利率", "ERROR"),
    ("真实工资", "实际工资", "ERROR"),
    ("真实产出", "实际产出", "ERROR"),
    ("真实汇率", "实际汇率", "ERROR"),
    ("价格天花板", "价格上限", "ERROR"),
    ("价格地板", "价格下限", "ERROR"),
    ("机遇成本", "机会成本", "ERROR"),
    ("下沉成本", "沉没成本", "ERROR"),
    ("规模失调", "规模不经济", "ERROR"),
    ("排挤效应", "挤出效应", "ERROR"),
    ("反向选择", "逆向选择", "ERROR"),
    ("伦理危机", "道德风险", "ERROR"),
    ("凯恩斯视角", "凯恩斯主义视角", "WARN"),
    ("新古典视角", "新古典主义视角", "WARN"),
    ("厂商", "企业", "WARN"),
]

# Known economics acronyms / curve identifiers allowed as standalone non-CJK SVG labels
SVG_ECON_TOKEN_RE = re.compile(
    r"^(?:[A-Z]{1,5}\d*|[PQEWYCDSTMLKRIUGNX][a-z0-9'*_-]{0,8}|GDP|GNP|CPI|PPI|AD|AS|SRAS|LRAS|"
    r"MPC|MPS|MPB|MSB|MSC|MC|MR|ATC|AVC|AFC|AC|TC|TR|AR|MU|TU|MRS|MP|TP|AP|VMPL|MRPL|DL|SL|"
    r"PPF|CPI|FRED|BLS|FOMC|WTO|IMF|EU|US|U\.S\.|NAFTA|OPEC|M1|M2|AE|DWL|CS|PS)$"
)


def _estimate_char_width(ch: str, font_size: float) -> float:
    code = ord(ch)
    if code > 0x2E80:
        return font_size * 1.02
    if ch in "ilIj1.,:;!|' ":
        return font_size * 0.34
    if ch in "MW@#%&":
        return font_size * 0.85
    return font_size * 0.58


def _estimate_elem_width(el: ET.Element, base_fs: float) -> Tuple[str, float]:
    """Recursively measure SVG <text> or line-<tspan> width using exact per-tspan font-size."""
    fs_attr = el.attrib.get("font-size", "")
    cur_fs = float(fs_attr.replace("px", "")) if fs_attr else base_fs
    text_parts: List[str] = []
    width = 0.0
    if el.text:
        clean = el.text.replace("\u200b", "")
        text_parts.append(clean)
        width += sum(_estimate_char_width(c, cur_fs) for c in clean)
    for child in el:
        ctag = child.tag.split("}")[-1]
        if ctag == "tspan":
            ct, cw = _estimate_elem_width(child, cur_fs)
            text_parts.append(ct)
            width += cw
        if child.tail:
            clean = child.tail.replace("\u200b", "")
            text_parts.append(clean)
            width += sum(_estimate_char_width(c, cur_fs) for c in clean)
    return "".join(text_parts), width


def _parse_svg_transform(tr: str) -> Tuple[Tuple[float, float], Optional[Tuple[float, float, float]]]:
    tx, ty = 0.0, 0.0
    rot = None
    tm = re.search(r"translate\(\s*([-\d.]+)(?:[\s,]+([-\d.]+))?\s*\)", tr)
    if tm:
        tx = float(tm.group(1))
        ty = float(tm.group(2) or 0.0)
    rm = re.search(r"rotate\(\s*([-\d.]+)(?:[\s,]+([-\d.]+)[\s,]+([-\d.]+))?\s*\)", tr)
    if rm:
        rot = (float(rm.group(1)), float(rm.group(2) or 0.0), float(rm.group(3) or 0.0))
    return (tx, ty), rot


def audit_svgs(
    project_root: Path,
    media_catalog: Dict[str, Any],
    chapter_filter: Optional[Set[str]] = None,
) -> Tuple[List[Finding], Dict[str, Any]]:
    findings: List[Finding] = []
    media_zh_dir = project_root / "media_zh"

    # Build catalog stem -> metadata mapping
    stem_meta: Dict[str, Dict[str, Any]] = {}
    l2_stems: Set[str] = set()
    for fig in media_catalog.get("figures", []):
        stem = fig["stem"]
        cslug = CHAPTER_NUM_TO_SLUG.get(int(fig.get("chapter_num", -1)), "")
        slc = CHAPTER_TO_SLICE.get(cslug, "")
        if stem not in stem_meta:
            stem_meta[stem] = {
                "stem": stem,
                "category": fig["category"],
                "chapter_slug": cslug,
                "slice": slc,
                "module_ids": [fig["module_id"]],
            }
        else:
            if fig["module_id"] not in stem_meta[stem]["module_ids"]:
                stem_meta[stem]["module_ids"].append(fig["module_id"])
        if fig["category"] == "l2_core_model":
            l2_stems.add(stem)

    svg_files = sorted(media_zh_dir.glob("*.svg")) if media_zh_dir.is_dir() else []
    svg_stems = {p.stem for p in svg_files}

    # 7a. Catalog completeness check: every l2_core_model figure must have media_zh/<stem>.svg
    for stem in sorted(l2_stems):
        meta = stem_meta[stem]
        if chapter_filter and meta["chapter_slug"] not in chapter_filter:
            continue
        if stem not in svg_stems:
            findings.append(Finding(
                category="svg",
                rule="svg_missing_l2_file",
                severity="ERROR",
                file=f"media_zh/{stem}.svg",
                module_id=",".join(meta["module_ids"]),
                chapter_slug=meta["chapter_slug"],
                slice=meta["slice"],
                message=f"Missing L2 SVG file for l2_core_model figure '{stem}'",
                suggestion="Generate media_zh/<stem>.svg via scripts/diagrams/.",
            ))

    for stem in sorted(svg_stems - l2_stems):
        if chapter_filter:
            continue
        findings.append(Finding(
            category="svg",
            rule="svg_unlisted_in_catalog",
            severity="INFO",
            file=f"media_zh/{stem}.svg",
            message=f"SVG '{stem}.svg' exists in media_zh/ but is not classified as l2_core_model in media_catalog.json",
        ))

    checked_svgs = 0
    total_text_boxes = 0

    for svg_path in svg_files:
        stem = svg_path.stem
        meta = stem_meta.get(stem, {"chapter_slug": "", "slice": "", "module_ids": []})
        cslug = meta["chapter_slug"]
        slc = meta["slice"]
        mid_str = ",".join(meta["module_ids"])
        rel_file = f"media_zh/{svg_path.name}"

        if chapter_filter and cslug not in chapter_filter:
            continue
        checked_svgs += 1

        # 7b. XML well-formedness
        try:
            tree = ET.parse(svg_path)
            root = tree.getroot()
        except Exception as exc:
            findings.append(Finding(
                category="svg",
                rule="svg_xml_error",
                severity="ERROR",
                file=rel_file,
                module_id=mid_str,
                chapter_slug=cslug,
                slice=slc,
                message=f"SVG XML parse failure: {exc}",
            ))
            continue

        # 7c. viewBox presence & validity
        vb_raw = root.attrib.get("viewBox", "").strip()
        vb_vals: Optional[List[float]] = None
        if vb_raw:
            try:
                parts = [float(x) for x in re.split(r"[\s,]+", vb_raw) if x]
                if len(parts) == 4 and parts[2] > 0 and parts[3] > 0:
                    vb_vals = parts
            except ValueError:
                vb_vals = None
        if vb_vals is None:
            findings.append(Finding(
                category="svg",
                rule="svg_missing_viewbox",
                severity="ERROR",
                file=rel_file,
                module_id=mid_str,
                chapter_slug=cslug,
                slice=slc,
                message=f"Missing or invalid <svg> viewBox attribute: {vb_raw!r}",
            ))
            continue

        vx, vy, vw, vh = vb_vals
        # Collect foreground <text> line bboxes (skipping halo stroke duplicates: aria-hidden="true" or fill="none")
        boxes: List[Tuple[str, float, float, float, float, float, int]] = []  # (txt, x0, y0, x1, y1, fs, elem_idx)
        elem_idx = 0

        def _walk(node: ET.Element, acc_tx: float, acc_ty: float) -> None:
            nonlocal elem_idx
            tag = node.tag.split("}")[-1]
            (tx, ty), rot = _parse_svg_transform(node.attrib.get("transform", ""))
            ntx, nty = acc_tx + tx, acc_ty + ty

            if tag == "text":
                if node.attrib.get("aria-hidden") == "true" or node.attrib.get("fill") == "none":
                    return
                elem_idx += 1
                fs = float(node.attrib.get("font-size", "12").replace("px", ""))
                x = float(node.attrib.get("x", "0")) + ntx
                y = float(node.attrib.get("y", "0")) + nty
                anchor = node.attrib.get("text-anchor", "start")
                children = [c for c in node if c.tag.split("}")[-1] == "tspan"]
                line_tspans = [c for c in children if "x" in c.attrib]

                raw_lines: List[Tuple[str, float, float, float]] = []  # (txt, x0, base_y, w)
                if line_tspans:
                    cur_y = y
                    for c in line_tspans:
                        cx = float(c.attrib.get("x", str(x - ntx))) + ntx
                        cur_y += float(c.attrib.get("dy", "0"))
                        txt, w = _estimate_elem_width(c, fs)
                        txt = txt.strip()
                        if txt:
                            x0 = cx if anchor == "start" else (cx - w / 2.0 if anchor == "middle" else cx - w)
                            raw_lines.append((txt, x0, cur_y, w))
                else:
                    txt, w = _estimate_elem_width(node, fs)
                    txt = txt.strip()
                    if txt:
                        x0 = x if anchor == "start" else (x - w / 2.0 if anchor == "middle" else x - w)
                        raw_lines.append((txt, x0, y, w))

                for txt, x0, base_y, w in raw_lines:
                    bx0, by0, bx1, by1 = x0, base_y - fs * 0.80, x0 + w, base_y + fs * 0.22
                    if rot is not None:
                        ang = math.radians(rot[0])
                        rx, ry = rot[1] + acc_tx, rot[2] + acc_ty
                        ca, sa = math.cos(ang), math.sin(ang)
                        pts = [(bx0, by0), (bx1, by0), (bx1, by1), (bx0, by1)]
                        rpts = [(rx + (px - rx) * ca - (py - ry) * sa, ry + (px - rx) * sa + (py - ry) * ca) for px, py in pts]
                        bx0 = min(q[0] for q in rpts)
                        bx1 = max(q[0] for q in rpts)
                        by0 = min(q[1] for q in rpts)
                        by1 = max(q[1] for q in rpts)
                    boxes.append((txt, bx0, by0, bx1, by1, fs, elem_idx))
                return

            for child in node:
                _walk(child, ntx, nty)

        _walk(root, 0.0, 0.0)
        total_text_boxes += len(boxes)

        # 7d. OOB, Forbidden Chinese terms, Leftover multi-word English sentences
        for txt, x0, y0, x1, y1, fs, _ in boxes:
            # Out of bounds
            clip_left = vx - x0
            clip_top = vy - y0
            clip_right = x1 - (vx + vw)
            clip_bottom = y1 - (vy + vh)
            max_clip = max(clip_left, clip_top, clip_right, clip_bottom)
            if max_clip > 2.0:
                findings.append(Finding(
                    category="svg",
                    rule="svg_text_oob",
                    severity="ERROR",
                    file=rel_file,
                    module_id=mid_str,
                    chapter_slug=cslug,
                    slice=slc,
                    message=f"SVG text '{txt}' clips outside viewBox ({vw:.0f}x{vh:.0f}) by {max_clip:.1f}px",
                    snippet=f"bbox=({x0:.1f},{y0:.1f},{x1:.1f},{y1:.1f})",
                    suggestion="Adjust label coordinates, font-size, or viewBox padding in scripts/diagrams/.",
                ))
            elif max_clip > -2.0:
                findings.append(Finding(
                    category="svg",
                    rule="svg_text_oob",
                    severity="WARN",
                    file=rel_file,
                    module_id=mid_str,
                    chapter_slug=cslug,
                    slice=slc,
                    message=f"SVG text '{txt}' is within 2px of viewBox edge ({vw:.0f}x{vh:.0f})",
                    snippet=f"bbox=({x0:.1f},{y0:.1f},{x1:.1f},{y1:.1f})",
                ))

            # Forbidden / inconsistent Chinese terms
            for bad, good, term_sev in SVG_FORBIDDEN_TERMS:
                if bad in txt:
                    findings.append(Finding(
                        category="svg",
                        rule="svg_forbidden_term" if term_sev == "ERROR" else "svg_term_variant",
                        severity=term_sev,
                        file=rel_file,
                        module_id=mid_str,
                        chapter_slug=cslug,
                        slice=slc,
                        message=f"{'Forbidden' if term_sev == 'ERROR' else 'Non-canonical'} Chinese term '{bad}' in SVG text '{txt}'",
                        suggestion=f"Replace '{bad}' with '{good}' in diagram generator script.",
                    ))

            # SVG Chinese typography: halfwidth punctuation adj CJK & N 百万/十亿 unit style
            if CJK_RE.search(txt):
                hw_m = HALFWIDTH_ADJ_CJK_RE.search(txt)
                if hw_m and "401(k)" not in txt and "501(c)" not in txt:
                    findings.append(Finding(
                        category="svg",
                        rule="svg_typography",
                        severity="WARN",
                        file=rel_file,
                        module_id=mid_str,
                        chapter_slug=cslug,
                        slice=slc,
                        message=f"Half-width punctuation adjacent to CJK ({hw_m.group(0)!r}) in SVG text '{txt}'",
                        suggestion="Use fullwidth Chinese punctuation (（），) in SVG labels.",
                    ))
                for u_rx, u_name in ((MILLION_NUM_RE, "百万"), (BILLION_NUM_RE, "十亿")):
                    um = u_rx.search(txt)
                    if um:
                        is_paren = bool(re.search(r"亿[^，。；]{0,12}[（(]", txt[: um.start()]))
                        findings.append(Finding(
                            category="svg",
                            rule="svg_unit_style",
                            severity="INFO" if is_paren else "WARN",
                            file=rel_file,
                            module_id=mid_str,
                            chapter_slug=cslug,
                            slice=slc,
                            message=f"SVG text uses '{um.group(0)}' ({u_name}) instead of 万/亿: '{txt}'",
                            suggestion="Convert >= 1 million / billion to 万/亿 per STYLE_GUIDE.md §4.1 (e.g. 600 百万 -> 6 亿, $30 百万 -> 3,000 万美元).",
                        ))

            # Leftover untranslated multi-word English sentences (ignore math formulas & standard econ symbols)
            if not CJK_RE.search(txt):
                # Strip equations/numbers/symbols and check remaining natural-language English words
                non_sym_words = [
                    w for w in re.findall(r"[A-Za-z]{2,}", txt)
                    if not SVG_ECON_TOKEN_RE.match(w)
                ]
                # Require >= 2 natural English words (excluding single bilingual word like "Households" or "Subsidy")
                if len(non_sym_words) >= 3 or (len(non_sym_words) >= 2 and not re.search(r"[=×÷+*/()]", txt)):
                    findings.append(Finding(
                        category="svg",
                        rule="svg_untranslated_en",
                        severity="WARN",
                        file=rel_file,
                        module_id=mid_str,
                        chapter_slug=cslug,
                        slice=slc,
                        message=f"Possible untranslated multi-word English label in SVG: '{txt}'",
                        suggestion="Translate label to Simplified Chinese (keep standard economics variable symbols like P, Q, MC, MR, D, S).",
                    ))

        # 7e. Pairwise text bounding-box overlap estimator (only between distinct <text> elements)
        for i in range(len(boxes)):
            t1, ax0, ay0, ax1, ay1, _, eid1 = boxes[i]
            for j in range(i + 1, len(boxes)):
                t2, bx0, by0, bx1, by1, _, eid2 = boxes[j]
                if eid1 == eid2:
                    continue
                ix0, iy0 = max(ax0, bx0), max(ay0, by0)
                ix1, iy1 = min(ax1, bx1), min(ay1, by1)
                if ix1 > ix0 and iy1 > iy0:
                    iw, ih = ix1 - ix0, iy1 - iy0
                    a1 = max(1.0, (ax1 - ax0) * (ay1 - ay0))
                    a2 = max(1.0, (bx1 - bx0) * (by1 - by0))
                    ratio = (iw * ih) / min(a1, a2)
                    if iw >= 6.0 and ih >= 6.0 and ratio >= 0.15:
                        sev = "ERROR"
                    elif iw >= 2.5 and ih >= 2.5 and ratio >= 0.02:
                        sev = "WARN"
                    else:
                        continue
                    findings.append(Finding(
                        category="svg",
                        rule="svg_text_overlap",
                        severity=sev,
                        file=rel_file,
                        module_id=mid_str,
                        chapter_slug=cslug,
                        slice=slc,
                        message=f"SVG text overlap: '{t1}' vs '{t2}' (intersect {iw:.1f}x{ih:.1f}px, ratio={ratio:.2f})",
                        snippet=f"box1=({ax0:.1f},{ay0:.1f},{ax1:.1f},{ay1:.1f}) vs box2=({bx0:.1f},{by0:.1f},{bx1:.1f},{by1:.1f})",
                        suggestion="Increase spacing / nudge tick or axis label position in scripts/diagrams/.",
                    ))

    svg_stats = {
        "svgs_checked": checked_svgs,
        "expected_l2_models": len(l2_stems),
        "svgs_on_disk": len(svg_stems),
        "total_foreground_text_boxes": total_text_boxes,
        "errors": sum(1 for f in findings if f.severity == "ERROR"),
        "warnings": sum(1 for f in findings if f.severity == "WARN"),
        "info": sum(1 for f in findings if f.severity == "INFO"),
    }
    return findings, svg_stats


# ---------------------------------------------------------------------------
# Baseline Validator Integration (validate_translation.py --all --strict)
# ---------------------------------------------------------------------------

def run_baseline_validator(project_root: Path) -> Dict[str, Any]:
    script = project_root / "scripts" / "validate_translation.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--all", "--strict", "--json"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(project_root),
        check=False,
    )
    if proc.stdout:
        try:
            data = json.loads(proc.stdout.decode("utf-8"))
            return {
                "exit_code": proc.returncode,
                "checked_modules": data.get("checked_modules", 0),
                "passed_modules": data.get("passed_modules", 0),
                "failed_modules": data.get("failed_modules", 0),
                "total_errors": data.get("total_errors", 0),
                "total_warnings": data.get("total_warnings", 0),
                "glossary_entries_loaded": data.get("glossary_entries_loaded", 0),
            }
        except Exception as exc:
            return {"exit_code": proc.returncode, "error": f"JSON parse error: {exc}"}
    return {"exit_code": proc.returncode, "error": proc.stderr.decode("utf-8", errors="replace")[:200]}


# ---------------------------------------------------------------------------
# Report Writers (scan_summary.md, scan_svgs.json, scan_slices/{m1..M4}.json)
# ---------------------------------------------------------------------------

def write_reports(
    out_dir: Path,
    all_findings: List[Finding],
    svg_findings: List[Finding],
    svg_stats: Dict[str, Any],
    modules_checked: List[Dict[str, Any]],
    total_math_exprs: int,
    total_table_cells: int,
    variant_tally: Dict[str, Counter],
    validator_summary: Optional[Dict[str, Any]],
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    slices_dir = out_dir / "scan_slices"
    slices_dir.mkdir(parents=True, exist_ok=True)

    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # 1. Write scan_svgs.json
    svg_payload = {
        "generated_at": generated_at,
        "stats": svg_stats,
        "findings": [f.to_dict() for f in svg_findings],
    }
    (out_dir / "scan_svgs.json").write_text(
        json.dumps(svg_payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    # 2. Write 8 per-slice JSONs (scan_slices/{m1,m2,m3,m4,M1,M2,M3,M4}.json)
    mod_findings_by_slice: Dict[str, List[Finding]] = {s: [] for s in SLICE_ORDER}
    for f in all_findings:
        if f.category == "svg":
            continue
        if f.slice in mod_findings_by_slice:
            mod_findings_by_slice[f.slice].append(f)

    mods_by_slice: Dict[str, List[Dict[str, Any]]] = {s: [] for s in SLICE_ORDER}
    for m in modules_checked:
        s = CHAPTER_TO_SLICE.get(m["chapter_slug"], "")
        if s in mods_by_slice:
            mods_by_slice[s].append(m)

    for s in SLICE_ORDER:
        s_findings = mod_findings_by_slice[s]
        s_svg = [f for f in svg_findings if f.slice == s]
        by_cat = Counter(f.category for f in s_findings)
        by_rule = Counter(f.rule for f in s_findings)
        by_sev = Counter(f.severity for f in s_findings)
        by_mod: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for f in s_findings:
            by_mod[f.module_id or "_chapter"].append(f.to_dict())

        slice_fname = SLICE_FILENAMES[s]
        slice_payload = {
            "generated_at": generated_at,
            "slice": s,
            "slice_file": f"scan_slices/{slice_fname}",
            "chapters": SLICE_CHAPTERS[s],
            "module_count": len(mods_by_slice[s]),
            "modules": [
                {
                    "module_id": m["module_id"],
                    "chapter_slug": m["chapter_slug"],
                    "section_num": m["section_num"],
                    "zh_path": m["zh_path"],
                    "title_zh": m.get("title_zh", ""),
                }
                for m in mods_by_slice[s]
            ],
            "summary": {
                "total_findings": len(s_findings),
                "errors": by_sev["ERROR"],
                "warnings": by_sev["WARN"],
                "info": by_sev["INFO"],
                "by_category": dict(by_cat),
                "by_rule": dict(by_rule),
                "svg_findings_in_slice": len(s_svg),
            },
            "findings_by_module": dict(by_mod),
            "findings": [f.to_dict() for f in s_findings],
            "svg_findings": [f.to_dict() for f in s_svg],
        }
        (slices_dir / slice_fname).write_text(
            json.dumps(slice_payload, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )

    # 3. Write human-readable executive summary (scan_summary.md)
    combined = list(all_findings)
    sev_total = Counter(f.severity for f in combined)
    cat_sev: Dict[str, Counter] = {c: Counter() for c in CATEGORIES}
    rule_sev: Dict[Tuple[str, str], Counter] = defaultdict(Counter)
    for f in combined:
        cat_sev[f.category][f.severity] += 1
        rule_sev[(f.category, f.rule)][f.severity] += 1

    lines: List[str] = [
        "# Round 2 Full-Book Deep Forensic Proofreading Scan Summary",
        "",
        f"- **Generated (UTC)**: `{generated_at}`",
        f"- **Scope**: {len(modules_checked)} / 182 translated modules, {svg_stats['svgs_checked']} / 159 L2 SVGs, {total_math_exprs} unique KaTeX expressions, {total_table_cells} HTML table cells",
        f"- **Total Findings**: **{len(combined)}** (`ERROR`: **{sev_total['ERROR']}**, `WARN`: **{sev_total['WARN']}**, `INFO`: **{sev_total['INFO']}**)",
    ]
    if validator_summary:
        lines.append(
            f"- **Baseline `validate_translation.py --all --strict`**: "
            f"`passed={validator_summary.get('passed_modules')}/{validator_summary.get('checked_modules')}`, "
            f"`errors={validator_summary.get('total_errors')}`, `warnings={validator_summary.get('total_warnings')}`"
        )
    lines.extend([
        "",
        "## 1. Findings by Category & Severity",
        "",
        "| Category | ERROR | WARN | INFO | Total |",
        "| :--- | ---: | ---: | ---: | ---: |",
    ])
    for c in CATEGORIES:
        cs = cat_sev[c]
        tot = cs["ERROR"] + cs["WARN"] + cs["INFO"]
        lines.append(f"| `{c}` | {cs['ERROR']} | {cs['WARN']} | {cs['INFO']} | {tot} |")
    lines.append(f"| **TOTAL** | **{sev_total['ERROR']}** | **{sev_total['WARN']}** | **{sev_total['INFO']}** | **{len(combined)}** |")

    lines.extend([
        "",
        "## 2. Findings by Rule",
        "",
        "| Category | Rule | ERROR | WARN | INFO | Total |",
        "| :--- | :--- | ---: | ---: | ---: | ---: |",
    ])
    for (cat, rule), cnts in sorted(rule_sev.items(), key=lambda kv: (-kv[1]["ERROR"], -kv[1]["WARN"], kv[0])):
        tot = cnts["ERROR"] + cnts["WARN"] + cnts["INFO"]
        lines.append(f"| `{cat}` | `{rule}` | {cnts['ERROR']} | {cnts['WARN']} | {cnts['INFO']} | {tot} |")

    lines.extend([
        "",
        "## 3. Breakdown by Proofreader Slice (`scan_slices/*.json`)",
        "",
        "| Slice | Chapters | Modules | ERROR | WARN | INFO | SVG Issues | Report |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |",
    ])
    for s in SLICE_ORDER:
        sf = mod_findings_by_slice[s]
        sc = Counter(f.severity for f in sf)
        sv = sum(1 for f in svg_findings if f.slice == s)
        ch_label = f"{SLICE_CHAPTERS[s][0]}..{SLICE_CHAPTERS[s][-1]}" if s != "M4" else "ch31..ch34,appA..E"
        lines.append(
            f"| `{s}` | `{ch_label}` | {len(mods_by_slice[s])} | {sc['ERROR']} | {sc['WARN']} | {sc['INFO']} | {sv} | `scan_slices/{SLICE_FILENAMES[s]}` |"
        )

    # 4. List ALL ERROR findings verbatim for immediate triage
    errors_list = [f for f in combined if f.severity == "ERROR"]
    lines.extend([
        "",
        f"## 4. All ERROR Findings ({len(errors_list)})",
        "",
    ])
    if not errors_list:
        lines.append("_No ERROR-severity findings._")
    else:
        for idx, f in enumerate(errors_list, start=1):
            loc = f"{f.file}:{f.line}" if f.line else f.file
            snip = f" — `{f.snippet}`" if f.snippet else ""
            lines.append(f"{idx}. **[{f.slice or 'svg'}][{f.category}/{f.rule}]** `{loc}` ({f.module_id}): {f.message}{snip}")

    # 5. List ALL WARN findings grouped by rule for rapid dispatch
    warns_list = [f for f in combined if f.severity == "WARN"]
    lines.extend([
        "",
        f"## 5. All WARN Findings by Rule ({len(warns_list)})",
        "",
    ])
    warns_by_rule: Dict[Tuple[str, str], List[Finding]] = defaultdict(list)
    for f in warns_list:
        warns_by_rule[(f.category, f.rule)].append(f)
    for (cat, rule), flist in sorted(warns_by_rule.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        lines.append(f"### `{cat}/{rule}` ({len(flist)})")
        lines.append("")
        for f in flist:
            loc = f"{f.file}:{f.line}" if f.line else f.file
            snip = f" — `{f.snippet}`" if f.snippet else ""
            lines.append(f"- **[{f.slice or 'svg'}]** `{loc}` ({f.module_id}): {f.message}{snip}")
        lines.append("")

    # 6. Cross-Chapter Terminology & Unit Style Tally Matrix
    lines.extend([
        "## 6. Cross-Chapter Term & Unit Variant Matrix",
        "",
        "| Term / Pattern | " + " | ".join(SLICE_ORDER) + " | Total |",
        "| :--- | " + " | ".join(["---:"] * len(SLICE_ORDER)) + " | ---: |",
    ])
    for label, _ in TALLY_TERMS:
        vals = [variant_tally[s][label] for s in SLICE_ORDER]
        tot = sum(vals)
        if tot == 0 and label in ("粘性", "死重损失", "价格需求弹性", "凯恩斯视角", "新古典视角", "真实 GDP", "消费者物价指数"):
            pass  # still show key red-line zero rows to prove cleanliness!
        row = " | ".join(str(v) for v in vals)
        lines.append(f"| `{label}` | {row} | **{tot}** |")

    # 7. SVG Audit Summary
    lines.extend([
        "",
        "## 7. L2 SVG Forensic Audit (`scan_svgs.json`)",
        "",
        f"- **Checked SVGs**: {svg_stats['svgs_checked']} / {svg_stats['expected_l2_models']} expected `l2_core_model` figures ({svg_stats['svgs_on_disk']} on disk)",
        f"- **Total Foreground `<text>` Boxes Analyzed**: {svg_stats['total_foreground_text_boxes']}",
        f"- **SVG Findings**: `ERROR={svg_stats['errors']}`, `WARN={svg_stats['warnings']}`, `INFO={svg_stats['info']}`",
        "",
    ])
    if svg_findings:
        for f in svg_findings:
            lines.append(f"- **[{f.severity}][{f.slice}][{f.rule}]** `{f.file}` ({f.module_id}): {f.message}")
    else:
        lines.append("_All 159 L2 SVGs passed with zero findings._")

    (out_dir / "scan_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Main Orchestrator
# ---------------------------------------------------------------------------

def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Round 2 deep forensic proofreading auditor for OpenStax Principles of Economics 3e (ZH)."
    )
    parser.add_argument("--all", action="store_true", help="Audit all 182 modules and all 159 L2 SVGs")
    parser.add_argument("--chapter", help="Chapter slug(s), comma-separated (e.g. ch05 or ch01,ch02 or appendices)")
    parser.add_argument("--slice", help="Proofreader slice(s), comma-separated (m1,m2,m3,m4,M1,M2,M3,M4)")
    parser.add_argument("--module", help="Module ID(s), comma-separated (e.g. m63916 or m63580,m63916)")
    parser.add_argument("--svgs", action="store_true", help="Audit L2 SVGs in media_zh/")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON to stdout")
    parser.add_argument("--write-reports", action="store_true", help="Write scan_summary.md, scan_svgs.json, and scan_slices/*.json")
    parser.add_argument("--out-dir", default="progress/proofread_r2", help="Output directory for --write-reports")
    parser.add_argument("--run-validator", action="store_true", help="Also run validate_translation.py --all --strict and include summary")
    parser.add_argument("--fail-on-error", action="store_true", help="Return exit code 1 if any ERROR finding is present")
    args = parser.parse_args(argv)

    if not any((args.all, args.chapter, args.slice, args.module, args.svgs)):
        parser.error("Specify at least one target: --all, --chapter, --slice, --module, or --svgs")

    manifest = json.loads((PROJECT_ROOT / "progress" / "manifest.json").read_text(encoding="utf-8"))
    media_catalog = json.loads((PROJECT_ROOT / "progress" / "media_catalog.json").read_text(encoding="utf-8"))
    all_modules: List[Dict[str, Any]] = manifest["modules"]

    # Determine target modules & SVG scope
    run_modules = bool(args.all or args.chapter or args.slice or args.module)
    run_svgs = bool(args.all or args.svgs)

    target_chapters: Optional[Set[str]] = None
    target_modules: List[Dict[str, Any]] = []

    if run_modules:
        if args.all:
            target_modules = list(all_modules)
        else:
            wanted_slugs: Set[str] = set()
            wanted_ids: Set[str] = set()
            if args.chapter:
                for tok in args.chapter.split(","):
                    tok = tok.strip()
                    if not tok:
                        continue
                    if tok == "appendices":
                        wanted_slugs.update(APPENDIX_SLUGS)
                    else:
                        wanted_slugs.add(tok)
            if args.slice:
                for tok in args.slice.split(","):
                    tok = tok.strip()
                    tok = SLICE_ALIASES.get(tok.lower(), tok)
                    if tok not in SLICE_CHAPTERS:
                        parser.error(f"Unknown slice {tok!r}. Valid slices: {', '.join(SLICE_ORDER)} (or micro_1..4, macro_1..4)")
                    wanted_slugs.update(SLICE_CHAPTERS[tok])
            if args.module:
                wanted_ids.update(x.strip() for x in args.module.split(",") if x.strip())

            target_modules = [
                m for m in all_modules
                if (wanted_slugs and m["chapter_slug"] in wanted_slugs)
                or (wanted_ids and m["module_id"] in wanted_ids)
            ]
            if wanted_slugs:
                target_chapters = wanted_slugs

    all_findings: List[Finding] = []
    svg_findings: List[Finding] = []
    svg_stats: Dict[str, Any] = {
        "svgs_checked": 0,
        "expected_l2_models": 0,
        "svgs_on_disk": 0,
        "total_foreground_text_boxes": 0,
        "errors": 0,
        "warnings": 0,
        "info": 0,
    }
    variant_tally: Dict[str, Counter] = {s: Counter() for s in SLICE_ORDER}
    total_table_cells = 0
    total_math_exprs = 0

    if run_modules:
        # Build global anchor index across ALL 182 modules so cross-module doc:mXXXXX#id always resolves accurately
        anchors_by_mod = build_global_anchor_index(PROJECT_ROOT, all_modules)

        # Build media catalog lookup
        media_cat_by_mod_file: Dict[Tuple[str, str], str] = {}
        media_cat_by_file: Dict[str, str] = {}
        for f in media_catalog.get("figures", []):
            media_cat_by_mod_file[(f["module_id"], f["filename"])] = f["category"]
            media_cat_by_file[f["filename"]] = f["category"]

        # Pass 1: Read modules & extract all math into shared production MathBatchRenderer
        batch = MathBatchRenderer(PROJECT_ROOT / "publish")
        loaded_mods: List[Dict[str, Any]] = []
        for m in target_modules:
            en_text = (PROJECT_ROOT / m["source_path"]).read_text(encoding="utf-8")
            zh_text = (PROJECT_ROOT / m["zh_path"]).read_text(encoding="utf-8")
            _, en_body, _ = split_frontmatter_with_offset(en_text)
            zh_meta, zh_body, zh_start_line = split_frontmatter_with_offset(zh_text)
            aligned_ext, tok_lines = _build_line_preserving_extracted(zh_body, batch)
            loaded_mods.append({
                "mod": m,
                "en_body": en_body,
                "zh_meta": zh_meta,
                "zh_body": zh_body,
                "start_line": zh_start_line,
                "aligned_ext": aligned_ext,
                "tok_lines": tok_lines,
            })

        total_math_exprs = batch.count
        # Render batch through production KaTeX AND run strict throwOnError:true check in Node
        batch.render_all()
        katex_errors = run_katex_strict_batch(PROJECT_ROOT / "publish", batch._items)
        if "__NODE_UNAVAILABLE__" in katex_errors or "__NODE_FAILED__" in katex_errors:
            msg = katex_errors.get("__NODE_UNAVAILABLE__") or katex_errors.get("__NODE_FAILED__", "")
            all_findings.append(Finding(
                category="math_katex",
                rule="katex_worker_error",
                severity="ERROR",
                file="publish/render_math.js",
                message=msg,
            ))

        # Pass 2: Execute Checks 1..6 on each target module
        chapter_figs: Dict[str, List[Tuple[str, str, int, str]]] = defaultdict(list)
        chapter_tabs: Dict[str, List[Tuple[str, str, int, str]]] = defaultdict(list)

        for item in loaded_mods:
            m = item["mod"]
            cslug = m["chapter_slug"]
            rel_file = m["zh_path"]

            # Check 1: Math & KaTeX
            all_findings.extend(check_math_on_module(
                m, item["zh_body"], item["start_line"], item["aligned_ext"], item["tok_lines"], batch, katex_errors
            ))

            # Check 2: Markdown Emphasis & HTML Hygiene
            all_findings.extend(check_md_html_on_module(
                m, item["zh_body"], item["start_line"], item["aligned_ext"], batch
            ))

            # Check 3: Typography, Punctuation & Chinese Proofreading Hygiene
            typo_f, f_nums, t_nums = check_typography_on_module(
                m, item["zh_meta"], item["en_body"], item["zh_body"], item["start_line"],
                item["aligned_ext"], media_cat_by_mod_file, media_cat_by_file,
            )
            all_findings.extend(typo_f)
            for num_s, mid, ln in f_nums:
                chapter_figs[cslug].append((num_s, mid, ln, rel_file))
            for num_s, mid, ln in t_nums:
                chapter_tabs[cslug].append((num_s, mid, ln, rel_file))

            # Check 4: Cross-Chapter Consistency & Economics Red-Lines
            all_findings.extend(check_consistency_on_module(
                m, item["en_body"], item["zh_body"], item["start_line"], item["aligned_ext"], variant_tally
            ))

            # Check 5: Deep Table Cell & Paragraph Parity
            tab_f, cell_cnt = check_tables_and_paragraphs_on_module(
                m, item["en_body"], item["zh_body"], item["start_line"]
            )
            all_findings.extend(tab_f)
            total_table_cells += cell_cnt

            # Check 6: Cross-Module Links & Anchors
            all_findings.extend(check_links_on_module(
                m, item["en_body"], item["zh_body"], item["start_line"], anchors_by_mod
            ))

        # Chapter-wide sequential figure/table numbering check (only meaningful when full chapters are checked)
        if args.all or args.chapter or args.slice:
            all_findings.extend(check_chapter_fig_table_sequences(chapter_figs, chapter_tabs))

    if run_svgs:
        svg_findings, svg_stats = audit_svgs(
            PROJECT_ROOT,
            media_catalog,
            chapter_filter=target_chapters if (not args.all and target_chapters) else None,
        )
        all_findings.extend(svg_findings)

    validator_summary: Optional[Dict[str, Any]] = None
    if args.run_validator:
        validator_summary = run_baseline_validator(PROJECT_ROOT)

    if args.write_reports:
        write_reports(
            out_dir=PROJECT_ROOT / args.out_dir,
            all_findings=all_findings,
            svg_findings=svg_findings,
            svg_stats=svg_stats,
            modules_checked=target_modules,
            total_math_exprs=total_math_exprs,
            total_table_cells=total_table_cells,
            variant_tally=variant_tally,
            validator_summary=validator_summary,
        )

    sev_counts = Counter(f.severity for f in all_findings)
    cat_counts = Counter(f.category for f in all_findings)

    if args.as_json:
        payload = {
            "summary": {
                "modules_checked": len(target_modules),
                "svgs_checked": svg_stats["svgs_checked"],
                "unique_math_exprs": total_math_exprs,
                "table_cells_checked": total_table_cells,
                "total_findings": len(all_findings),
                "errors": sev_counts["ERROR"],
                "warnings": sev_counts["WARN"],
                "info": sev_counts["INFO"],
                "by_category": dict(cat_counts),
            },
            "validator_baseline": validator_summary,
            "svg_stats": svg_stats,
            "findings": [f.to_dict() for f in all_findings],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print("=== DEEP PROOFREAD AUDIT SUMMARY ===")
        print(
            f"  modules: {len(target_modules)} | svgs: {svg_stats['svgs_checked']} | "
            f"math_exprs: {total_math_exprs} | table_cells: {total_table_cells}"
        )
        print(
            f"  findings: {len(all_findings)} "
            f"(ERROR={sev_counts['ERROR']}, WARN={sev_counts['WARN']}, INFO={sev_counts['INFO']})"
        )
        for cat in CATEGORIES:
            if cat_counts[cat]:
                e = sum(1 for f in all_findings if f.category == cat and f.severity == "ERROR")
                w = sum(1 for f in all_findings if f.category == cat and f.severity == "WARN")
                i = sum(1 for f in all_findings if f.category == cat and f.severity == "INFO")
                print(f"    - {cat:14s}: ERROR={e:3d}  WARN={w:3d}  INFO={i:3d}")
        if validator_summary:
            print(
                f"  validate_translation --all --strict: "
                f"passed={validator_summary.get('passed_modules')}/{validator_summary.get('checked_modules')}, "
                f"errors={validator_summary.get('total_errors')}, warnings={validator_summary.get('total_warnings')}"
            )
        if args.write_reports:
            print(f"  reports written to: {args.out_dir}/")

    if args.fail_on_error and sev_counts["ERROR"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
