#!/usr/bin/env python3
"""Full-Suite Publishing & Build Pipeline for OpenStax Principles of Economics 3e (Simplified Chinese).

Builds up to 4 publication deliverables from source_en/, translated_zh/, media/, media_zh/,
glossary/, and progress/manifest.json:
  1. Interactive Offline Web Ebook  -> dist/web/
  2. Standards-Compliant EPUB 3     -> dist/epub/principles-of-economics-3e-zh.epub
  3. Print-Grade Paginated PDF      -> dist/pdf/principles-of-economics-3e-zh.pdf
  4. Master Bilingual Glossary      -> dist/glossary_zh_en.md

Usage:
  python scripts/build_book.py --scope pilot
  python scripts/build_book.py --scope available
  python scripts/build_book.py --scope full
  python scripts/build_book.py --scope pilot --formats web,epub,pdf,glossary
  python scripts/build_book.py --chapter 00_preface,ch01,ch05
  python scripts/build_book.py --chapter ch02
  python scripts/build_book.py --chapter available
"""
from __future__ import annotations

import argparse
import re
import sys
import time
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

# Ensure project root is importable for `publish.*`
SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_ROOT = SCRIPT_DIR.parent
if str(DEFAULT_ROOT) not in sys.path:
    sys.path.insert(0, str(DEFAULT_ROOT))

from publish.epub_builder import build_epub
from publish.glossary_builder import build_master_glossary
from publish.markdown_engine import (
    MathBatchRenderer,
    extract_headings_and_plaintext,
    html_to_xhtml_fragment,
    pair_bilingual_html,
    parse_frontmatter,
    render_markdown_skeleton,
    rewrite_links_and_media,
    substitute_math,
)
from publish.models import (
    ChapterGroup,
    ModuleMeta,
    RenderedModule,
    filter_modules_by_scope,
    group_chapters,
    load_canonical_glossary,
    load_chapter_titles,
    load_manifest,
)
from publish.pdf_builder import build_chapter_pdf, build_pdf
from publish.web_builder import build_web_ebook


def _parse_chapters_arg(val: Optional[str]) -> Optional[List[int]]:
    if not val:
        return None
    out: List[int] = []
    for part in val.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-", 1)
            out.extend(range(int(lo), int(hi) + 1))
        else:
            out.append(int(part))
    return out


def _resolve_chapter_slugs(
    chapter_arg: str,
    all_modules: List[ModuleMeta],
    *,
    reviewed_only: bool = False,
) -> List[ChapterGroup]:
    """Resolve --chapter <slug[,slug,...]> (or available|pilot|all) into ordered ChapterGroups."""
    all_groups = group_chapters(all_modules)
    by_slug_lower: Dict[str, ChapterGroup] = {g.chapter_slug.lower(): g for g in all_groups}
    by_num: Dict[int, ChapterGroup] = {g.chapter_num: g for g in all_groups}

    tokens = [tok.strip() for tok in chapter_arg.split(",") if tok.strip()]
    selected_slugs: List[str] = []
    seen: Set[str] = set()

    def _add(grp: ChapterGroup) -> None:
        if grp.chapter_slug not in seen:
            seen.add(grp.chapter_slug)
            selected_slugs.append(grp.chapter_slug)

    for tok in tokens:
        low = tok.lower()
        if low == "available":
            for grp in all_groups:
                if reviewed_only:
                    ok = all(m.status == "reviewed" and m.is_translated for m in grp.modules)
                else:
                    ok = any(m.is_translated for m in grp.modules)
                if ok:
                    _add(grp)
            continue
        if low == "pilot":
            for num in (0, 1, 5):
                if num in by_num:
                    _add(by_num[num])
            continue
        if low == "all":
            for grp in all_groups:
                _add(grp)
            continue
        if low in by_slug_lower:
            _add(by_slug_lower[low])
            continue
        # Friendly aliases: preface -> 00_preface, ch1 -> ch01, 5 -> ch05, appendix_a -> appA
        if low in ("0", "00", "preface", "front"):
            if 0 in by_num:
                _add(by_num[0])
                continue
        m_ch = re.match(r"^(?:ch|chapter)?[-_]?0*(\d+)$", low)
        if m_ch:
            num = int(m_ch.group(1))
            if num in by_num:
                _add(by_num[num])
                continue
        m_app = re.match(r"^(?:app|appendix)[-_]?([a-e])$", low)
        if m_app:
            num = 101 + (ord(m_app.group(1)) - ord("a"))
            if num in by_num:
                _add(by_num[num])
                continue
        valid_sample = ", ".join(g.chapter_slug for g in all_groups[:6]) + ", ..., appA..appE"
        raise ValueError(f"Unknown chapter slug {tok!r}. Valid slugs include: {valid_sample}")

    return [by_slug_lower[s.lower()] for s in selected_slugs]


