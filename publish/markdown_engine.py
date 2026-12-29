"""OpenStax Markdown -> HTML / XHTML / Bilingual / Print rendering engine.

Handles:
- YAML Frontmatter
- Economics-safe LaTeX math extraction (immune to currency like $10, $5 million, $500到$600)
- Batch Node.js KaTeX pre-rendering (htmlAndMathml for Web/PDF, MathML 3.0 for EPUB 3)
- Fenced pedagogical callouts (:::learning-objectives, :::bring-it-home[Title], etc.)
- Heading & block {#id} anchors
- <details class="solution"> inner Markdown rendering
- Cross-module doc:mXXXXX#id and intra-module #id link rewriting
- L2 Chinese SVG override (media_zh/<stem>.svg vs media/<stem>.jpg|.png)
- Anchor-aligned EN/ZH bilingual side-by-side layout
- Strict HTML -> XHTML5 XML serialization via lxml for EPUB 3 compliance
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import yaml
from lxml import etree, html as lxml_html
from markdown_it import MarkdownIt
from markdown_it.common.utils import isWhiteSpace
from markdown_it.parser_inline import ParserInline
from markdown_it.rules_inline.state_inline import Scanned, StateInline


CALLOUT_META: Dict[str, Dict[str, str]] = {
    "learning-objectives": {
        "zh": "学习目标",
        "en": "Learning Objectives",
        "icon": "◎",
    },
    "bring-it-home": {
        "zh": "回归现实",
        "en": "Bring It Home",
        "icon": "◆",
    },
    "clear-it-up": {
        "zh": "概念辨析",
        "en": "Clear It Up",
        "icon": "◈",
    },
    "work-it-out": {
        "zh": "实战演练",
        "en": "Work It Out",
        "icon": "▸",
    },
    "link-it-up": {
        "zh": "延伸阅读",
        "en": "Link It Up",
        "icon": "↗",
    },
    "note": {
        "zh": "补充说明",
        "en": "Note",
        "icon": "•",
    },
}

# Generic anchor IDs repeated across modules that must be namespaced in single-file PDF.
GENERIC_MODULE_IDS = {
    "glossary",
    "summary",
    "self-check-questions",
    "review-questions",
    "critical-thinking",
    "problems",
    "key-concepts",
    "key-terms",
    "references",
}

CJK_RE = re.compile(r"[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]")
TEXT_CMD_RE = re.compile(r"\\(?:text|mathrm|textbf|textit|operatorname|mbox)\s*\{[^{}]*\}")
HEADING_ID_RE = re.compile(r"^(#{1,6}\s+.*?)\s*\{#([A-Za-z0-9_.:-]+)\}\s*$", re.MULTILINE)
STANDALONE_ID_RE = re.compile(r"^\s*\{#([A-Za-z0-9_.:-]+)\}\s*$", re.MULTILINE)
FENCE_OPEN_RE = re.compile(r"^[ \t]*:::\s*([A-Za-z0-9_-]+)(?:\[(.*?)\])?\s*$")
FENCE_CLOSE_RE = re.compile(r"^[ \t]*:::\s*$")
DETAILS_RE = re.compile(
    r"(<details\b[^>]*>)(\s*<summary\b[^>]*>.*?</summary>)(.*?)(</details>)",
    re.DOTALL | re.IGNORECASE,
)


def parse_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    """Split YAML frontmatter and Markdown body."""
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.DOTALL)
    if not m:
        return {}, text
    try:
        meta = yaml.safe_load(m.group(1)) or {}
        if not isinstance(meta, dict):
            meta = {}
    except Exception:
        meta = {}
    return meta, text[m.end():]


@dataclass
class MathExpr:
    id: str
    tex: str
    display: bool


class MathBatchRenderer:
    """Collects LaTeX expressions across the book and renders them in a single Node+KaTeX batch."""

    def __init__(self, publish_dir: Path, node_exe: Optional[str] = None):
        self.publish_dir = publish_dir
        self.script_path = publish_dir / "render_math.js"
        self.node_exe = node_exe or self._find_node()
        self._items: List[MathExpr] = []
        self._dedup: Dict[Tuple[str, bool], str] = {}
        self._rendered: Dict[str, Dict[str, Any]] = {}

    @staticmethod
    def _find_node() -> Optional[str]:
        candidates = [
            os.environ.get("NODE_EXE"),
            shutil.which("node"),
            r"C:\Program Files\nodejs\node.exe",
        ]
        for c in candidates:
            if c and Path(c).is_file():
                return str(c)
        return None

    def register(self, tex: str, display: bool) -> str:
        norm = tex.strip()
        key = (norm, display)
        if key in self._dedup:
            return self._dedup[key]
        mid = f"MATHTOK_{len(self._items):06d}"
        self._dedup[key] = mid
        self._items.append(MathExpr(id=mid, tex=norm, display=display))
        return mid

    @property
    def count(self) -> int:
        return len(self._items)

    def render_all(self) -> Dict[str, Dict[str, Any]]:
        if not self._items:
            return {}
        if self.node_exe and self.script_path.is_file() and (self.publish_dir / "node_modules" / "katex").is_dir():
            payload = json.dumps(
                [{"id": x.id, "tex": x.tex, "display": x.display} for x in self._items],
                ensure_ascii=False,
            )
            proc = subprocess.run(
                [self.node_exe, str(self.script_path)],
                input=payload.encode("utf-8"),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=str(self.publish_dir),
                check=False,
            )
            if proc.returncode == 0 and proc.stdout:
                self._rendered = json.loads(proc.stdout.decode("utf-8"))
                return self._rendered
            else:
                err_msg = proc.stderr.decode("utf-8", errors="replace")
                print(f"[warn] KaTeX Node worker failed (code {proc.returncode}): {err_msg[:300]}")

        # Pure-Python graceful fallback
        for x in self._items:
            esc = html.escape(x.tex)
            cls = "math-fallback math-display-fallback" if x.display else "math-fallback"
            self._rendered[x.id] = {
                "html": f'<span class="{cls}">{esc}</span>',
                "mathml": f'<span class="{cls}">{esc}</span>',
                "error": "node_katex_unavailable",
            }
        return self._rendered

    def get_html(self, mid: str) -> str:
        entry = self._rendered.get(mid)
        if not entry:
            return ""
        return entry["html"]

    def get_mathml(self, mid: str) -> str:
        entry = self._rendered.get(mid)
        if not entry:
            return ""
        return entry["mathml"]

    def is_display(self, mid: str) -> bool:
        idx = int(mid.split("_")[1])
        return self._items[idx].display


def _strip_text_cmds(tex: str) -> str:
    """Iteratively remove \\text{...} style macros so CJK inside \\text{} is allowed."""
    prev = tex
    for _ in range(4):
        curr = TEXT_CMD_RE.sub("", prev)
        if curr == prev:
            break
        prev = curr
    return prev


def _is_plausible_inline_math(inner: str, next_char: str) -> bool:
    """Filter out false-positive economics currency pairs like '$10 and $20' or '$500买$Q$'."""
    if not inner:
        return False
    # Leading or trailing whitespace violates Pandoc/LaTeX inline math rules
    if inner[0].isspace() or inner[-1].isspace():
        return False
    # Next char immediately after closing $ being a digit means closing $ is a currency prefix ($20)
    if next_char and next_char.isdigit():
        return False
    # Inline math should never cross HTML block closers
    if re.search(r"</?(?:p|div|table|tr|td|th|figure|figcaption|details|summary|dl|dt|dd|ul|ol|li|h[1-6])\b", inner, re.I):
        return False
    # CJK characters outside \text{...} mean Chinese prose between a currency $ and another $
    stripped = _strip_text_cmds(inner)
    if CJK_RE.search(stripped):
        return False
    # If inner starts with a digit followed by English currency prose without math operators/commands
    if inner[0].isdigit() and "\\" not in inner and not any(op in inner for op in "=^_<>"):
        if re.search(r"[A-Za-z]{2,}", stripped):
            return False
    # Three or more long English words separated by spaces with no LaTeX/math ops -> prose
    if "\\" not in stripped and not any(op in stripped for op in "=^_<>±×÷"):
        words = re.findall(r"\b[A-Za-z]{3,}\b", stripped)
        if len(words) >= 3:
            return False
    # Very long multi-line inline math with no LaTeX commands is almost certainly unmatched currency
    if "\n" in inner and len(inner) > 120 and "\\" not in inner:
        return False
    return True


def extract_math(text: str, batch: MathBatchRenderer) -> str:
    """Replace $$...$$ and economics-safe $...$ with @@MATHTOK_NNNNNN@@ placeholders.

    Skips fenced code blocks and inline code spans.
    """
    out: List[str] = []
    n = len(text)
    i = 0

    while i < n:
        # 1. Fenced code block ```...```
        if (i == 0 or text[i - 1] == "\n") and text.startswith("```", i):
            end_fence = text.find("\n```", i + 3)
            if end_fence != -1:
                close_line_end = text.find("\n", end_fence + 4)
                if close_line_end == -1:
                    close_line_end = n
                out.append(text[i:close_line_end])
                i = close_line_end
                continue

        # 2. Inline code `...`
        if text[i] == "`":
            tick_end = i
            while tick_end < n and text[tick_end] == "`":
                tick_end += 1
            ticks = text[i:tick_end]
            close_pos = text.find(ticks, tick_end)
            if close_pos != -1 and "\n\n" not in text[tick_end:close_pos]:
                out.append(text[i : close_pos + len(ticks)])
                i = close_pos + len(ticks)
                continue
            out.append(ticks)
            i = tick_end
            continue

        # 3. Escaped dollar \$
        if text[i] == "\\" and i + 1 < n and text[i + 1] == "$":
            out.append("\\$")
            i += 2
            continue

        # 4. Display math $$...$$
        if text[i] == "$" and i + 1 < n and text[i + 1] == "$":
            j = i + 2
            found = -1
            while j < n - 1:
                if text[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if text[j] == "$" and text[j + 1] == "$":
                    found = j
                    break
                j += 1
            if found != -1:
                inner = text[i + 2 : found].strip()
                if inner:
                    tok = batch.register(inner, display=True)
                    out.append(f"@@{tok}@@")
                    i = found + 2
                    continue
            out.append("$$")
            i += 2
            continue

        # 5. Inline math $...$
        if text[i] == "$":
            # Scan forward in current paragraph for first unescaped single $
            j = i + 1
            found = -1
            while j < n:
                if text[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if text[j] == "\n" and j + 1 < n and text[j + 1] == "\n":
                    break
                if text[j] == "$":
                    # Avoid matching $$ as inline closer
                    if j + 1 < n and text[j + 1] == "$":
                        break
                    found = j
                    break
                j += 1
            if found != -1:
                inner = text[i + 1 : found]
                next_ch = text[found + 1] if found + 1 < n else ""
                if _is_plausible_inline_math(inner, next_ch):
                    tok = batch.register(inner, display=False)
                    out.append(f"@@{tok}@@")
                    i = found + 1
                    continue
            out.append("$")
            i += 1
            continue

        out.append(text[i])
        i += 1

    return "".join(out)


def _is_cjk_ideograph(cp: int) -> bool:
    """True for CJK Unified Ideographs, Kana, Hangul, and compatibility ideographs."""
    return (
        0x4E00 <= cp <= 0x9FFF
        or 0x3400 <= cp <= 0x4DBF
        or 0x3040 <= cp <= 0x30FF
        or 0xAC00 <= cp <= 0xD7AF
        or 0xF900 <= cp <= 0xFAFF
    )


def _is_cjk_punct(cp: int) -> bool:
    """True for CJK fullwidth / symbol punctuation that doesn't take surrounding spaces."""
    return (
        0x3000 <= cp <= 0x303F
        or 0xFF00 <= cp <= 0xFFEF
        or 0xFE10 <= cp <= 0xFE6F
    )


