"""Print-Grade PDF Builder via Print HTML + Headless Edge/Chrome (--print-to-pdf)."""
from __future__ import annotations

import datetime as dt
import html
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Optional

from .models import (
    BOOK_AUTHORS_EN,
    BOOK_AUTHORS_ZH,
    BOOK_LICENSE_NAME,
    BOOK_LICENSE_URL,
    BOOK_SUBTITLE_ZH,
    BOOK_TITLE_EN,
    BOOK_TITLE_ZH,
    BOOK_UPSTREAM_URL,
    ChapterGroup,
    PART_LABELS_ZH,
    RenderedModule,
    group_chapters,
)


def _esc(s: str) -> str:
    return html.escape(str(s or ""), quote=True)


def detect_chromium_browser(explicit_path: Optional[str] = None) -> Optional[Path]:
    """Auto-detect installed Microsoft Edge or Google Chrome on Windows (or PATH)."""
    candidates: List[Optional[str]] = [explicit_path]
    local_app = os.environ.get("LOCALAPPDATA", "")
    candidates.extend(
        [
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            str(Path(local_app) / r"Microsoft\Edge\Application\msedge.exe") if local_app else None,
            str(Path(local_app) / r"Google\Chrome\Application\chrome.exe") if local_app else None,
            shutil.which("msedge"),
            shutil.which("chrome"),
            shutil.which("chromium"),
            shutil.which("google-chrome"),
        ]
    )
    for c in candidates:
        if c and Path(c).is_file():
            return Path(c)
    return None


def count_pdf_pages(pdf_path: Path) -> int:
    """Lightweight pure-Python PDF page counter (reads /Type /Page objects, excluding /Pages)."""
    data = pdf_path.read_bytes()
    if not data.startswith(b"%PDF-"):
        return 0
    # Match `/Type /Page` not followed by `s` (which would be `/Type /Pages`)
    matches = re.findall(rb"/Type\s*/Page(?![A-Za-z])", data)
    return len(matches)