def _zip_web_ebook(dist_web: Path, output_zip: Path) -> Dict[str, object]:
    """Package dist/web/ cleanly into dist/web_ebook.zip with POSIX relative paths."""
    output_zip.parent.mkdir(parents=True, exist_ok=True)
    if output_zip.exists():
        output_zip.unlink()
    file_count = 0
    with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for p in sorted(dist_web.rglob("*")):
            if p.is_file():
                arcname = p.relative_to(dist_web).as_posix()
                zf.write(p, arcname=arcname)
                file_count += 1
    return {
        "path": str(output_zip),
        "files": file_count,
        "bytes": output_zip.stat().st_size,
    }


def _merge_markdown_volume(
    *,
    root: Path,
    selected: List[ModuleMeta],
    output_md: Path,
    chapter_titles: Dict[int, Dict[str, str]],
    scope: str = "micro",
) -> Dict[str, object]:
    """Concatenate translated Markdown modules (reading order) into one clean volume file."""
    output_md.parent.mkdir(parents=True, exist_ok=True)
    groups = group_chapters(selected)
    if scope == "full":
        parts: List[str] = [
            "# \u7ecf\u6d4e\u5b66\u539f\u7406\uff08\u7b2c\u4e09\u7248\uff09\u00b7 \u5b8c\u6574\u7248\n",
            "> \u539f\u8457\uff1a*Principles of Economics 3e*\uff08OpenStax / Rice University\uff0cCC BY 4.0\uff09\u3002"
            "\u672c\u7b80\u4f53\u4e2d\u6587\u8bd1\u672c\u4f9d\u636e CC BY-NC-SA 4.0 \u53d1\u5e03\u3002"
            f"\u6536\u5f55\uff1a\u524d\u8a00 + \u7b2c 1\u201334 \u7ae0 + \u9644\u5f55 A\u2013E\uff08\u5168\u4e66 {len(selected)} \u6a21\u5757\uff09\u3002\n",
        ]
    elif scope == "micro":
        parts = [
            "# \u7ecf\u6d4e\u5b66\u539f\u7406\uff08\u7b2c\u4e09\u7248\uff09\u00b7 \u5fae\u89c2\u7ecf\u6d4e\u5b66\u5206\u518c\n",
            "> \u539f\u8457\uff1a*Principles of Economics 3e*\uff08OpenStax / Rice University\uff0cCC BY 4.0\uff09\u3002"
            "\u672c\u7b80\u4f53\u4e2d\u6587\u8bd1\u672c\u4f9d\u636e CC BY-NC-SA 4.0 \u53d1\u5e03\u3002\u6536\u5f55\uff1a\u524d\u8a00 + \u7b2c 1\u201318 \u7ae0\u3002\n",
        ]
    else:
        parts = [
            f"# \u7ecf\u6d4e\u5b66\u539f\u7406\uff08\u7b2c\u4e09\u7248\uff09\u00b7 {scope}\n",
            "> \u539f\u8457\uff1a*Principles of Economics 3e*\uff08OpenStax / Rice University\uff0cCC BY 4.0\uff09\u3002"
            f"\u672c\u7b80\u4f53\u4e2d\u6587\u8bd1\u672c\u4f9d\u636e CC BY-NC-SA 4.0 \u53d1\u5e03\u3002\u6536\u5f55\uff1a{len(selected)} \u6a21\u5757\u3002\n",
        ]
    n_mod = 0
    for grp in groups:
        parts.append(f"\n---\n\n# {grp.label_zh}\n\n*{grp.title_en}*\n")
        for m in grp.modules:
            zh_file = root / m.zh_path if m.zh_path else None
            if zh_file and zh_file.is_file() and zh_file.stat().st_size > 20:
                fm, body = parse_frontmatter(zh_file.read_text(encoding="utf-8"))
                title = str(fm.get("title_zh") or m.title_zh or m.title_en)
            else:
                fm, body = parse_frontmatter((root / m.source_path).read_text(encoding="utf-8"))
                title = str(fm.get("title_en") or m.title_en)
            body = re.sub(r"^\s*#\s+[^\r\n]+(?:\r?\n)+", "", body, count=1).strip()
            sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            parts.append(f"\n## {sec}{title}\n\n<!-- module: {m.module_id} -->\n\n{body}\n")
            n_mod += 1
    output_md.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")
    return {"path": str(output_md), "modules": n_mod, "chapters": len(groups), "bytes": output_md.stat().st_size}


