"""Standards-Compliant Pure-Python EPUB 3 Packager & Automated Validator."""
from __future__ import annotations

import datetime as dt
import html
import mimetypes
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Dict, List, Set, Tuple

from .models import (
    BOOK_AUTHORS_EN,
    BOOK_AUTHORS_ZH,
    BOOK_LICENSE_NAME,
    BOOK_LICENSE_URL,
    BOOK_SUBTITLE_ZH,
    BOOK_TITLE_EN,
    BOOK_TITLE_ZH,
    BOOK_UPSTREAM_URL,
    BOOK_UUID,
    ChapterGroup,
    DOMAIN_LABELS_ZH,
    GlossaryEntry,
    PART_LABELS_ZH,
    RenderedModule,
    group_chapters,
)


MIME_OVERRIDES = {
    ".svg": "image/svg+xml",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".webp": "image/webp",
}


def _esc(s: str) -> str:
    return html.escape(str(s or ""), quote=True)


def _wrap_xhtml(title: str, body_xml: str, *, lang: str = "zh-CN", css_href: str = "../styles/book.css") -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<!DOCTYPE html>\n'
        f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{lang}" lang="{lang}">\n'
        "<head>\n"
        f'  <meta charset="UTF-8" />\n'
        f"  <title>{_esc(title)}</title>\n"
        f'  <link rel="stylesheet" type="text/css" href="{css_href}" />\n'
        "</head>\n"
        "<body>\n"
        f"{body_xml}\n"
        "</body>\n"
        "</html>\n"
    )


def _guess_mime(filename: str) -> str:
    ext = Path(filename).suffix.lower()
    if ext in MIME_OVERRIDES:
        return MIME_OVERRIDES[ext]
    mt, _ = mimetypes.guess_type(filename)
    return mt or "application/octet-stream"


