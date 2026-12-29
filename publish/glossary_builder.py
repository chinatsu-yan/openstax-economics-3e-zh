"""Master Bilingual Glossary Generator (dist/glossary_zh_en.md)."""
from __future__ import annotations

import datetime as dt
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

from .models import (
    BOOK_LICENSE_NAME,
    BOOK_TITLE_EN,
    BOOK_TITLE_ZH,
    DOMAIN_LABELS_ZH,
    GlossaryEntry,
    ModuleMeta,
)


def _escape_md_cell(text: str) -> str:
    return str(text or "").replace("|", "\\|").replace("\r\n", " ").replace("\n", " ").strip()


def build_master_glossary(
    *,
    output_md: Path,
    glossary_entries: List[GlossaryEntry],
    all_modules: List[ModuleMeta],
    chapter_titles: Dict[int, Dict[str, str]],
) -> Dict[str, int]:
    """Generate dist/glossary_zh_en.md sorted A–Z and grouped by economics domain & chapter."""
    output_md.parent.mkdir(parents=True, exist_ok=True)
    mod_by_id = {m.module_id: m for m in all_modules}

    def _chapter_label(ch_num: int) -> str:
        info = chapter_titles.get(ch_num, {})
        zh = info.get("title_zh", "")
        if ch_num == 0:
            return zh or "前言"
        if ch_num >= 101:
            letter = chr(ord("A") + (ch_num - 101))
            return zh if zh.startswith("附录") else f"附录 {letter}：{zh}"
        return f"第 {ch_num:02d} 章 {zh}" if zh else f"第 {ch_num:02d} 章"

    def _format_module_refs(mod_ids: List[str]) -> str:
        refs = []
        seen = set()
        for mid in mod_ids:
            m = mod_by_id.get(mid)
            if not m:
                label = mid
            elif m.chapter_num == 0:
                label = "前言"
            elif m.chapter_num >= 101:
                label = f"App {chr(ord('A') + (m.chapter_num - 101))}"
            elif m.section_num:
                label = f"Ch{m.chapter_num:02d} (§{m.section_num})"
            else:
                label = f"Ch{m.chapter_num:02d}"
            if label not in seen:
                seen.add(label)
                refs.append(label)
        return ", ".join(refs) if refs else "—"

    sorted_az = sorted(glossary_entries, key=lambda x: x.en.lower())
    domain_counts: Dict[str, int] = defaultdict(int)
    for g in sorted_az:
        domain_counts[g.domain or "general"] += 1

    today = dt.datetime.now().strftime("%Y-%m-%d")
    lines: List[str] = [
        f"# {BOOK_TITLE_ZH} — 全书双语核心术语总表",
        "",
        f"> 原著：*{BOOK_TITLE_EN}*（OpenStax / Rice University）  ",
        f"> 术语总数：**{len(sorted_az)}** 条 · 生成日期：{today} · 开源协议：{BOOK_LICENSE_NAME}",
        "",
        "## 学科领域分布",
        "",
        "| 学科领域 | Domain | 术语数量 |",
        "| :--- | :--- | ---: |",
    ]
    for dom in sorted(domain_counts.keys()):
        lines.append(f"| {DOMAIN_LABELS_ZH.get(dom, dom)} | `{dom}` | {domain_counts[dom]} |")

    # Part I: Alphabetical Index (A-Z)
    lines.extend(["", "---", "", "## 第一部分：按英文首字母排序总表（A–Z Alphabetical Index）", ""])
    by_letter: Dict[str, List[GlossaryEntry]] = defaultdict(list)
    for g in sorted_az:
        lt = g.en[0].upper() if g.en and g.en[0].isalpha() else "#"
        by_letter[lt].append(g)

    letters = sorted(by_letter.keys())
    if letters:
        nav_links = " | ".join(
            f"[{lt}](#az-{'num' if lt == '#' else lt.lower()})" for lt in letters
        )
        lines.extend([nav_links, ""])

    for lt in letters:
        anc = "num" if lt == "#" else lt.lower()
        lines.extend(
            [
                f'### <a id="az-{anc}"></a>{lt}',
                "",
                "| 英文术语 (English) | 标准中文译名 | 领域 | 出现章节 | 核心释义 |",
                "| :--- | :--- | :--- | :--- | :--- |",
            ]
        )
        for g in by_letter[lt]:
            zh_col = _escape_md_cell(g.zh or g.en)
            if g.aliases_zh:
                zh_col += f"（别名：{_escape_md_cell('、'.join(g.aliases_zh))}）"
            dom_col = _escape_md_cell(DOMAIN_LABELS_ZH.get(g.domain, g.domain))
            refs_col = _escape_md_cell(_format_module_refs(g.modules))
            def_col = _escape_md_cell(g.definition_zh or g.definition_en or "—")
            lines.append(f"| **{_escape_md_cell(g.en)}** | {zh_col} | {dom_col} | {refs_col} | {def_col} |")
        lines.append("")

    # Part II: Grouped by Economics Domain & Chapter
    lines.extend(["---", "", "## 第二部分：按学科领域与章节分组索引（Grouped by Domain & Chapter）", ""])
    domain_order = ["general", "micro", "macro", "international"]
    all_domains = [d for d in domain_order if d in domain_counts] + sorted(
        d for d in domain_counts.keys() if d not in domain_order
    )

    for dom in all_domains:
        dom_entries = [g for g in sorted_az if (g.domain or "general") == dom]
        lines.extend([f"### {DOMAIN_LABELS_ZH.get(dom, dom)}（`{dom}`，共 {len(dom_entries)} 条）", ""])

        by_ch: Dict[int, List[GlossaryEntry]] = defaultdict(list)
        for g in dom_entries:
            ch_num = 999
            for mid in g.modules:
                if mid in mod_by_id:
                    ch_num = mod_by_id[mid].chapter_num
                    break
            by_ch[ch_num].append(g)

        for ch_num in sorted(by_ch.keys()):
            ch_heading = _chapter_label(ch_num) if ch_num != 999 else "通用 / 跨章节术语"
            lines.extend([f"#### {ch_heading}", ""])
            for g in by_ch[ch_num]:
                aliases = f"（又译：{'、'.join(g.aliases_zh)}）" if g.aliases_zh else ""
                meaning = g.definition_zh or g.definition_en or ""
                if meaning:
                    lines.append(f"- **{g.zh or g.en}**{aliases}（*{g.en}*）：{meaning}")
                else:
                    lines.append(f"- **{g.zh or g.en}**{aliases}（*{g.en}*）")
            lines.append("")

    output_md.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return {
        "terms": len(sorted_az),
        "domains": len(domain_counts),
        "bytes": output_md.stat().st_size,
    }