def build_print_html(
    *,
    publish_dir: Path,
    print_html_path: Path,
    rendered_modules: List[RenderedModule],
    scope: str,
) -> Path:
    """Assemble publish/print_book.html with cover, copyright page, Chinese TOC, and all chapters."""
    chapters = group_chapters([rm.meta for rm in rendered_modules])
    rendered_by_id = {rm.meta.module_id: rm for rm in rendered_modules}
    translated_count = sum(1 for rm in rendered_modules if rm.is_translated)
    scope_desc = {"pilot": "试点版（前言 + 第 1 章 + 第 5 章）", "micro": "微观经济学分册（前言 + 第 1–18 章）", "available": "已译章节版", "full": "完整版（全书 182 模块）"}.get(scope, scope)
    build_date = dt.datetime.now().strftime("%Y-%m-%d")

    # 1. Cover Page
    cover_html = f"""
    <section class="cover-page">
      <div>
        <span class="cover-top-badge">OPENSTAX 开源大学教材 · 简体中文译本</span>
      </div>
      <div class="cover-center">
        <h1 class="cover-title-zh">经济学原理</h1>
        <p class="cover-edition">第三版 · {_esc("微观经济学分册" if scope == "micro" else scope_desc)}</p>
        {'<p class="cover-title-en">Principles of Economics 3e — Microeconomics Volume</p>' if scope == "micro" else ""}
        <p class="cover-title-en">{_esc(BOOK_TITLE_EN)}</p>
        <div class="cover-rule"></div>
        <div class="cover-authors">
          <div>原著作者：{_esc(BOOK_AUTHORS_ZH)}</div>
          <div>原著机构：OpenStax · Rice University（美国莱斯大学）</div>
        </div>
      </div>
      <div class="cover-footer">
        <div>本简体中文译本及 L2 中文矢量重绘图表依据 {_esc(BOOK_LICENSE_NAME)} 开源协议发布。</div>
        <div>英文原著采用 CC BY 4.0 协议公开发布于 {_esc(BOOK_UPSTREAM_URL)} · 构建日期：{build_date}</div>
      </div>
    </section>
    """

    # 2. Copyright & Colophon Page
    copyright_html = f"""
    <section class="front-page">
      <div class="copyright-box">
        <h1>版权与开源许可声明</h1>
        <p><strong>中文书名：</strong>{_esc(BOOK_TITLE_ZH)}</p>
        <p><strong>英文原著：</strong><em>{_esc(BOOK_TITLE_EN)}</em></p>
        <p><strong>原著作者：</strong>{_esc(BOOK_AUTHORS_EN)}</p>
        <p><strong>原著出版：</strong>OpenStax, Rice University（免费下载：{_esc(BOOK_UPSTREAM_URL)}）</p>
        <p><strong>原著许可：</strong>Creative Commons Attribution 4.0 International License (CC BY 4.0)</p>
        <h2>中文译本开源许可（{_esc(BOOK_LICENSE_NAME)}）</h2>
        <p>本简体中文译本、双语标准化术语表及 L2 中文矢量重绘经济学图形，均遵循<strong>知识共享 署名-非商业性使用-相同方式共享 4.0 国际许可协议（CC BY-NC-SA 4.0）</strong>公开发布（{_esc(BOOK_LICENSE_URL)}）。</p>
        <p>您可以在遵守署名、非商业性使用及相同方式共享的前提下自由复制、传播、打印与教学使用本书。</p>
        <h2>本版构建信息</h2>
        <p>构建范围：{_esc(scope_desc)} · 收录模块：{len(rendered_modules)} 节（中文已译：{translated_count} 节）· 生成日期：{build_date}。</p>
        <p>排版引擎：OpenStax 中文开源出版流水线（KaTeX 矢量数学公式 + L2 中文矢量 SVG 图表 + CSS Paged Media）。</p>
      </div>
    </section>
    """

    # 3. Chinese Table of Contents
    toc_parts: List[str] = []
    last_part = None
    for ch in chapters:
        if ch.part != last_part:
            toc_parts.append(f'<div class="toc-part-heading">{_esc(PART_LABELS_ZH.get(ch.part, ch.part))}</div>')
            last_part = ch.part
        sec_lis = []
        for m in ch.modules:
            rm = rendered_by_id[m.module_id]
            sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            en_tag = "" if rm.is_translated else '<span class="toc-en-tag">[英文原版]</span>'
            sec_lis.append(
                f'<li><a href="#mod-{_esc(m.module_id)}">{_esc(sec + rm.title_display)}</a>{en_tag}</li>'
            )
        toc_parts.append(
            '<div class="toc-chapter-block">'
            f'<a class="toc-chapter-title" href="#ch-{ch.chapter_num}">{_esc(ch.label_zh)}</a>'
            f'<ul class="toc-section-list">{"".join(sec_lis)}</ul>'
            '</div>'
        )
    toc_html = f'<section class="toc-page"><h1>目录</h1>{"".join(toc_parts)}</section>'

    # 4. Chapters & Modules
    body_sections: List[str] = []
    for ch in chapters:
        part_zh = PART_LABELS_ZH.get(ch.part, ch.part)
        body_sections.append(
            f'<header id="ch-{ch.chapter_num}" class="chapter-opener" data-running-title="{_esc(ch.label_zh)}">'
            f'<div class="chapter-opener-kicker">{_esc(part_zh)} · {_esc(ch.short_code)}</div>'
            f'<h1 class="chapter-opener-title">{_esc(ch.label_zh)}</h1>'
            f'<p class="chapter-opener-en">{_esc(ch.title_en)}</p>'
            "</header>"
        )
        for m in ch.modules:
            rm = rendered_by_id[m.module_id]
            sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            en_badge = "" if rm.is_translated else '<div class="print-en-badge">本节暂未完成中文翻译，当前为 OpenStax 英文原版</div>'
            sub_en = (
                f'<p class="module-section-en">{_esc(rm.title_en)}</p>'
                if rm.title_en and rm.title_en != rm.title_display
                else ""
            )
            body_sections.append(
                f'<section id="mod-{_esc(m.module_id)}" class="module-section">'
                '<div class="module-section-header">'
                f'<h2 class="module-section-title">{_esc(sec + rm.title_display)}</h2>'
                f"{sub_en}"
                f"{en_badge}"
                "</div>"
                f'<div class="module-body">{rm.pdf_html}</div>'
                "</section>"
            )

    if publish_dir.resolve() == print_html_path.parent.resolve():
        katex_css_href = "node_modules/katex/dist/katex.min.css"
        print_css_href = "assets/print.css"
    else:
        katex_css_href = (publish_dir / "node_modules/katex/dist/katex.min.css").resolve().as_uri()
        print_css_href = (publish_dir / "assets/print.css").resolve().as_uri()
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <title>{_esc(BOOK_TITLE_ZH)} — {_esc(BOOK_TITLE_EN)}</title>
  <link rel="stylesheet" href="{katex_css_href}" />
  <link rel="stylesheet" href="{print_css_href}" />
</head>
<body>
  {cover_html}
  {copyright_html}
  {toc_html}
  <main>
    {"".join(body_sections)}
  </main>