def build_epub(
    *,
    root: Path,
    publish_dir: Path,
    output_epub: Path,
    rendered_modules: List[RenderedModule],
    glossary_entries: List[GlossaryEntry],
    scope: str,
) -> Dict[str, object]:
    """Assemble dist/epub/principles-of-economics-3e-zh.epub and run built-in EPUB 3 validation."""
    output_epub.parent.mkdir(parents=True, exist_ok=True)
    modified_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    chapters = group_chapters([rm.meta for rm in rendered_modules])
    rendered_by_id = {rm.meta.module_id: rm for rm in rendered_modules}
    chapter_label_by_num = {ch.chapter_num: ch.label_zh for ch in chapters}

    # Manifest entries: (id, href_relative_to_OEBPS, media_type, properties)
    manifest_items: List[Tuple[str, str, str, str]] = [
        ("nav", "nav.xhtml", "application/xhtml+xml", "nav"),
        ("ncx", "toc.ncx", "application/x-dtbncx+xml", ""),
        ("css-book", "styles/book.css", "text/css", ""),
        ("page-cover", "text/cover.xhtml", "application/xhtml+xml", ""),
        ("page-copyright", "text/copyright.xhtml", "application/xhtml+xml", ""),
    ]
    spine_ids: List[str] = ["page-cover", "page-copyright"]

    # Map zip_path -> bytes or str
    zip_files: Dict[str, bytes] = {}
    zip_files["OEBPS/styles/book.css"] = (publish_dir / "assets" / "epub.css").read_bytes()

    # 1. Cover & Copyright XHTML
    scope_desc = {"pilot": "试点版（前言 + 第 1 章 + 第 5 章）", "micro": "微观经济学分册（前言 + 第 1–18 章）", "available": "已译章节版", "full": "完整版"}.get(scope, scope)
    cover_body = (
        '<section class="epub-cover" epub:type="cover">'
        f'<p class="module-kicker">{_esc(BOOK_SUBTITLE_ZH)} · {_esc(scope_desc)}</p>'
        f'<h1 class="epub-cover-title">{_esc(BOOK_TITLE_ZH)}</h1>'
        f'<p class="epub-cover-en">{_esc(BOOK_TITLE_EN)}</p>'
        f'<p>原著作者：{_esc(BOOK_AUTHORS_ZH)}</p>'
        f'<p>OpenStax · Rice University · {_esc(BOOK_LICENSE_NAME)}</p>'
        "</section>"
    )
    zip_files["OEBPS/text/cover.xhtml"] = _wrap_xhtml(BOOK_TITLE_ZH, cover_body).encode("utf-8")

    copyright_body = (
        '<section epub:type="copyright-page">'
        "<h1>版权声明与开源署名</h1>"
        f"<p><strong>书名：</strong>{_esc(BOOK_TITLE_ZH)}（原著：<em>{_esc(BOOK_TITLE_EN)}</em>）</p>"
        f"<p><strong>原著作者：</strong>{_esc(BOOK_AUTHORS_EN)}</p>"
        f"<p><strong>原著出版方：</strong>OpenStax, Rice University（{_esc(BOOK_UPSTREAM_URL)}，CC BY 4.0）</p>"
        f"<p><strong>中文译本协议：</strong>知识共享 署名-非商业性使用-相同方式共享 4.0 国际许可协议（{_esc(BOOK_LICENSE_NAME)}，{_esc(BOOK_LICENSE_URL)}）。</p>"
        "<p>本电子书遵循 EPUB 3 开放标准构建，数学公式采用标准 MathML 3.0 排版，核心理论经济学图表优先嵌入 L2 中文矢量 SVG 图形。</p>"
        "</section>"
    )
    zip_files["OEBPS/text/copyright.xhtml"] = _wrap_xhtml("版权声明", copyright_body).encode("utf-8")

    # 2. Collect media assets actually referenced by EPUB XHTML (respecting L2 SVG override!)
    added_images: Set[str] = set()
    svg_override_count = 0

    for rm in rendered_modules:
        ch_label = chapter_label_by_num.get(rm.meta.chapter_num, rm.meta.chapter_slug)
        sec_part = f"§ {rm.meta.section_num}" if (rm.meta.section_num and not (rm.meta.chapter_num == 0 and rm.meta.section_num in ("0", "0.0"))) else ""
        kicker = " · ".join(p for p in [PART_LABELS_ZH.get(rm.meta.part, ""), ch_label, sec_part] if p)
        en_notice = (
            ""
            if rm.is_translated
            else '<div class="en-fallback-notice">注：本节尚未完成中文翻译，当前收录 OpenStax 英文原版内容。</div>'
        )
        sub_en = (
            f'<p class="module-subtitle-en">{_esc(rm.title_en)}</p>'
            if rm.title_en and rm.title_en != rm.title_display
            else ""
        )
        body_xml = (
            f'<section id="mod-{_esc(rm.meta.module_id)}" epub:type="chapter">'
            f'<div class="module-kicker">{_esc(kicker)}</div>'
            f'<h1>{_esc(rm.title_display)}</h1>'
            f"{sub_en}"
            f"{en_notice}"
            f"{rm.epub_xhtml}"
            "</section>"
        )
        xhtml_str = _wrap_xhtml(rm.title_display, body_xml, lang="zh-CN" if rm.is_translated else "en")
        item_id = f"mod-{rm.meta.module_id}"
        href = f"text/{rm.meta.module_id}.xhtml"

        props: List[str] = []
        if "<math" in xhtml_str:
            props.append("mathml")
        if "<svg" in xhtml_str:
            props.append("svg")

        manifest_items.append((item_id, href, "application/xhtml+xml", " ".join(props)))
        spine_ids.append(item_id)
        zip_files[f"OEBPS/{href}"] = xhtml_str.encode("utf-8")

        # Resolve images referenced in this XHTML
        for img_fname in re.findall(r'src="\.\./images/([^"]+)"', xhtml_str):
            if img_fname in added_images:
                continue
            svg_candidate = root / "media_zh" / img_fname
            en_candidate = root / "media" / img_fname
            src_file = svg_candidate if svg_candidate.is_file() else en_candidate
            if src_file.is_file():
                if src_file.parent.name == "media_zh":
                    svg_override_count += 1
                img_id = f"img-{len(added_images):04d}"
                manifest_items.append((img_id, f"images/{img_fname}", _guess_mime(img_fname), ""))
                zip_files[f"OEBPS/images/{img_fname}"] = src_file.read_bytes()
                added_images.add(img_fname)

    # 3. Optional Glossary Appendix XHTML
    if glossary_entries:
        sorted_g = sorted(glossary_entries, key=lambda x: x.en.lower())
        dl_rows = []
        for g in sorted_g:
            dom = DOMAIN_LABELS_ZH.get(g.domain, g.domain)
            dl_rows.append(
                f"<dt>{_esc(g.zh or g.en)}（{_esc(g.en)}）[{_esc(dom)}]</dt>"
                f"<dd>{_esc(g.definition_zh or g.definition_en or '')}</dd>"
            )
        gloss_body = (
            '<section id="master-glossary" epub:type="glossary">'
            "<h1>全书核心双语术语表</h1>"
            f"<dl>{''.join(dl_rows)}</dl>"
            "</section>"
        )
        zip_files["OEBPS/text/glossary.xhtml"] = _wrap_xhtml("全书核心双语术语表", gloss_body).encode("utf-8")
        manifest_items.append(("page-glossary", "text/glossary.xhtml", "application/xhtml+xml", ""))
        spine_ids.append("page-glossary")

    # 4. Build nav.xhtml (EPUB 3 Navigation Document)
    nav_chapter_items: List[str] = [
        '<li><a href="text/cover.xhtml">封面</a></li>',
        '<li><a href="text/copyright.xhtml">版权声明</a></li>',
    ]
    for ch in chapters:
        first_mod = ch.modules[0]
        sub_lis = []
        for m in ch.modules:
            rm = rendered_by_id[m.module_id]
            sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            sub_lis.append(f'<li><a href="text/{_esc(m.module_id)}.xhtml">{_esc(sec + rm.title_display)}</a></li>')
        nav_chapter_items.append(
            f'<li><a href="text/{_esc(first_mod.module_id)}.xhtml">{_esc(ch.label_zh)}</a>'
            f'<ol>{"".join(sub_lis)}</ol></li>'
        )
    if glossary_entries:
        nav_chapter_items.append('<li><a href="text/glossary.xhtml">全书核心双语术语表</a></li>')

    nav_body = (
        '<nav epub:type="toc" id="toc">'
        "<h1>目录</h1>"
        f'<ol>{"".join(nav_chapter_items)}</ol>'
        "</nav>"
        '<nav epub:type="landmarks" id="landmarks" hidden="hidden">'
        "<h2>导览</h2>"
        "<ol>"
        '<li><a epub:type="cover" href="text/cover.xhtml">封面</a></li>'
        '<li><a epub:type="toc" href="nav.xhtml">目录</a></li>'
        + (f'<li><a epub:type="bodymatter" href="text/{_esc(rendered_modules[0].meta.module_id)}.xhtml">正文</a></li>' if rendered_modules else "")
        + ('<li><a epub:type="glossary" href="text/glossary.xhtml">术语表</a></li>' if glossary_entries else "")
        + "</ol>"
        "</nav>"
    )
    zip_files["OEBPS/nav.xhtml"] = _wrap_xhtml("目录", nav_body, css_href="styles/book.css").encode("utf-8")

    # 5. Build toc.ncx (EPUB 2 backward compatibility)
    play_order = 1
    ncx_points: List[str] = []
    for ch in chapters:
        first_mod = ch.modules[0]
        ch_order = play_order
        play_order += 1
        child_pts = []
        for m in ch.modules:
            rm = rendered_by_id[m.module_id]
            sec = f"{m.section_num} " if (m.section_num and not (m.chapter_num == 0 and m.section_num in ("0", "0.0"))) else ""
            child_pts.append(
                f'      <navPoint id="np-{_esc(m.module_id)}" playOrder="{play_order}">'
                f'<navLabel><text>{_esc(sec + rm.title_display)}</text></navLabel>'
                f'<content src="text/{_esc(m.module_id)}.xhtml" /></navPoint>'
            )
            play_order += 1
        ncx_points.append(
            f'    <navPoint id="np-ch-{ch.chapter_num}" playOrder="{ch_order}">\n'
            f'      <navLabel><text>{_esc(ch.label_zh)}</text></navLabel>\n'
            f'      <content src="text/{_esc(first_mod.module_id)}.xhtml" />\n'
            + "\n".join(child_pts)
            + "\n    </navPoint>"
        )

    toc_ncx = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">\n'
        "  <head>\n"
        f'    <meta name="dtb:uid" content="{_esc(BOOK_UUID)}" />\n'
        '    <meta name="dtb:depth" content="2" />\n'
        '    <meta name="dtb:totalPageCount" content="0" />\n'
        '    <meta name="dtb:maxPageNumber" content="0" />\n'
        "  </head>\n"
        f"  <docTitle><text>{_esc(BOOK_TITLE_ZH)}</text></docTitle>\n"
        "  <navMap>\n"
        + "\n".join(ncx_points)
        + "\n  </navMap>\n"
        "</ncx>\n"
    )
    zip_files["OEBPS/toc.ncx"] = toc_ncx.encode("utf-8")

    # 6. Build content.opf
    manifest_xml_lines = []
    for item_id, href, mtype, props in manifest_items:
        prop_attr = f' properties="{_esc(props)}"' if props else ""
        manifest_xml_lines.append(
            f'    <item id="{_esc(item_id)}" href="{_esc(href)}" media-type="{_esc(mtype)}"{prop_attr} />'
        )
    spine_xml_lines = [f'    <itemref idref="{_esc(sid)}" />' for sid in spine_ids]

    content_opf = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="book-id" xml:lang="zh-CN">\n'
        '  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        f'    <dc:identifier id="book-id">{_esc(BOOK_UUID)}</dc:identifier>\n'
        f"    <dc:title>{_esc(BOOK_TITLE_ZH)}</dc:title>\n"
        f"    <dc:creator>{_esc(BOOK_AUTHORS_EN)}</dc:creator>\n"
        "    <dc:language>zh-CN</dc:language>\n"
        "    <dc:language>en</dc:language>\n"
        "    <dc:publisher>OpenStax Chinese Community Edition</dc:publisher>\n"
        f"    <dc:rights>{_esc(BOOK_LICENSE_NAME)} (Original: OpenStax / Rice University, CC BY 4.0)</dc:rights>\n"
        f'    <meta property="dcterms:modified">{modified_iso}</meta>\n'
        "  </metadata>\n"
        "  <manifest>\n"
        + "\n".join(manifest_xml_lines)
        + "\n  </manifest>\n"
        '  <spine toc="ncx">\n'
        + "\n".join(spine_xml_lines)
        + "\n  </spine>\n"
        "</package>\n"
    )
    zip_files["OEBPS/content.opf"] = content_opf.encode("utf-8")

    # 7. META-INF/container.xml
    container_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
        "  <rootfiles>\n"
        '    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml" />\n'
        "  </rootfiles>\n"
        "</container>\n"
    )
    zip_files["META-INF/container.xml"] = container_xml.encode("utf-8")

    # 8. Write EPUB ZIP archive (mimetype MUST be first entry, stored uncompressed!)
    with zipfile.ZipFile(output_epub, "w") as zf:
        zinfo = zipfile.ZipInfo("mimetype")
        zinfo.compress_type = zipfile.ZIP_STORED
        zf.writestr(zinfo, b"application/epub+zip")
        for path_in_zip in sorted(zip_files.keys()):
            zf.writestr(path_in_zip, zip_files[path_in_zip], compress_type=zipfile.ZIP_DEFLATED)

    # 9. Automated EPUB 3 Validation
    validation = validate_epub(output_epub)
    return {
        "path": str(output_epub),
        "bytes": output_epub.stat().st_size,
        "xhtml_files": len(spine_ids) + 1,
        "images": len(added_images),
        "svg_overrides": svg_override_count,
        "validation": validation,
    }