class _CJKStateInline(StateInline):
    """CommonMark CJK-friendly delimiter scanner so `*提示：*不妨` and `中文**「概念」**中文` parse cleanly."""

    def scanDelims(self, start: int, canSplitWord: bool) -> Scanned:
        scanned = super().scanDelims(start, canSplitWord)
        if not canSplitWord:
            return scanned

        pos = start
        maximum = self.posMax
        marker = self.srcCharCode[start]
        last_cp = self.srcCharCode[start - 1] if start > 0 else 0x20
        while pos < maximum and self.srcCharCode[pos] == marker:
            pos += 1
        next_cp = self.srcCharCode[pos] if pos < maximum else 0x20

        can_open = scanned.can_open
        can_close = scanned.can_close

        # Relax left-flanking check when punctuation follows marker adjacent to CJK prose
        if not can_open and not isWhiteSpace(next_cp):
            if _is_cjk_ideograph(last_cp) or _is_cjk_punct(next_cp):
                can_open = True

        # Relax right-flanking check when punctuation precedes marker adjacent to CJK prose
        if not can_close and not isWhiteSpace(last_cp):
            if _is_cjk_ideograph(next_cp) or _is_cjk_punct(last_cp):
                can_close = True

        if can_open != scanned.can_open or can_close != scanned.can_close:
            return Scanned(can_open, can_close, scanned.length)
        return scanned


