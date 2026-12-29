"""Interactive Offline-Capable Web Ebook Builder (dist/web/)."""
from __future__ import annotations

import datetime as dt
import html
import json
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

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
    DOMAIN_LABELS_ZH,
    GlossaryEntry,
    PART_LABELS_ZH,
    RenderedModule,
    group_chapters,
)


def _esc(s: str) -> str:
    return html.escape(str(s or ""), quote=True)


def _render_sidebar_toc(
    chapters: List[ChapterGroup],
    rendered_by_id: Dict[str, RenderedModule],
    active_page: str,
) -> str:
    parts_html: List[str] = []
    last_part = None
    for ch in chapters:
        if ch.part != last_part:
            part_label = PART_LABELS_ZH.get(ch.part, ch.part)
            parts_html.append(f'<div class="toc-part-label">{_esc(part_label)}</div>')
            last_part = ch.part

        is_ch_active = any(m.module_id == active_page for m in ch.modules)
        open_attr = ' open="open"' if is_ch_active or len(chapters) <= 5 else ""
        items: List[str] = []
        for m in ch.modules:
            rm = rendered_by_id.get(m.module_id)
            title = rm.title_display if rm else (m.title_zh or m.title_en)
            cls = "toc-module-link active" if m.module_id == active_page else "toc-module-link"
            sec = f'<span class="toc-sec-num">{_esc(m.section_num)}</span>' if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            dot = "" if (rm and rm.is_translated) else '<span class="toc-en-dot" title="英文原版（待译）">EN</span>'
            items.append(
                f'<li><a class="{cls}" href="{_esc(m.module_id)}.html">{sec}<span>{_esc(title)}</span>{dot}</a></li>'
            )

        parts_html.append(
            f'<details class="toc-chapter"{open_attr}>'
            f'<summary class="toc-chapter-summary">{_esc(ch.label_zh)}</summary>'
            f'<ul class="toc-module-list">{"".join(items)}</ul>'
            f'</details>'
        )

    idx_cls = "sidebar-pill active" if active_page == "__index__" else "sidebar-pill"
    gl_cls = "sidebar-pill active" if active_page == "__glossary__" else "sidebar-pill"
    ab_cls = "sidebar-pill active" if active_page == "__about__" else "sidebar-pill"

    return (
        '<aside class="sidebar" aria-label="全书目录">'
        '<div class="sidebar-nav-links">'
        f'<a class="{idx_cls}" href="index.html">首页</a>'
        f'<a class="{gl_cls}" href="glossary.html">术语表</a>'
        f'<a class="{ab_cls}" href="about.html">版权</a>'
        '</div>'
        f'{"".join(parts_html)}'
        '</aside>'
    )