</body>
</html>
"""
    print_html_path.parent.mkdir(parents=True, exist_ok=True)
    print_html_path.write_text(full_html, encoding="utf-8")
    return print_html_path


def _css_string(s: str) -> str:
    """Escape a string for safe embedding inside a CSS content: "..." declaration."""
    return str(s or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def _run_chromium_print_pdf(
    *,
    print_html_path: Path,
    output_pdf: Path,
    browser_override: Optional[str] = None,
    timeout: int = 90,
) -> Dict[str, object]:
    """Render an HTML file to a print-grade PDF via Headless Edge/Chrome with strict timeout."""
    browser = detect_chromium_browser(browser_override)
    if not browser:
        raise RuntimeError(
            "Could not find Microsoft Edge (msedge.exe) or Google Chrome (chrome.exe) for headless PDF printing."
        )

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    if output_pdf.exists():
        output_pdf.unlink()

    file_uri = print_html_path.resolve().as_uri()

    # Isolated temporary user-data-dir so any running Edge/Chrome session never interferes
    with tempfile.TemporaryDirectory(prefix="econ3e_pdf_") as tmp_profile:
        cmd = [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-extensions",
            "--allow-file-access-from-files",
            "--no-pdf-header-footer",
            f"--user-data-dir={tmp_profile}",
            f"--print-to-pdf={output_pdf.resolve()}",
            file_uri,
        ]
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            check=False,
        )

    if not output_pdf.is_file() or output_pdf.stat().st_size < 1024:
        err = proc.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Headless PDF generation failed (browser={browser.name}, exit={proc.returncode}): {err[:600]}"
        )

    header = output_pdf.read_bytes()[:8]
    if not header.startswith(b"%PDF-"):
        raise RuntimeError(f"Generated file does not have a valid %PDF- header: {output_pdf}")

    pages = count_pdf_pages(output_pdf)
    return {
        "path": str(output_pdf),
        "print_html": str(print_html_path),
        "browser": str(browser),
        "bytes": output_pdf.stat().st_size,
        "pages": pages,
    }


def build_chapter_print_html(
    *,
    publish_dir: Path,
    print_html_path: Path,
    chapter: ChapterGroup,
    rendered_modules: List[RenderedModule],
) -> Path:
    """Assemble standalone chapter print HTML with chapter cover header, outline, modules, and CC BY-NC-SA 4.0 footer."""
    rendered_by_id = {rm.meta.module_id: rm for rm in rendered_modules}
    part_zh = PART_LABELS_ZH.get(chapter.part, chapter.part)
    translated_count = sum(1 for rm in rendered_modules if rm.is_translated)
    svg_count = len({svg for rm in rendered_modules for svg in rm.used_media_zh_svg})
    build_date = dt.datetime.now().strftime("%Y-%m-%d")

    # Compact section outline when chapter has 2+ modules
    outline_html = ""
    if len(chapter.modules) >= 2:
        outline_items: List[str] = []
        for m in chapter.modules:
            rm = rendered_by_id[m.module_id]
            sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            outline_items.append(
                f'<li><a href="#mod-{_esc(m.module_id)}">{_esc(sec + rm.title_display)}</a></li>'
            )
        outline_html = (
            '<nav class="chapter-pdf-outline" aria-label="本章小节目录">'
            '<div class="chapter-pdf-outline-title">本章目录</div>'
            f'<ol>{"".join(outline_items)}</ol>'
            "</nav>"
        )

    # Chapter cover header banner (page 1 top, no wasted blank page)
    svg_info = f" · L2 中文矢量图：{svg_count} 幅" if svg_count else ""
    cover_header_html = f"""
    <header id="ch-{chapter.chapter_num}" class="chapter-pdf-cover">
      <div class="chapter-pdf-cover-top">
        <span class="chapter-pdf-badge">OPENSTAX 开源大学教材 · 简体中文译本</span>
        <span>{_esc(part_zh)} · {_esc(chapter.short_code)}</span>
      </div>
      <h1 class="chapter-pdf-title">{_esc(chapter.label_zh)}</h1>
      <p class="chapter-pdf-title-en">{_esc(chapter.title_en)}</p>
      <div class="chapter-pdf-meta">
        <div>原著：《{_esc(BOOK_TITLE_ZH)}》（<em>{_esc(BOOK_TITLE_EN)}</em>）· {_esc(BOOK_AUTHORS_EN)} · OpenStax / Rice University</div>
        <div>收录小节：{len(rendered_modules)} 节（中文已译：{translated_count} 节）{svg_info} · 开源协议：{_esc(BOOK_LICENSE_NAME)} · 构建日期：{build_date}</div>
      </div>
    </header>
    """

    # Module sections
    body_sections: List[str] = []
    for idx, m in enumerate(chapter.modules):
        rm = rendered_by_id[m.module_id]
        sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
        en_badge = "" if rm.is_translated else '<div class="print-en-badge">本节暂未完成中文翻译，当前为 OpenStax 英文原版</div>'
        sub_en = (
            f'<p class="module-section-en">{_esc(rm.title_en)}</p>'
            if rm.title_en and rm.title_en != rm.title_display
            else ""
        )
        # For single-module Preface, avoid duplicating an identical H2 header right under the cover banner
        if len(chapter.modules) == 1 and chapter.chapter_num == 0 and rm.title_display == chapter.title_zh:
            header_block = f"{en_badge}"
        else:
            header_block = (
                '<div class="module-section-header">'
                f'<h2 class="module-section-title">{_esc(sec + rm.title_display)}</h2>'
                f"{sub_en}"
                f"{en_badge}"
                "</div>"
            )
        body_sections.append(
            f'<section id="mod-{_esc(m.module_id)}" class="module-section">'
            f"{header_block}"
            f'<div class="module-body">{rm.pdf_html}</div>'
            "</section>"
        )

    # Attribution & CC BY-NC-SA 4.0 Colophon Footer
    footer_html = f"""
    <footer class="chapter-pdf-footer">
      <div><strong>版权与开源署名声明：</strong>本章节节选自《{_esc(BOOK_TITLE_ZH)}》（简体中文译本），原著为 OpenStax / Rice University 发布的 <em>{_esc(BOOK_TITLE_EN)}</em>（作者：{_esc(BOOK_AUTHORS_EN)}，免费获取：{_esc(BOOK_UPSTREAM_URL)}，CC BY 4.0）。</div>
      <div>本简体中文译本、双语术语及 L2 中文矢量重绘图表均依据 <strong>{_esc(BOOK_LICENSE_NAME)}</strong> 开源许可协议发布（{_esc(BOOK_LICENSE_URL)}）。构建日期：{build_date}。</div>
    </footer>
    """

    if publish_dir.resolve() == print_html_path.parent.resolve():
        katex_css_href = "node_modules/katex/dist/katex.min.css"
        print_css_href = "assets/print.css"
    else:
        katex_css_href = (publish_dir / "node_modules/katex/dist/katex.min.css").resolve().as_uri()
        print_css_href = (publish_dir / "assets/print.css").resolve().as_uri()

    running_top_left = _css_string(f"经济学原理（第三版）· {chapter.label_zh}")
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <title>{_esc(chapter.label_zh)} — {_esc(BOOK_TITLE_ZH)}</title>
  <link rel="stylesheet" href="{katex_css_href}" />
  <link rel="stylesheet" href="{print_css_href}" />
  <style>
    @page {{
      @top-left {{
        content: "{running_top_left}";
      }}
    }}
    @page :first {{
      margin-top: 16mm;
      @top-left {{ content: none; }}
      @top-right {{ content: none; }}
    }}
  </style>
</head>
<body class="standalone-chapter-pdf">
  {cover_header_html}
  {outline_html}
  <main>
    {"".join(body_sections)}
  </main>
  {footer_html}
</body>
</html>
"""
    print_html_path.parent.mkdir(parents=True, exist_ok=True)
    print_html_path.write_text(full_html, encoding="utf-8")
    return print_html_path