class _CJKParserInline(ParserInline):
    """ParserInline subclass using _CJKStateInline while preserving configured ruler/ruler2."""

    def parse(self, src: str, md, env, tokens):
        state = _CJKStateInline(src, md, env, tokens)
        self.tokenize(state)
        for rule in self.ruler2.getRules(""):
            rule(state)
        return state.tokens


def _create_md_parser() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True, "typographer": False, "breaks": False})
    cjk_inline = _CJKParserInline()
    cjk_inline.ruler = md.inline.ruler
    cjk_inline.ruler2 = md.inline.ruler2
    md.inline = cjk_inline
    md.enable("table")
    md.enable("strikethrough")
    return md


_MD_PARSER = _create_md_parser()


def _extract_heading_ids(md_text: str) -> Tuple[str, Dict[str, str]]:
    """Replace `{#id}` suffixes on Markdown headings with marker tokens so markdown-it keeps them clean."""
    heading_ids: Dict[str, str] = {}

    def _repl_heading(m: re.Match) -> str:
        key = f"HIDTOK_{len(heading_ids):05d}"
        heading_ids[key] = m.group(2)
        return f"{m.group(1)} @@{key}@@"

    md_text = HEADING_ID_RE.sub(_repl_heading, md_text)
    md_text = STANDALONE_ID_RE.sub(lambda m: f'\n<span id="{html.escape(m.group(1))}" class="anchor-target"></span>\n', md_text)
    return md_text, heading_ids