def _render_shell(
    *,
    page_title: str,
    topbar_crumb: str,
    sidebar_html: str,
    main_html: str,
    show_bilingual_btn: bool = False,
    include_katex: bool = True,
) -> str:
    katex_link = '<link rel="stylesheet" href="assets/katex/katex.min.css" />' if include_katex else ""
    bilingual_btn = (
        '<button type="button" id="btn-bilingual" class="tool-btn" title="切换纯中文与中英双语对照视图">纯中文 / 对照</button>'
        if show_bilingual_btn
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{_esc(page_title)} — {_esc(BOOK_TITLE_ZH)}</title>
  {katex_link}
  <link rel="stylesheet" href="assets/web.css" />
</head>
<body>
  <header class="topbar">
    <div class="topbar-left">
      <button type="button" id="btn-sidebar" class="tool-btn tool-btn-icon" title="展开/收起目录" aria-label="切换目录">☰</button>
      <a class="brand-link" href="index.html">
        <span class="brand-mark">经</span>
        <span>{_esc(BOOK_TITLE_ZH)}</span>
      </a>
      <span class="breadcrumb-sep">/</span>
      <span class="topbar-crumb">{_esc(topbar_crumb)}</span>
    </div>
    <div class="topbar-right">
      {bilingual_btn}
      <button type="button" id="btn-search" class="tool-btn" title="全文检索 (Ctrl+K 或 /)">🔍 搜索 <span class="kbd-hint">/</span></button>
      <button type="button" id="btn-font-dec" class="tool-btn tool-btn-icon" title="缩小字号" aria-label="缩小字号">A-</button>
      <button type="button" id="btn-font-inc" class="tool-btn tool-btn-icon" title="增大字号" aria-label="增大字号">A+</button>
      <button type="button" id="btn-theme" class="tool-btn" title="切换深浅主题">☾ 深色</button>
    </div>
  </header>

  <div class="layout">
    {sidebar_html}
    <main class="main-content">
      <div class="article-container">
        {main_html}
        <footer class="site-footer">
          <div>
            <strong>{_esc(BOOK_TITLE_ZH)}</strong>（原著：<em>{_esc(BOOK_TITLE_EN)}</em>，OpenStax / Rice University）。
            原著由 <a href="{_esc(BOOK_UPSTREAM_URL)}" target="_blank" rel="noopener">OpenStax</a> 依据 CC BY 4.0 协议公开发布；本简体中文译本及重绘矢量图表采用
            <a href="{_esc(BOOK_LICENSE_URL)}" target="_blank" rel="noopener">{_esc(BOOK_LICENSE_NAME)}</a> 协议发布。
            <a href="about.html">查看完整版权与致谢声明</a>。
          </div>
        </footer>
      </div>
    </main>
  </div>

  <div id="search-backdrop" class="search-backdrop" role="dialog" aria-modal="true" aria-label="全书搜索">
    <div class="search-dialog">
      <div class="search-input-wrap">
        <span>🔍</span>
        <input id="search-modal-input" class="search-modal-input" type="search" placeholder="搜索中英文正文、章节标题或核心术语…" autocomplete="off" />
        <span class="kbd-hint">ESC</span>
      </div>
      <div id="search-results" class="search-results"></div>
    </div>
  </div>

  <script src="assets/glossary_data.js"></script>
  <script src="assets/search_index.js"></script>
  <script src="assets/web.js"></script>
</body>
</html>
"""


def build_web_ebook(
    *,
    root: Path,
    publish_dir: Path,
    dist_web: Path,
    rendered_modules: List[RenderedModule],
    glossary_entries: List[GlossaryEntry],
    scope: str,
) -> Dict[str, int]:
    """Generate the complete offline-capable interactive Web Ebook in dist/web/."""
    if dist_web.exists():
        shutil.rmtree(dist_web)
    assets_dir = dist_web / "assets"
    katex_dest = assets_dir / "katex"
    media_dest = dist_web / "media"
    media_zh_dest = dist_web / "media_zh"
    assets_dir.mkdir(parents=True, exist_ok=True)
    media_dest.mkdir(parents=True, exist_ok=True)
    media_zh_dest.mkdir(parents=True, exist_ok=True)

    # 1. Copy static assets (web.css, web.js, offline KaTeX CSS & fonts)
    shutil.copy2(publish_dir / "assets" / "web.css", assets_dir / "web.css")
    shutil.copy2(publish_dir / "assets" / "web.js", assets_dir / "web.js")

    katex_src = publish_dir / "node_modules" / "katex" / "dist"
    if katex_src.is_dir():
        katex_dest.mkdir(parents=True, exist_ok=True)
        for fname in ("katex.min.css", "katex.min.js"):
            if (katex_src / fname).is_file():
                shutil.copy2(katex_src / fname, katex_dest / fname)
        if (katex_src / "fonts").is_dir():
            shutil.copytree(katex_src / "fonts", katex_dest / "fonts", dirs_exist_ok=True)

    # 2. Copy referenced media/ and media_zh/*.svg assets
    copied_en: Set[str] = set()
    copied_zh_svg: Set[str] = set()
    for rm in rendered_modules:
        for fname in rm.used_media_en:
            if fname not in copied_en:
                src = root / "media" / fname
                if src.is_file():
                    shutil.copy2(src, media_dest / fname)
                    copied_en.add(fname)
        for svg_name in rm.used_media_zh_svg:
            if svg_name not in copied_zh_svg:
                src = root / "media_zh" / svg_name
                if src.is_file():
                    shutil.copy2(src, media_zh_dest / svg_name)
                    copied_zh_svg.add(svg_name)

    # 3. Build data bundles as JS globals so file:// works with zero CORS issues
    glossary_map: Dict[str, Dict[str, str]] = {}
    for g in glossary_entries:
        glossary_map[g.en.lower()] = {
            "en": g.en,
            "zh": g.zh or g.en,
            "domain": g.domain,
            "def": g.definition_zh or g.definition_en,
        }
    (assets_dir / "glossary_data.js").write_text(
        "window.__ECON_GLOSSARY__ = " + json.dumps(glossary_map, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    rendered_by_id = {rm.meta.module_id: rm for rm in rendered_modules}
    chapters = group_chapters([rm.meta for rm in rendered_modules])
    chapter_label_by_num = {ch.chapter_num: ch.label_zh for ch in chapters}

    search_docs = []
    for rm in rendered_modules:
        # Keep index snappy while preserving rich bilingual full-text search
        search_docs.append(
            {
                "id": rm.meta.module_id,
                "url": f"{rm.meta.module_id}.html",
                "chapter": chapter_label_by_num.get(rm.meta.chapter_num, rm.meta.chapter_slug),
                "section": rm.meta.section_num,
                "title_zh": rm.title_zh or rm.title_display,
                "title_en": rm.title_en,
                "text_zh": rm.plain_text_zh[:18000],
                "text_en": rm.plain_text_en[:18000],
            }
        )
    (assets_dir / "search_index.js").write_text(
        "window.__ECON_SEARCH_INDEX__ = " + json.dumps(search_docs, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # 4. Write individual module pages
    for idx, rm in enumerate(rendered_modules):
        prev_rm = rendered_modules[idx - 1] if idx > 0 else None
        next_rm = rendered_modules[idx + 1] if idx + 1 < len(rendered_modules) else None
        ch_label = chapter_label_by_num.get(rm.meta.chapter_num, rm.meta.chapter_slug)

        status_pill = (
            '<span class="status-pill status-pill-zh">简体中文译本</span>'
            if rm.is_translated
            else '<span class="status-pill status-pill-en">英文原版（待译）</span>'
        )
        en_notice = (
            ""
            if rm.is_translated
            else (
                '<div class="status-banner status-banner-en">'
                '<span>⚠ 本节尚未完成中文翻译，当前自动回退显示 OpenStax 英文原版内容。</span>'
                '</div>'
            )
        )
        sec_badge = f"§ {rm.meta.section_num}" if (rm.meta.section_num and not (rm.meta.chapter_num == 0 and rm.meta.section_num in ("0", "0.0"))) else ""
        kicker_parts = [p for p in [PART_LABELS_ZH.get(rm.meta.part, ""), ch_label, sec_badge] if p]

        if rm.is_translated and rm.web_bilingual_html:
            body_section = (
                '<div class="bilingual-header-bar">'
                '<div>简体中文译文</div>'
                '<div>OpenStax English Original</div>'
                '</div>'
                f'<div class="article-body">{rm.web_bilingual_html}</div>'
            )
        else:
            body_section = f'<div class="article-body">{rm.web_html}</div>'

        pager_prev = (
            f'<a class="pager-card pager-prev" href="{_esc(prev_rm.meta.module_id)}.html">'
            f'<span class="pager-dir">← 上一节</span>'
            f'<span class="pager-title">{_esc(prev_rm.meta.section_num + " " if prev_rm.meta.section_num else "")}{_esc(prev_rm.title_display)}</span>'
            f'</a>'
            if prev_rm
            else "<div></div>"
        )
        pager_next = (
            f'<a class="pager-card pager-next" href="{_esc(next_rm.meta.module_id)}.html">'
            f'<span class="pager-dir">下一节 →</span>'
            f'<span class="pager-title">{_esc(next_rm.meta.section_num + " " if next_rm.meta.section_num else "")}{_esc(next_rm.title_display)}</span>'
            f'</a>'
            if next_rm
            else "<div></div>"
        )

        sub_en_html = (
            f'<p class="module-subtitle-en">{_esc(rm.title_en)}</p>'
            if rm.title_en and rm.title_en != rm.title_display
            else ""
        )

        main_html = (
            '<article>'
            '<header class="module-header">'
            f'<div class="module-kicker"><span>{_esc(" · ".join(kicker_parts))}</span> {status_pill}</div>'
            f'<h1 class="module-title">{_esc(rm.title_display)}</h1>'
            f'{sub_en_html}'
            f'{en_notice}'
            '</header>'
            f'{body_section}'
            f'<nav class="pager" aria-label="章节导航">{pager_prev}{pager_next}</nav>'
            '</article>'
        )

        sidebar = _render_sidebar_toc(chapters, rendered_by_id, rm.meta.module_id)
        page_html = _render_shell(
            page_title=f"{rm.meta.section_num} {rm.title_display}".strip(),
            topbar_crumb=f"{ch_label} / {rm.title_display}",
            sidebar_html=sidebar,
            main_html=main_html,
            show_bilingual_btn=rm.is_translated,
            include_katex=True,
        )
        (dist_web / f"{rm.meta.module_id}.html").write_text(page_html, encoding="utf-8")

    # 5. Write index.html (Cover + Progress Dashboard + Chapter Cards)
    translated_count = sum(1 for rm in rendered_modules if rm.is_translated)
    total_count = len(rendered_modules)
    first_href = f"{rendered_modules[0].meta.module_id}.html" if rendered_modules else "about.html"

    chapter_cards_by_part: List[str] = []
    last_part = None
    for ch in chapters:
        if ch.part != last_part:
            if last_part is not None:
                chapter_cards_by_part.append("</div>")
            chapter_cards_by_part.append(f'<h2>{_esc(PART_LABELS_ZH.get(ch.part, ch.part))}</h2><div class="toc-grid">')
            last_part = ch.part
        ch_translated = sum(1 for m in ch.modules if rendered_by_id[m.module_id].is_translated)
        badge_cls = "status-pill-zh" if ch_translated == len(ch.modules) else "status-pill-en"
        badge_txt = f"已译 {ch_translated}/{len(ch.modules)}"
        links = []
        for m in ch.modules:
            rm = rendered_by_id[m.module_id]
            sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            links.append(f'<li><a href="{_esc(m.module_id)}.html">{_esc(sec + rm.title_display)}</a></li>')
        chapter_cards_by_part.append(
            '<section class="chapter-card">'
            '<div class="chapter-card-head">'
            f'<h3 class="chapter-card-title">{_esc(ch.label_zh)}</h3>'
            f'<span class="status-pill {badge_cls}">{badge_txt}</span>'
            '</div>'
            f'<p class="chapter-card-en">{_esc(ch.title_en)}</p>'
            f'<ul class="chapter-card-links">{"".join(links)}</ul>'
            '</section>'
        )
    if last_part is not None:
        chapter_cards_by_part.append("</div>")

    scope_label = {"pilot": "试点版（前言 + 第1章 + 第5章）", "micro": "微观经济学分册（前言 + 第1–18章）", "available": "已译章节版", "full": "完整版（全书182模块）"}.get(scope, scope)
    index_main = f"""
    <section class="hero-card">
      <div class="hero-badge">{_esc(BOOK_SUBTITLE_ZH)} · {_esc(scope_label)}</div>
      <h1 class="hero-title">{_esc(BOOK_TITLE_ZH)}</h1>
      <p class="hero-subtitle"><em>{_esc(BOOK_TITLE_EN)}</em></p>
      <p class="hero-meta">原著作者：{_esc(BOOK_AUTHORS_ZH)}<br />开源协议：{_esc(BOOK_LICENSE_NAME)}（保留 OpenStax / Rice University 原著署名）</p>
      <div class="hero-actions">
        <a class="hero-btn hero-btn-primary" href="{_esc(first_href)}">开始阅读 →</a>
        <a class="hero-btn hero-btn-ghost" href="glossary.html">双语核心术语表（{len(glossary_entries)} 条）</a>
        <a class="hero-btn hero-btn-ghost" href="about.html">版权与使用说明</a>
      </div>
    </section>

    <section class="stats-grid" aria-label="构建统计">
      <div class="stat-card"><div class="stat-value">{total_count}</div><div class="stat-label">本版收录模块数</div></div>
      <div class="stat-card"><div class="stat-value">{translated_count} / {total_count}</div><div class="stat-label">已完成中文翻译</div></div>
      <div class="stat-card"><div class="stat-value">{len(copied_zh_svg)}</div><div class="stat-label">L2 中文矢量重绘图</div></div>
      <div class="stat-card"><div class="stat-value">{len(glossary_entries)}</div><div class="stat-label">标准化双语术语</div></div>
    </section>

    <section class="article-body">
      {"".join(chapter_cards_by_part)}
    </section>
    """
    (dist_web / "index.html").write_text(
        _render_shell(
            page_title="首页",
            topbar_crumb="全书目录",
            sidebar_html=_render_sidebar_toc(chapters, rendered_by_id, "__index__"),
            main_html=index_main,
            show_bilingual_btn=False,
            include_katex=False,
        ),
        encoding="utf-8",
    )

    # 6. Write glossary.html
    sorted_glossary = sorted(glossary_entries, key=lambda x: x.en.lower())
    letters = sorted({(g.en[0].upper() if g.en and g.en[0].isalpha() else "#") for g in sorted_glossary})
    alpha_btns = ['<button type="button" class="alpha-btn active" data-alpha="ALL">全部</button>'] + [
        f'<button type="button" class="alpha-btn" data-alpha="{lt}">{lt}</button>' for lt in letters
    ]
    domain_options = ['<option value="all">全部学科领域</option>'] + [
        f'<option value="{_esc(d)}">{_esc(DOMAIN_LABELS_ZH.get(d, d))}</option>'
        for d in sorted({g.domain for g in sorted_glossary})
    ]

    mod_link_map = {rm.meta.module_id: f"{rm.meta.module_id}.html" for rm in rendered_modules}
    g_cards_html: List[str] = []
    for g in sorted_glossary:
        letter = g.en[0].upper() if g.en and g.en[0].isalpha() else "#"
        dom_label = DOMAIN_LABELS_ZH.get(g.domain, g.domain)
        aliases = f' <span style="color:var(--text-muted);font-size:0.84rem;">（又译：{_esc("、".join(g.aliases_zh))}）</span>' if g.aliases_zh else ""
        ref_links = []
        for mid in g.modules[:5]:
            if mid in mod_link_map:
                rm_ref = rendered_by_id[mid]
                lbl = rm_ref.meta.section_num or mid
                ref_links.append(f'<a href="{_esc(mod_link_map[mid])}">§{_esc(lbl)}</a>')
            else:
                ref_links.append(f'<span>{_esc(mid)}</span>')
        refs_html = f'<div style="margin-top:6px;font-size:0.78rem;color:var(--text-muted);">出现位置：{" · ".join(ref_links)}</div>' if ref_links else ""
        search_hay = f"{g.en} {g.zh} {' '.join(g.aliases_zh)} {g.definition_zh} {g.definition_en}".lower()
        g_cards_html.append(
            f'<div class="glossary-entry-card" data-letter="{letter}" data-domain="{_esc(g.domain)}" data-search="{_esc(search_hay)}">'
            f'<div class="gt-head"><span class="gt-zh">{_esc(g.zh or g.en)}{aliases}</span><span class="gt-domain">{_esc(dom_label)}</span></div>'
            f'<div class="gt-en">{_esc(g.en)}</div>'
            f'<div class="gt-def">{_esc(g.definition_zh or g.definition_en or "（待补充中文释义）")}</div>'
            f'{refs_html}'
            f'</div>'
        )

    glossary_main = f"""
    <header class="module-header">
      <div class="module-kicker">全书双语术语对照系统</div>
      <h1 class="module-title">经济学核心双语术语表</h1>
      <p class="module-subtitle-en">Master Bilingual Economics Glossary (English – Simplified Chinese)</p>
    </header>
    <div class="glossary-controls">
      <input id="glossary-search-input" class="glossary-search-input" type="search" placeholder="输入中文译名、英文术语或释义关键词实时筛选…" />
      <select id="glossary-domain-filter" class="glossary-filter-select">{"".join(domain_options)}</select>
      <span style="font-size:0.86rem;color:var(--text-muted);">当前显示 <strong id="glossary-visible-count">{len(sorted_glossary)}</strong> / {len(sorted_glossary)} 条</span>
    </div>
    <div class="alpha-bar">{"".join(alpha_btns)}</div>
    <div id="glossary-list">{"".join(g_cards_html) or '<p>当前尚未加载 canonical_glossary.json 术语数据。</p>'}</div>
    """
    (dist_web / "glossary.html").write_text(
        _render_shell(
            page_title="双语术语表",
            topbar_crumb="双语核心术语表",
            sidebar_html=_render_sidebar_toc(chapters, rendered_by_id, "__glossary__"),
            main_html=glossary_main,
            show_bilingual_btn=False,
            include_katex=False,
        ),
        encoding="utf-8",
    )

    # 7. Write about.html (Copyright & Attribution)
    build_date = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    about_main = f"""
    <header class="module-header">
      <div class="module-kicker">版权与开源许可</div>
      <h1 class="module-title">版权声明与翻译说明</h1>
      <p class="module-subtitle-en">Copyright, OpenStax Attribution &amp; Translation Notes</p>
    </header>
    <div class="article-body">
      <h2>原著署名（OpenStax Attribution）</h2>
      <p>本书译自美国莱斯大学（Rice University）旗下非营利开源教材项目 OpenStax 发布的《<em>{_esc(BOOK_TITLE_EN)}</em>》（原著作者：{_esc(BOOK_AUTHORS_EN)}）。</p>
      <p>英文原著免费获取地址：<a href="{_esc(BOOK_UPSTREAM_URL)}" target="_blank" rel="noopener">{_esc(BOOK_UPSTREAM_URL)}</a>，原著采用知识共享署名 4.0 国际许可协议（CC BY 4.0）发布。</p>

      <h2>简体中文译本许可（{_esc(BOOK_LICENSE_NAME)}）</h2>
      <p>本简体中文译本、双语标准化术语库及 L2 中文矢量重绘经济学图表均采用 <strong>知识共享 署名-非商业性使用-相同方式共享 4.0 国际许可协议（CC BY-NC-SA 4.0）</strong> 发布。</p>
      <ul>
        <li><strong>署名（BY）</strong>：您必须保留 OpenStax / Rice University 原著署名与本中文译本来源说明，并提供许可协议链接。</li>
        <li><strong>非商业性使用（NC）</strong>：您不得将本译本用于商业目的。</li>
        <li><strong>相同方式共享（SA）</strong>：如果您再混合、转换或者基于本译本进行创作，您必须基于相同的许可协议分发您的贡献。</li>
      </ul>

      <h2>阅读与功能指南</h2>
      <ul>
        <li><strong>中英双语对照</strong>：在已翻译章节点击顶部“纯中文 / 对照”按钮，可按段落与模块锚点并排对照 OpenStax 英文原版。</li>
        <li><strong>L2 中文矢量图表切换</strong>：凡标注“中文矢量重绘图”的经济学模型图，均可点击右上角按钮即时与 OpenStax 英文原图切换比对。</li>
        <li><strong>悬停术语卡片</strong>：正文带虚线下划线的经济学核心术语均关联全书标准化双语术语库，悬停或点击即可查看定义。</li>
        <li><strong>离线全文检索</strong>：按 <code>Ctrl+K</code> 或 <code>/</code> 即可在完全离线环境中同时检索中英文正文与术语。</li>
      </ul>

      <h2>构建信息</h2>
      <p>构建范围：{_esc(scope_label)} · 收录模块：{total_count} 节（已译 {translated_count} 节）· 构建时间：{build_date}</p>
    </div>
    """
    (dist_web / "about.html").write_text(
        _render_shell(
            page_title="版权与说明",
            topbar_crumb="版权与使用说明",
            sidebar_html=_render_sidebar_toc(chapters, rendered_by_id, "__about__"),
            main_html=about_main,
            show_bilingual_btn=False,
            include_katex=False,
        ),
        encoding="utf-8",
    )

    return {
        "pages": len(rendered_modules) + 3,
        "media_en": len(copied_en),
        "media_zh_svg": len(copied_zh_svg),
        "glossary_terms": len(glossary_entries),
    }