def build_chapter_pdf(
    *,
    root: Path,
    publish_dir: Path,
    output_pdf: Path,
    chapter: ChapterGroup,
    rendered_modules: List[RenderedModule],
    browser_override: Optional[str] = None,
    timeout: int = 90,
) -> Dict[str, object]:
    """Generate publish/print_chapter_<slug>.html and render standalone dist/chapters/<slug>.pdf."""
    print_html_path = root / "publish" / f"print_chapter_{chapter.chapter_slug}.html"
    build_chapter_print_html(
        publish_dir=publish_dir,
        print_html_path=print_html_path,
        chapter=chapter,
        rendered_modules=rendered_modules,
    )
    res = _run_chromium_print_pdf(
        print_html_path=print_html_path,
        output_pdf=output_pdf,
        browser_override=browser_override,
        timeout=timeout,
    )
    res["chapter_slug"] = chapter.chapter_slug
    res["modules"] = len(rendered_modules)
    res["svg_count"] = len({svg for rm in rendered_modules for svg in rm.used_media_zh_svg})
    return res


def build_pdf(
    *,
    root: Path,
    publish_dir: Path,
    output_pdf: Path,
    rendered_modules: List[RenderedModule],
    scope: str,
    browser_override: Optional[str] = None,
    timeout: int = 90,
) -> Dict[str, object]:
    """Generate publish/print_book.html (print_book_<scope>.html for micro) and render print-grade PDF using Headless Edge/Chrome."""
    print_html_path = root / "publish" / ("print_book_micro.html" if scope == "micro" else "print_book.html")
    build_print_html(
        publish_dir=publish_dir,
        print_html_path=print_html_path,
        rendered_modules=rendered_modules,
        scope=scope,
    )
    return _run_chromium_print_pdf(
        print_html_path=print_html_path,
        output_pdf=output_pdf,
        browser_override=browser_override,
        timeout=timeout,
    )