def _apply_heading_ids(html_text: str, heading_ids: Dict[str, str]) -> str:
    """Move @@HIDTOK_NNNNN@@ markers inside <h1..h6> into real id="..." attributes."""
    if not heading_ids:
        return html_text

    def _repl(m: re.Match) -> str:
        tag = m.group(1)
        attrs = m.group(2) or ""
        inner = m.group(3)
        tm = re.search(r"\s*@@(HIDTOK_\d{5})@@", inner)
        if not tm:
            return m.group(0)
        hid = heading_ids.get(tm.group(1), "")
        clean_inner = inner[: tm.start()] + inner[tm.end() :]
        if hid and 'id="' not in attrs:
            attrs = f'{attrs} id="{html.escape(hid)}"'
        return f"<{tag}{attrs}>{clean_inner}</{tag}>"

    html_text = re.sub(r"<(h[1-6])(\b[^>]*)>(.*?)</\1>", _repl, html_text, flags=re.DOTALL)
    # Clean any stray token if a heading syntax wasn't parsed as heading
    for k, hid in heading_ids.items():
        html_text = html_text.replace(f"@@{k}@@", f'<span id="{html.escape(hid)}"></span>')
    return html_text


def _render_markdown_with_callouts(md_text: str, lang: str = "zh") -> str:
    """Render Markdown containing fenced :::callout[Title] ... ::: blocks and <details>."""
    # First protect <details class="solution"> inner markdown by rendering it recursively
    def _render_details(m: re.Match) -> str:
        open_tag = m.group(1)
        summary_tag = m.group(2)
        inner_body = m.group(3).strip()
        close_tag = m.group(4)
        if not inner_body:
            return m.group(0)
        rendered_inner = _render_markdown_with_callouts(inner_body, lang=lang)
        return f'{open_tag}{summary_tag}\n<div class="solution-body">\n{rendered_inner}\n</div>\n{close_tag}'

    md_text = DETAILS_RE.sub(_render_details, md_text)

    lines = md_text.splitlines()
    segments: List[Tuple[str, Any]] = []  # ('md', str) or ('callout', (ctype, title, inner_md))
    buf: List[str] = []
    i = 0
    n = len(lines)

    while i < n:
        m_open = FENCE_OPEN_RE.match(lines[i])
        if m_open:
            if buf:
                segments.append(("md", "\n".join(buf)))
                buf = []
            ctype = m_open.group(1).lower()
            custom_title = (m_open.group(2) or "").strip()
            depth = 1
            inner_lines: List[str] = []
            i += 1
            while i < n and depth > 0:
                if FENCE_OPEN_RE.match(lines[i]):
                    depth += 1
                    inner_lines.append(lines[i])
                elif FENCE_CLOSE_RE.match(lines[i]):
                    depth -= 1
                    if depth > 0:
                        inner_lines.append(lines[i])
                else:
                    inner_lines.append(lines[i])
                i += 1
            segments.append(("callout", (ctype, custom_title, "\n".join(inner_lines))))
            continue
        buf.append(lines[i])
        i += 1

    if buf:
        segments.append(("md", "\n".join(buf)))

    html_parts: List[str] = []
    for kind, payload in segments:
        if kind == "md":
            chunk, hids = _extract_heading_ids(payload)
            rendered = _MD_PARSER.render(chunk)
            rendered = _apply_heading_ids(rendered, hids)
            html_parts.append(rendered)
        else:
            ctype, custom_title, inner_md = payload
            meta = CALLOUT_META.get(ctype, {"zh": ctype, "en": ctype.replace("-", " ").title(), "icon": "•"})
            badge = meta["zh"] if lang == "zh" else meta["en"]
            icon = meta["icon"]
            # Avoid duplicating badge if custom_title already starts with badge (e.g., "回归现实：...")
            title_html = ""
            if custom_title:
                clean_title = custom_title
                for prefix in (f"{badge}：", f"{badge}:", f"{badge} ", f"{meta['en']}:", f"{meta['en']} "):
                    if clean_title.startswith(prefix):
                        clean_title = clean_title[len(prefix):].strip()
                if clean_title and clean_title != badge:
                    title_html = f'<span class="callout-title">{html.escape(clean_title)}</span>'
            inner_html = _render_markdown_with_callouts(inner_md, lang=lang)
            html_parts.append(
                f'<aside class="callout callout-{html.escape(ctype)}" data-callout="{html.escape(ctype)}">'
                f'<div class="callout-header">'
                f'<span class="callout-badge"><span class="callout-icon">{icon}</span>{html.escape(badge)}</span>'
                f'{title_html}'
                f'</div>'
                f'<div class="callout-body">\n{inner_html}\n</div>'
                f'</aside>'
            )

    return "\n".join(html_parts)


def render_markdown_skeleton(md_body: str, batch: MathBatchRenderer, lang: str = "zh") -> str:
    """Extract math into batch, render Markdown + callouts + details into HTML with math placeholders."""
    # Strip single leading '# Title' H1 if present because page/section templates already render the module H1
    stripped_body = re.sub(r"^\s*#\s+[^\r\n]+(?:\r?\n)+", "", md_body, count=1)
    # Unescape literal \$ AFTER math extraction -> keep marker so markdown-it doesn't strip backslash awkwardly
    with_math_tokens = extract_math(stripped_body, batch)
    with_math_tokens = with_math_tokens.replace("\\$", "&#36;")
    return _render_markdown_with_callouts(with_math_tokens, lang=lang)