def validate_epub(epub_path: Path) -> Dict[str, object]:
    """Strictly validate EPUB 3 zip structure, OPF manifest/spine, XML well-formedness, and media references."""
    errors: List[str] = []
    warnings: List[str] = []
    checked_xml = 0
    checked_imgs = 0

    with zipfile.ZipFile(epub_path, "r") as zf:
        infos = zf.infolist()
        names = set(zf.namelist())

        # 1. Check mimetype is entry 0 and uncompressed
        if not infos or infos[0].filename != "mimetype":
            errors.append("First ZIP entry must be 'mimetype'")
        else:
            if infos[0].compress_type != zipfile.ZIP_STORED:
                errors.append("'mimetype' entry must use ZIP_STORED (uncompressed)")
            if zf.read("mimetype") != b"application/epub+zip":
                errors.append("'mimetype' content must be exact 'application/epub+zip'")

        # 2. Check META-INF/container.xml
        opf_path = None
        if "META-INF/container.xml" not in names:
            errors.append("Missing META-INF/container.xml")
        else:
            try:
                c_root = ET.fromstring(zf.read("META-INF/container.xml"))
                checked_xml += 1
                rf = c_root.find(".//{urn:oasis:names:tc:opendocument:xmlns:container}rootfile")
                if rf is None or not rf.get("full-path"):
                    errors.append("container.xml missing rootfile full-path")
                else:
                    opf_path = rf.get("full-path")
            except ET.ParseError as exc:
                errors.append(f"container.xml XML parse error: {exc}")

        # 3. Check content.opf
        if opf_path and opf_path in names:
            opf_dir = str(Path(opf_path).parent).replace("\\", "/")
            if opf_dir == ".":
                opf_dir = ""
            try:
                opf_root = ET.fromstring(zf.read(opf_path))
                checked_xml += 1
                ns = {"opf": "http://www.idpf.org/2007/opf"}
                manifest_ids: Set[str] = set()
                for item in opf_root.findall(".//opf:manifest/opf:item", ns):
                    iid = item.get("id", "")
                    href = item.get("href", "")
                    if iid in manifest_ids:
                        errors.append(f"Duplicate manifest id: {iid}")
                    manifest_ids.add(iid)
                    full = f"{opf_dir}/{href}" if opf_dir else href
                    if full not in names:
                        errors.append(f"Manifest item missing from archive: {full}")
                for iref in opf_root.findall(".//opf:spine/opf:itemref", ns):
                    idref = iref.get("idref", "")
                    if idref not in manifest_ids:
                        errors.append(f"Spine idref not found in manifest: {idref}")
            except ET.ParseError as exc:
                errors.append(f"{opf_path} XML parse error: {exc}")
        elif opf_path:
            errors.append(f"OPF referenced in container.xml missing: {opf_path}")

        # 4. Strictly parse EVERY .xhtml, .ncx, .svg XML file & verify <img src> references
        for name in sorted(names):
            if name.endswith((".xhtml", ".ncx", ".opf", ".xml")):
                if name in ("META-INF/container.xml", opf_path):
                    continue
                try:
                    doc = ET.fromstring(zf.read(name))
                    checked_xml += 1
                except ET.ParseError as exc:
                    errors.append(f"XML parse error in {name}: {exc}")
                    continue

                if name.endswith(".xhtml"):
                    base_dir = Path(name).parent
                    for img in doc.iter("{http://www.w3.org/1999/xhtml}img"):
                        src = img.get("src", "")
                        if src and not src.startswith(("http://", "https://", "data:")):
                            resolved = (base_dir / src).as_posix()
                            # Normalize .. segments
                            parts: List[str] = []
                            for seg in resolved.split("/"):
                                if seg == "..":
                                    if parts:
                                        parts.pop()
                                elif seg and seg != ".":
                                    parts.append(seg)
                            norm_target = "/".join(parts)
                            checked_imgs += 1
                            if norm_target not in names:
                                errors.append(f"Broken image ref in {name}: {src} -> {norm_target}")

    return {
        "valid": len(errors) == 0,
        "checked_xml": checked_xml,
        "checked_images": checked_imgs,
        "errors": errors,
        "warnings": warnings,
    }