def _render_modules(
    root: Path,
    publish_dir: Path,
    selected: List[ModuleMeta],
    all_modules: List[ModuleMeta],
    node_exe: Optional[str] = None,
    *,
    per_chapter_pdf_scope: bool = False,
) -> Tuple[List[RenderedModule], int]:
    """Two-pass batch render: collect all math -> single Node KaTeX batch -> build Web/EPUB/PDF HTML."""
    batch = MathBatchRenderer(publish_dir=publish_dir, node_exe=node_exe)
    in_scope_ids: Set[str] = {m.module_id for m in selected}
    chapter_scope_map: Dict[int, Set[str]] = {}
    for m in selected:
        chapter_scope_map.setdefault(m.chapter_num, set()).add(m.module_id)
    module_title_map: Dict[str, str] = {
        m.module_id: f"Ch {m.chapter_num:02d} §{m.section_num} {m.title_zh or m.title_en}"
        for m in all_modules
    }

    # Pass 1: Read Markdown files, extract YAML frontmatter, render skeletons with math tokens
    staged = []
    for m in selected:
        en_file = root / m.source_path
        zh_file = root / m.zh_path if m.zh_path else None

        en_raw = en_file.read_text(encoding="utf-8") if en_file.is_file() else ""
        en_fm, en_body = parse_frontmatter(en_raw)

        has_zh = bool(zh_file and zh_file.is_file() and zh_file.stat().st_size > 20)
        zh_fm: Dict[str, object] = {}
        zh_body = ""
        if has_zh and zh_file:
            zh_raw = zh_file.read_text(encoding="utf-8")
            zh_fm, zh_body = parse_frontmatter(zh_raw)

        title_en = str(en_fm.get("title_en") or m.title_en or m.module_id).strip()
        title_zh = str(zh_fm.get("title_zh") or en_fm.get("title_zh") or m.title_zh or "").strip()
        title_display = title_zh if (has_zh and title_zh) else title_en

        # Primary body is ZH if translated, else graceful EN fallback
        primary_lang = "zh" if has_zh else "en"
        primary_body = zh_body if has_zh else en_body
        primary_skel = render_markdown_skeleton(primary_body, batch, lang=primary_lang)
        en_skel = render_markdown_skeleton(en_body, batch, lang="en") if has_zh and en_body.strip() else ""

        staged.append(
            {
                "meta": m,
                "has_zh": has_zh,
                "primary_lang": primary_lang,
                "title_en": title_en,
                "title_zh": title_zh,
                "title_display": title_display,
                "primary_skel": primary_skel,
                "en_skel": en_skel,
            }
        )

    # Batch KaTeX render (one fast Node invocation for ALL equations)
    batch.render_all()

    # Pass 2: Substitute KaTeX/MathML, rewrite links/media with L2 SVG override, pair bilingual HTML
    rendered_modules: List[RenderedModule] = []
    for item in staged:
        m: ModuleMeta = item["meta"]
        has_zh: bool = item["has_zh"]
        lang: str = item["primary_lang"]

        # Web HTML
        primary_web_math, has_math = substitute_math(item["primary_skel"], batch, mode="web")
        web_html, used_en, used_zh_svg, has_svg = rewrite_links_and_media(
            primary_web_math,
            target="web",
            module_id=m.module_id,
            root=root,
            in_scope_ids=in_scope_ids,
            module_title_map=module_title_map,
            lang=lang,
        )

        # Bilingual Web HTML (when translated)
        web_bilingual_html = ""
        plain_en = ""
        headings, plain_primary = extract_headings_and_plaintext(web_html)
        if has_zh and item["en_skel"]:
            en_web_math, _ = substitute_math(item["en_skel"], batch, mode="web")
            en_web_html, en_media, _, _ = rewrite_links_and_media(
                en_web_math,
                target="web",
                module_id=m.module_id,
                root=root,
                in_scope_ids=in_scope_ids,
                module_title_map=module_title_map,
                lang="en",
            )
            for fn in en_media:
                if fn not in used_en:
                    used_en.append(fn)
            _, plain_en = extract_headings_and_plaintext(en_web_html)
            web_bilingual_html = pair_bilingual_html(web_html, en_web_html)
            plain_zh = plain_primary
        else:
            plain_zh = ""
            plain_en = plain_primary

        # EPUB 3 XHTML (with MathML 3.0!)
        primary_epub_math, has_mathml = substitute_math(item["primary_skel"], batch, mode="epub")
        epub_html_raw, _, _, _ = rewrite_links_and_media(
            primary_epub_math,
            target="epub",
            module_id=m.module_id,
            root=root,
            in_scope_ids=in_scope_ids,
            module_title_map=module_title_map,
            lang=lang,
        )
        epub_xhtml = html_to_xhtml_fragment(epub_html_raw)

        # Print PDF HTML (with KaTeX HTML + namespaced IDs + expanded solutions)
        pdf_scope_ids = chapter_scope_map.get(m.chapter_num, in_scope_ids) if per_chapter_pdf_scope else in_scope_ids
        pdf_html, _, _, _ = rewrite_links_and_media(
            primary_web_math,
            target="pdf",
            module_id=m.module_id,
            root=root,
            in_scope_ids=pdf_scope_ids,
            module_title_map=module_title_map,
            lang=lang,
        )

        rendered_modules.append(
            RenderedModule(
                meta=m,
                title_display=item["title_display"],
                title_en=item["title_en"],
                title_zh=item["title_zh"],
                is_translated=has_zh,
                lang=lang,
                web_html=web_html,
                web_bilingual_html=web_bilingual_html,
                epub_xhtml=epub_xhtml,
                pdf_html=pdf_html,
                plain_text_zh=plain_zh,
                plain_text_en=plain_en,
                headings=headings,
                used_media_en=used_en,
                used_media_zh_svg=used_zh_svg,
                has_mathml=has_mathml,
                has_svg=has_svg,
            )
        )

    return rendered_modules, batch.count


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build Web Ebook, EPUB 3, Print PDF, and Master Glossary for OpenStax Principles of Economics 3e (ZH)."
    )
    parser.add_argument(
        "--scope",
        choices=["pilot", "micro", "available", "full"],
        default="pilot",
        help="Build scope: pilot (Preface + Ch01 + Ch05), micro (Preface + Ch01-18 -> dist/micro/), available (translated modules), or full (all 182 modules).",
    )
    parser.add_argument(
        "--formats",
        default="all",
        help="Comma-separated formats to build: all (web,epub,pdf,glossary), or subset of web,epub,pdf,glossary,chapters.",
    )
    parser.add_argument(
        "--chapter",
        default=None,
        help="Build standalone print-grade chapter PDF(s) at dist/chapters/<slug>.pdf (e.g. '00_preface', 'ch01,ch05', 'available', 'pilot', 'all').",
    )
    parser.add_argument(
        "--chapters",
        default=None,
        help="Optional explicit chapter number list overriding --scope (e.g. '0,1,5' or '1-3').",
    )
    parser.add_argument(
        "--reviewed-only",
        action="store_true",
        help="When using --scope available or --chapter available, include only manifest modules with status='reviewed'.",
    )
    parser.add_argument(
        "--no-web-zip",
        action="store_true",
        help="Skip creating dist/web_ebook.zip when building the web format.",
    )
    parser.add_argument(
        "--pdf-timeout",
        type=int,
        default=90,
        help="Headless browser PDF generation timeout in seconds (default: 90).",
    )
    parser.add_argument(
        "--root",
        default=str(DEFAULT_ROOT),
        help="Project root directory (default: repo root).",
    )
    parser.add_argument(
        "--publish-dir",
        default=None,
        help="Optional publish assets/node_modules directory (default: <script_root>/publish).",
    )
    parser.add_argument(
        "--browser",
        default=None,
        help="Optional explicit path to msedge.exe or chrome.exe for PDF generation.",
    )
    parser.add_argument(
        "--node",
        default=None,
        help="Optional explicit path to node.exe for KaTeX batch math rendering.",
    )
    args = parser.parse_args(argv)

    t0 = time.perf_counter()
    root = Path(args.root).resolve()
    publish_dir = Path(args.publish_dir).resolve() if args.publish_dir else (DEFAULT_ROOT / "publish")
    dist_dir = root / "dist"
    out_dir = dist_dir / "micro" if args.scope == "micro" else dist_dir
    is_micro = args.scope == "micro"

    chapter_titles = load_chapter_titles(root)
    all_modules = load_manifest(root, chapter_titles)
    glossary_entries = load_canonical_glossary(root)

    # Fast standalone chapter-PDF mode: --chapter <slug[,slug,...]>
    if args.chapter:
        try:
            if args.chapter.strip().lower() == "appendices":
                # Combined appendices volume (Appendix A-E) -> dist/chapters/appendices.pdf
                app_mods = [m for m in all_modules if m.part == "appendix"]
                if not app_mods:
                    parser.error("No appendix modules found in manifest.")
                target_groups = [
                    ChapterGroup(
                        chapter_num=101,
                        part="appendix",
                        chapter_slug="appendices",
                        title_zh="附录 A–E：数学工具与补充模型",
                        title_en="Appendices A–E",
                        modules=app_mods,
                    )
                ]
            else:
                target_groups = _resolve_chapter_slugs(args.chapter, all_modules, reviewed_only=args.reviewed_only)
        except ValueError as exc:
            parser.error(str(exc))

        print(f"[build] Project root : {root}")
        print(f"[build] Publish dir  : {publish_dir}")
        print(f"[build] Mode         : standalone chapter PDF(s) ({len(target_groups)} chapter(s))")
        if not target_groups:
            print("[warn] No chapters matched --chapter selector.")
            return 0

        ch_modules = [m for grp in target_groups for m in grp.modules]
        t_ren = time.perf_counter()
        rendered_ch_mods, math_count = _render_modules(
            root,
            publish_dir,
            ch_modules,
            all_modules,
            node_exe=args.node,
            per_chapter_pdf_scope=(len(target_groups) > 1),
        )
        print(
            f"[render] Rendered {len(rendered_ch_mods)} modules + {math_count} unique LaTeX expressions "
            f"in {time.perf_counter() - t_ren:.2f}s"
        )
        rm_by_id = {rm.meta.module_id: rm for rm in rendered_ch_mods}

        for grp in target_groups:
            t1 = time.perf_counter()
            grp_rms = [rm_by_id[m.module_id] for m in grp.modules]
            out_pdf = dist_dir / "chapters" / f"{grp.chapter_slug}.pdf"
            p_res = build_chapter_pdf(
                root=root,
                publish_dir=publish_dir,
                output_pdf=out_pdf,
                chapter=grp,
                rendered_modules=grp_rms,
                browser_override=args.browser,
                timeout=max(args.pdf_timeout, 180) if grp.chapter_slug == "appendices" else args.pdf_timeout,
            )
            print(
                f"[chapter-pdf] OK -> {p_res['path']} | {p_res['pages']} pages, {p_res['bytes']:,} bytes, "
                f"{p_res['modules']} modules, {p_res['svg_count']} L2 SVGs via {Path(p_res['browser']).name} "
                f"({time.perf_counter() - t1:.2f}s)"
            )

        print(f"[build] Finished {len(target_groups)} chapter PDF(s) in {time.perf_counter() - t0:.2f}s (exit=0)")
        return 0

    if args.formats.strip().lower() == "all":
        formats = {"web", "epub", "pdf"} if args.scope == "micro" else {"web", "epub", "pdf", "glossary"}
        if args.scope in ("micro", "full"):
            formats.add("md")
    else:
        formats = {f.strip().lower() for f in args.formats.split(",") if f.strip()}
        unknown = formats - {"web", "epub", "pdf", "glossary", "chapters", "md"}
        if unknown:
            parser.error(f"Unknown format(s): {', '.join(sorted(unknown))}")

    print(f"[build] Project root : {root}")
    print(f"[build] Publish dir  : {publish_dir}")
    print(f"[build] Scope        : {args.scope}" + (f" (chapters={args.chapters})" if args.chapters else ""))
    print(f"[build] Formats      : {', '.join(sorted(formats))}")

    chapters_override = _parse_chapters_arg(args.chapters)
    selected = filter_modules_by_scope(all_modules, args.scope, chapters_override=chapters_override)
    if args.scope == "available" and args.reviewed_only and chapters_override is None:
        selected = [m for m in selected if m.status == "reviewed"]
    translated_in_scope = sum(1 for m in selected if m.is_translated)

    print(
        f"[build] Loaded manifest: {len(all_modules)} total modules | "
        f"selected: {len(selected)} (translated: {translated_in_scope}, EN fallback: {len(selected) - translated_in_scope}) | "
        f"glossary terms: {len(glossary_entries)}"
    )

    if not selected and formats - {"glossary", "md"}:
        print(
            "[warn] No modules matched this scope (e.g., --scope available with 0 translated modules yet). "
            "Skipping web/epub/pdf/chapters builds; use --scope pilot or --scope full to build with EN fallback."
        )
        formats = formats & {"glossary", "md"}

    rendered_modules: List[RenderedModule] = []
    math_count = 0
    if formats - {"glossary", "md"}:
        t_ren = time.perf_counter()
        rendered_modules, math_count = _render_modules(root, publish_dir, selected, all_modules, node_exe=args.node)
        print(
            f"[render] Rendered {len(rendered_modules)} modules + {math_count} unique LaTeX expressions "
            f"in {time.perf_counter() - t_ren:.2f}s"
        )

    exit_code = 0

    # 1. Web Ebook (+ rolling dist/web_ebook.zip)
    if "web" in formats:
        t1 = time.perf_counter()
        w_res = build_web_ebook(
            root=root,
            publish_dir=publish_dir,
            dist_web=(out_dir / "web") if is_micro else (dist_dir / "web"),
            rendered_modules=rendered_modules,
            glossary_entries=glossary_entries,
            scope=args.scope,
        )
        print(
            f"[web]  OK -> {(out_dir / 'web') if is_micro else (dist_dir / 'web')} | {w_res['pages']} HTML pages, "
            f"{w_res['media_en']} media, {w_res['media_zh_svg']} L2 SVGs ({time.perf_counter() - t1:.2f}s)"
        )
        if not args.no_web_zip:
            tz = time.perf_counter()
            z_res = _zip_web_ebook(
                (out_dir / "web") if is_micro else (dist_dir / "web"),
                (out_dir / "web_ebook_micro.zip") if is_micro else (dist_dir / "web_ebook.zip"),
            )
            print(
                f"[zip]  OK -> {z_res['path']} | {z_res['files']} files, {z_res['bytes']:,} bytes "
                f"({time.perf_counter() - tz:.2f}s)"
            )

    # 2. EPUB 3
    if "epub" in formats:
        t1 = time.perf_counter()
        e_res = build_epub(
            root=root,
            publish_dir=publish_dir,
            output_epub=(out_dir / "principles-of-microeconomics-3e-zh.epub") if is_micro else (dist_dir / "epub" / "principles-of-economics-3e-zh.epub"),
            rendered_modules=rendered_modules,
            glossary_entries=glossary_entries,
            scope=args.scope,
        )
        val = e_res["validation"]
        status_str = "VALID" if val["valid"] else f"FAILED ({len(val['errors'])} errors)"
        print(
            f"[epub] {status_str} -> {e_res['path']} | {e_res['bytes']:,} bytes, "
            f"{e_res['xhtml_files']} XHTML, {e_res['images']} images ({e_res['svg_overrides']} L2 SVGs), "
            f"validated {val['checked_xml']} XML & {val['checked_images']} img refs ({time.perf_counter() - t1:.2f}s)"
        )
        if not val["valid"]:
            for err in val["errors"][:15]:
                print(f"       [epub-error] {err}")
            exit_code = 1

    # 3. Print-Grade Full/Scope PDF
    if "pdf" in formats:
        t1 = time.perf_counter()
        pdf_timeout = (
            max(args.pdf_timeout, 600)
            if args.scope == "full"
            else (max(args.pdf_timeout, 180) if is_micro else args.pdf_timeout)
        )
        p_res = build_pdf(
            root=root,
            publish_dir=publish_dir,
            output_pdf=(out_dir / "principles-of-microeconomics-3e-zh.pdf") if is_micro else (dist_dir / "pdf" / "principles-of-economics-3e-zh.pdf"),
            rendered_modules=rendered_modules,
            scope=args.scope,
            browser_override=args.browser,
            timeout=pdf_timeout,
        )
        print(
            f"[pdf]  OK -> {p_res['path']} | {p_res['pages']} pages, {p_res['bytes']:,} bytes "
            f"via {Path(p_res['browser']).name} ({time.perf_counter() - t1:.2f}s)"
        )

    # 3b. Optional Per-Chapter Standalone PDFs (--formats chapters)
    if "chapters" in formats:
        ch_groups = group_chapters(selected)
        ch_rendered, _ = _render_modules(
            root,
            publish_dir,
            selected,
            all_modules,
            node_exe=args.node,
            per_chapter_pdf_scope=True,
        )
        ch_rm_by_id = {rm.meta.module_id: rm for rm in ch_rendered}
        for grp in ch_groups:
            t1 = time.perf_counter()
            grp_rms = [ch_rm_by_id[m.module_id] for m in grp.modules]
            out_pdf = dist_dir / "chapters" / f"{grp.chapter_slug}.pdf"
            cp_res = build_chapter_pdf(
                root=root,
                publish_dir=publish_dir,
                output_pdf=out_pdf,
                chapter=grp,
                rendered_modules=grp_rms,
                browser_override=args.browser,
                timeout=args.pdf_timeout,
            )
            print(
                f"[chapter-pdf] OK -> {cp_res['path']} | {cp_res['pages']} pages, {cp_res['bytes']:,} bytes, "
                f"{cp_res['modules']} modules, {cp_res['svg_count']} L2 SVGs ({time.perf_counter() - t1:.2f}s)"
            )

    # 3c. Merged single-file Markdown volume (micro or full scope)
    if "md" in formats and args.scope in ("micro", "full"):
        t1 = time.perf_counter()
        md_out = (
            out_dir / "principles-of-microeconomics-3e-zh.md"
            if is_micro
            else (dist_dir / "principles-of-economics-3e-zh.md")
        )
        md_res = _merge_markdown_volume(
            root=root,
            selected=selected,
            output_md=md_out,
            chapter_titles=chapter_titles,
            scope=args.scope,
        )
        print(
            f"[md]   OK -> {md_res['path']} | {md_res['modules']} modules, {md_res['chapters']} chapters, "
            f"{md_res['bytes']:,} bytes ({time.perf_counter() - t1:.2f}s)"
        )

    # 4. Master Bilingual Glossary
    if "glossary" in formats:
        t1 = time.perf_counter()
        g_res = build_master_glossary(
            output_md=dist_dir / "glossary_zh_en.md",
            glossary_entries=glossary_entries,
            all_modules=all_modules,
            chapter_titles=chapter_titles,
        )
        print(
            f"[glossary] OK -> {dist_dir / 'glossary_zh_en.md'} | {g_res['terms']} terms, "
            f"{g_res['domains']} domains, {g_res['bytes']:,} bytes ({time.perf_counter() - t1:.2f}s)"
        )

    print(f"[build] Finished in {time.perf_counter() - t0:.2f}s (exit={exit_code})")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