def substitute_math(html_skeleton: str, batch: MathBatchRenderer, mode: str) -> Tuple[str, bool]:
    """Replace @@MATHTOK_NNNNNN@@ with rendered KaTeX HTML (web/pdf) or MathML 3.0 (epub).

    Returns (html_with_math, has_math).
    """
    has_math = False

    def _repl_block_p(m: re.Match) -> str:
        nonlocal has_math
        tok = m.group(1)
        if batch.is_display(tok):
            has_math = True
            rendered = batch.get_mathml(tok) if mode == "epub" else batch.get_html(tok)
            return f'<div class="math-display">{rendered}</div>'
        return m.group(0)

    # Unwrap <p>@@MATHTOK_...@@</p> for display equations so we don't nest <div> inside <p>
    result = re.sub(r"<p>\s*@@(MATHTOK_\d{6})@@\s*</p>", _repl_block_p, html_skeleton)

    def _repl_any(m: re.Match) -> str:
        nonlocal has_math
        has_math = True
        tok = m.group(1)
        rendered = batch.get_mathml(tok) if mode == "epub" else batch.get_html(tok)
        if batch.is_display(tok):
            return f'<div class="math-display">{rendered}</div>'
        return f'<span class="math-inline">{rendered}</span>'

    result = re.sub(r"@@(MATHTOK_\d{6})@@", _repl_any, result)
    return result, has_math


def rewrite_links_and_media(
    html_text: str,
    *,
    target: str,  # "web" | "epub" | "pdf"
    module_id: str,
    root: Path,
    in_scope_ids: Set[str],
    module_title_map: Dict[str, str],
    lang: str = "zh",
) -> Tuple[str, List[str], List[str], bool]:
    """Rewrite doc:/# links and apply L2 SVG override rule for figures.

    Returns (rewritten_html, used_media_en_filenames, used_media_zh_svg_filenames, has_svg).
    """
    used_en: List[str] = []
    used_zh_svg: List[str] = []
    has_svg = False
    media_dir = root / "media"
    media_zh_dir = root / "media_zh"

    # 1. Rewrite cross-module and intra-module links
    def _rewrite_href(m: re.Match) -> str:
        prefix, href, suffix = m.group(1), m.group(2), m.group(3)
        # Cross-module doc:mXXXXX or doc:mXXXXX#anchor
        dm = re.match(r"^doc:(m\d+)(?:#(.*))?$", href)
        if dm:
            dest_mod = dm.group(1)
            dest_anc = dm.group(2) or ""
            if dest_mod in in_scope_ids:
                if target == "web":
                    url = f"{dest_mod}.html" + (f"#{dest_anc}" if dest_anc else "")
                    return f'{prefix}{url}{suffix}'
                elif target == "epub":
                    url = f"{dest_mod}.xhtml" + (f"#{dest_anc}" if dest_anc else "")
                    return f'{prefix}{url}{suffix}'
                else:  # pdf
                    if dest_anc:
                        url = f"#{dest_mod}__{dest_anc}"
                    else:
                        url = f"#mod-{dest_mod}"
                    return f'{prefix}{url}{suffix}'
            else:
                tip = module_title_map.get(dest_mod, dest_mod)
                return f'{prefix}#out-of-scope" class="xref-out-of-scope" title="{html.escape(tip)}" data-target-module="{dest_mod}{suffix}'

        # Intra-module anchor #anchor: scope every anchor per-module in single-file PDF
        if href.startswith("#") and target == "pdf":
            anc = href[1:]
            if anc and anc != "out-of-scope" and not anc.startswith((f"{module_id}__", "mod-", "ch-")):
                return f'{prefix}#{module_id}__{anc}{suffix}'
        return m.group(0)

    html_text = re.sub(r'(<a\b[^>]*\bhref=")([^"]+)(")', _rewrite_href, html_text)

    # Namespace EVERY element id="..." per-module ({module_id}__{id}) in PDF mode so anchors never collide across chapters
    if target == "pdf":
        seen_pdf_ids: Set[str] = set()

        def _ns_id(m: re.Match) -> str:
            pre, val, post = m.group(1), m.group(2), m.group(3)
            if not val:
                return m.group(0)
            scoped = val if val.startswith(f"{module_id}__") else f"{module_id}__{val}"
            if scoped in seen_pdf_ids:
                n = 2
                while f"{scoped}-{n}" in seen_pdf_ids:
                    n += 1
                scoped = f"{scoped}-{n}"
            seen_pdf_ids.add(scoped)
            return f'{pre}{scoped}{post}'

        html_text = re.sub(r'(\bid=")([^"]+)(")', _ns_id, html_text)

    # 2. Rewrite <figure> and <img> with L2 SVG override rule
    def _resolve_img_filename(src: str) -> Optional[str]:
        # Matches ../../media/foo.jpg, ../media/foo.png, media/foo.jpg, etc.
        m = re.search(r"(?:^|/)media/([^/?#]+)$", src.replace("\\", "/"))
        if m:
            return m.group(1)
        m2 = re.search(r"(?:^|/)media_zh/([^/?#]+)$", src.replace("\\", "/"))
        if m2:
            return m2.group(1)
        return None

    def _process_figure(m: re.Match) -> str:
        nonlocal has_svg
        fig_html = m.group(0)
        img_m = re.search(r'<img\b([^>]*?)\bsrc="([^"]+)"([^>]*?)/?>', fig_html, re.IGNORECASE)
        if not img_m:
            return fig_html

        before_src, src, after_src = img_m.group(1), img_m.group(2), img_m.group(3)
        fname = _resolve_img_filename(src)
        if not fname:
            return fig_html

        stem = Path(fname).stem
        svg_name = f"{stem}.svg"
        has_l2_svg = (media_zh_dir / svg_name).is_file()
        has_orig = (media_dir / fname).is_file()

        if has_orig and fname not in used_en:
            used_en.append(fname)
        if has_l2_svg:
            has_svg = True
            if svg_name not in used_zh_svg:
                used_zh_svg.append(svg_name)

        if target == "web":
            en_rel = f"media/{fname}"
            if has_l2_svg:
                zh_rel = f"media_zh/{svg_name}"
                new_img = (
                    f'<img{before_src}src="{zh_rel}" '
                    f'data-zh-src="{zh_rel}" data-en-src="{en_rel}" data-fig-lang="zh" '
                    f'class="figure-img figure-img-svg" loading="lazy"{after_src} />'
                )
                toggle_bar = (
                    '<div class="figure-toolbar">'
                    '<span class="figure-badge figure-badge-l2">中文矢量重绘图</span>'
                    '<button type="button" class="fig-toggle-btn" data-mode="zh" '
                    'title="切换中文矢量重绘图与 OpenStax 英文原图">切换英文原图</button>'
                    '</div>'
                )
                updated = fig_html[: img_m.start()] + toggle_bar + new_img + fig_html[img_m.end() :]
                # Mark figure class
                updated = re.sub(
                    r"^<figure\b",
                    '<figure data-has-l2-svg="true"',
                    updated,
                    count=1,
                )
                return updated
            else:
                new_img = f'<img{before_src}src="{en_rel}" class="figure-img" loading="lazy"{after_src} />'
                return fig_html[: img_m.start()] + new_img + fig_html[img_m.end() :]

        elif target == "epub":
            chosen = f"../images/{svg_name}" if has_l2_svg else f"../images/{fname}"
            new_img = f'<img{before_src}src="{chosen}"{after_src} />'
            return fig_html[: img_m.start()] + new_img + fig_html[img_m.end() :]

        else:  # pdf (publish/print_book.html -> ../media_zh/ or ../media/)
            chosen = f"../media_zh/{svg_name}" if has_l2_svg else f"../media/{fname}"
            cls = "figure-img figure-img-svg" if has_l2_svg else "figure-img"
            new_img = f'<img{before_src}src="{chosen}" class="{cls}"{after_src} />'
            return fig_html[: img_m.start()] + new_img + fig_html[img_m.end() :]

    html_text = re.sub(r"<figure\b[^>]*>.*?</figure>", _process_figure, html_text, flags=re.DOTALL | re.IGNORECASE)

    # Also rewrite any standalone <img> outside <figure>
    def _process_loose_img(m: re.Match) -> str:
        nonlocal has_svg
        before_src, src, after_src = m.group(1), m.group(2), m.group(3)
        fname = _resolve_img_filename(src)
        if not fname:
            return m.group(0)
        stem = Path(fname).stem
        svg_name = f"{stem}.svg"
        has_l2_svg = (media_zh_dir / svg_name).is_file()
        if (media_dir / fname).is_file() and fname not in used_en:
            used_en.append(fname)
        if has_l2_svg:
            has_svg = True
            if svg_name not in used_zh_svg:
                used_zh_svg.append(svg_name)
        if target == "web":
            chosen = f"media_zh/{svg_name}" if has_l2_svg else f"media/{fname}"
        elif target == "epub":
            chosen = f"../images/{svg_name}" if has_l2_svg else f"../images/{fname}"
        else:
            chosen = f"../media_zh/{svg_name}" if has_l2_svg else f"../media/{fname}"
        return f'<img{before_src}src="{chosen}"{after_src} />'

    html_text = re.sub(
        r'<img\b([^>]*?)\bsrc="((?:\.\./)+media/[^"]+)"([^>]*?)/?>',
        _process_loose_img,
        html_text,
        flags=re.IGNORECASE,
    )

    # In PDF mode, open <details class="solution"> by default so solutions print cleanly
    if target == "pdf":
        html_text = re.sub(r"<details\b(?![^>]*\bopen\b)", '<details open="open"', html_text, flags=re.IGNORECASE)

    # Add convenient classes to <table> wrappers in web/pdf for horizontal scrolling on narrow screens
    if target == "web":
        html_text = re.sub(
            r"(<table\b[^>]*>.*?</table>)",
            r'<div class="table-scroll">\1</div>',
            html_text,
            flags=re.DOTALL | re.IGNORECASE,
        )

    return html_text, used_en, used_zh_svg, has_svg


def extract_headings_and_plaintext(html_text: str) -> Tuple[List[Tuple[str, str]], str]:
    """Extract (id, text) list for h2/h3 headings and clean plain text for search indexing."""
    if not html_text.strip():
        return [], ""
    try:
        doc = lxml_html.fragment_fromstring(html_text, create_parent="div")
    except Exception:
        plain = re.sub(r"<[^>]+>", " ", html_text)
        return [], re.sub(r"\s+", " ", html.unescape(plain)).strip()

    headings: List[Tuple[str, str]] = []
    for el in doc.xpath(".//h2 | .//h3"):
        hid = el.get("id") or ""
        txt = "".join(el.itertext()).strip()
        if txt:
            headings.append((hid, re.sub(r"\s+", " ", txt)))

    # Exclude mathml duplicate annotations from plain text so search isn't polluted by raw TeX
    doc_copy = lxml_html.fragment_fromstring(html_text, create_parent="div")
    for ann in doc_copy.xpath(".//*[local-name()='annotation'] | .//*[@class='figure-toolbar']"):
        parent = ann.getparent()
        if parent is not None:
            parent.remove(ann)
    plain = "".join(doc_copy.itertext())
    plain = re.sub(r"\s+", " ", plain).strip()
    return headings, plain


def _split_top_level_blocks(html_text: str) -> List[Tuple[str, str]]:
    """Split rendered HTML into top-level (tag_kind, outer_html) blocks for bilingual alignment."""
    if not html_text.strip():
        return []
    try:
        wrapper = lxml_html.fragment_fromstring(html_text, create_parent="div")
    except Exception:
        return [("block", html_text)]

    blocks: List[Tuple[str, str]] = []
    for child in wrapper:
        if not isinstance(child.tag, str):
            continue
        tag = child.tag.lower()
        serialized = etree.tostring(child, encoding="unicode", method="html")
        # Classify structural anchor types so headings/callouts/figures/tables stay locked in sync
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            kind = f"heading:{tag}"
        elif tag == "aside" and "callout" in (child.get("class") or ""):
            kind = f"callout:{child.get('data-callout') or ''}"
        elif tag == "figure":
            kind = f"figure:{child.get('id') or ''}"
        elif tag == "div" and "table-scroll" in (child.get("class") or ""):
            kind = "table"
        elif tag == "table":
            kind = "table"
        elif tag == "details":
            kind = "details"
        elif tag == "dl":
            kind = "dl"
        else:
            kind = "flow"
        blocks.append((kind, serialized))
    return blocks


def pair_bilingual_html(zh_html: str, en_html: str) -> str:
    """Build anchor-aligned side-by-side bilingual HTML rows (.bilingual-row with .col-zh & .col-en).

    Anchors on headings, callouts, figures, tables, and glossaries so columns never drift even when
    a translator splits or merges a paragraph.
    """
    zh_blocks = _split_top_level_blocks(zh_html)
    en_blocks = _split_top_level_blocks(en_html)
    if not zh_blocks:
        return f'<div class="bilingual-row"><div class="col-zh">{zh_html}</div><div class="col-en">{en_html}</div></div>'
    if not en_blocks:
        return f'<div class="bilingual-row"><div class="col-zh">{zh_html}</div><div class="col-en"></div></div>'

    def _is_anchor(kind: str) -> bool:
        return kind != "flow"

    # Segment both lists into chunks delimited by strong anchors
    rows: List[str] = []
    zi = 0
    ei = 0
    zn = len(zh_blocks)
    en_n = len(en_blocks)

    def _emit_pair(z_list: List[str], e_list: List[str]) -> None:
        if len(z_list) == len(e_list):
            for zb, eb in zip(z_list, e_list):
                rows.append(
                    f'<div class="bilingual-row">'
                    f'<div class="col-zh">{zb}</div>'
                    f'<div class="col-en">{eb}</div>'
                    f'</div>'
                )
        else:
            # Keep flow section grouped together so columns realign cleanly at the next anchor
            rows.append(
                f'<div class="bilingual-row bilingual-row-grouped">'
                f'<div class="col-zh">{"".join(z_list)}</div>'
                f'<div class="col-en">{"".join(e_list)}</div>'
                f'</div>'
            )

    while zi < zn or ei < en_n:
        # Collect flow blocks until next anchor
        z_flow: List[str] = []
        while zi < zn and not _is_anchor(zh_blocks[zi][0]):
            z_flow.append(zh_blocks[zi][1])
            zi += 1
        e_flow: List[str] = []
        while ei < en_n and not _is_anchor(en_blocks[ei][0]):
            e_flow.append(en_blocks[ei][1])
            ei += 1
        if z_flow or e_flow:
            _emit_pair(z_flow, e_flow)

        # Now handle anchors at (zi, ei)
        if zi < zn and ei < en_n:
            zk, zhtml = zh_blocks[zi]
            ek, ehtml = en_blocks[ei]
            if zk == ek or zk.split(":")[0] == ek.split(":")[0]:
                rows.append(
                    f'<div class="bilingual-row bilingual-row-anchor">'
                    f'<div class="col-zh">{zhtml}</div>'
                    f'<div class="col-en">{ehtml}</div>'
                    f'</div>'
                )
                zi += 1
                ei += 1
            else:
                # Look ahead briefly (up to 3 items) to resync on matching anchor
                matched_e = next((k for k in range(ei + 1, min(en_n, ei + 4)) if en_blocks[k][0].split(":")[0] == zk.split(":")[0]), None)
                matched_z = next((k for k in range(zi + 1, min(zn, zi + 4)) if zh_blocks[k][0].split(":")[0] == ek.split(":")[0]), None)
                if matched_e is not None:
                    skipped = "".join(en_blocks[k][1] for k in range(ei, matched_e))
                    rows.append(f'<div class="bilingual-row"><div class="col-zh"></div><div class="col-en">{skipped}</div></div>')
                    ei = matched_e
                elif matched_z is not None:
                    skipped = "".join(zh_blocks[k][1] for k in range(zi, matched_z))
                    rows.append(f'<div class="bilingual-row"><div class="col-zh">{skipped}</div><div class="col-en"></div></div>')
                    zi = matched_z
                else:
                    rows.append(
                        f'<div class="bilingual-row">'
                        f'<div class="col-zh">{zhtml}</div>'
                        f'<div class="col-en">{ehtml}</div>'
                        f'</div>'
                    )
                    zi += 1
                    ei += 1
        elif zi < zn:
            rows.append(f'<div class="bilingual-row"><div class="col-zh">{zh_blocks[zi][1]}</div><div class="col-en"></div></div>')
            zi += 1
        elif ei < en_n:
            rows.append(f'<div class="bilingual-row"><div class="col-zh"></div><div class="col-en">{en_blocks[ei][1]}</div></div>')
            ei += 1

    return "\n".join(rows)


BOOLEAN_ATTRS = {"open", "checked", "disabled", "selected", "readonly", "multiple", "controls"}
XML_SAFE_ID_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.:-]*$")


def html_to_xhtml_fragment(html_fragment: str) -> str:
    """Convert an arbitrary HTML5 fragment (including MathML) into strictly well-formed XHTML5 XML."""
    if not html_fragment.strip():
        return ""

    # Preserve MathML blocks verbatim as placeholders because lxml.html lowercases/strips XML namespaces on <math>
    math_slots: Dict[str, str] = {}

    def _stash_math(m: re.Match) -> str:
        key = f"XHTMLMATHSLOT{len(math_slots):06d}Z"
        snippet = m.group(0)
        # Ensure math namespace is explicit and snippet is clean XML
        if 'xmlns="http://www.w3.org/1998/Math/MathML"' not in snippet:
            snippet = snippet.replace("<math", '<math xmlns="http://www.w3.org/1998/Math/MathML"', 1)
        math_slots[key] = snippet
        return f'<span data-math-slot="{key}"></span>'

    stashed = re.sub(r"<math\b[^>]*>.*?</math>", _stash_math, html_fragment, flags=re.DOTALL | re.IGNORECASE)

    wrapper = lxml_html.fragment_fromstring(stashed, create_parent="div")

    # Sanitize attributes for strict XML/XHTML5 compliance
    seen_ids: Set[str] = set()
    for el in wrapper.iter():
        if not isinstance(el.tag, str):
            continue
        # Remove invalid attribute names (like stray punctuation) and normalize boolean attrs
        for attr in list(el.attrib.keys()):
            val = el.attrib[attr]
            if not re.match(r"^[A-Za-z_:][A-Za-z0-9_.:-]*$", attr):
                del el.attrib[attr]
                continue
            if attr in BOOLEAN_ATTRS and val == "":
                el.attrib[attr] = attr
            if attr == "loading":
                # Not needed in EPUB 3
                del el.attrib[attr]
        # Ensure duplicate IDs within a single XHTML file don't violate EPUBCheck
        if "id" in el.attrib:
            raw_id = el.attrib["id"].strip()
            if not raw_id or not XML_SAFE_ID_RE.match(raw_id):
                raw_id = "id-" + re.sub(r"[^A-Za-z0-9_.:-]", "_", raw_id)
            if raw_id in seen_ids:
                suffix = 2
                while f"{raw_id}-{suffix}" in seen_ids:
                    suffix += 1
                raw_id = f"{raw_id}-{suffix}"
            seen_ids.add(raw_id)
            el.attrib["id"] = raw_id

    # Serialize inner children as XML (produces valid self-closing <img />, <br />, UTF-8 chars, no &nbsp;)
    xml_parts: List[str] = []
    if wrapper.text:
        xml_parts.append(html.escape(wrapper.text, quote=False))
    for child in wrapper:
        xml_parts.append(etree.tostring(child, encoding="unicode", method="xml"))
    xhtml = "".join(xml_parts)

    # Restore MathML blocks
    for key, math_xml in math_slots.items():
        xhtml = xhtml.replace(f'<span data-math-slot="{key}"/>', math_xml)
        xhtml = xhtml.replace(f'<span data-math-slot="{key}"></span>', math_xml)

    # Replace any non-XML HTML named entities that might have survived (e.g., &nbsp;)
    xhtml = xhtml.replace("&nbsp;", "&#160;")
    return xhtml
