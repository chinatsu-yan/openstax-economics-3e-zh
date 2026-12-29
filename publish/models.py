"""Data models and contract loaders for OpenStax Principles of Economics 3e (ZH)."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


BOOK_TITLE_ZH = "经济学原理（第三版）"
BOOK_TITLE_EN = "Principles of Economics 3e"
BOOK_SUBTITLE_ZH = "OpenStax 开源大学教材 · 简体中文译本"
BOOK_AUTHORS_EN = "Steven A. Greenlaw, David Shapiro, Daniel MacDonald"
BOOK_AUTHORS_ZH = "史蒂文·A·格林劳（Steven A. Greenlaw）、大卫·夏皮罗（David Shapiro）、丹尼尔·麦克唐纳（Daniel MacDonald）"
BOOK_LICENSE_NAME = "CC BY-NC-SA 4.0"
BOOK_LICENSE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans"
BOOK_UPSTREAM_URL = "https://openstax.org/details/books/principles-economics-3e"
BOOK_UUID = "urn:uuid:7c6e4b3a-8e34-4f92-a3e8-openstax-econ3e-zh"

PART_LABELS_ZH: Dict[str, str] = {
    "front": "前言与导读",
    "micro": "微观经济学",
    "macro": "宏观经济学",
    "appendix": "附录",
}

PART_LABELS_EN: Dict[str, str] = {
    "front": "Front Matter",
    "micro": "Microeconomics",
    "macro": "Macroeconomics",
    "appendix": "Appendices",
}

DOMAIN_LABELS_ZH: Dict[str, str] = {
    "micro": "微观经济学",
    "macro": "宏观经济学",
    "international": "国际经济学",
    "general": "经济学基础与方法",
    "finance": "金融与市场",
    "public": "公共经济学",
}

# Fallback chapter titles used only if glossary/chapter_titles.json is not yet present.
DEFAULT_CHAPTER_TITLES: Dict[int, Tuple[str, str]] = {
    0: ("前言", "Preface"),
    1: ("欢迎来到经济学世界！", "Welcome to Economics!"),
    2: ("稀缺世界中的选择", "Choice in a World of Scarcity"),
    3: ("需求与供给", "Demand and Supply"),
    4: ("劳动力市场与金融市场", "Labor and Financial Markets"),
    5: ("弹性", "Elasticity"),
    6: ("消费者选择", "Consumer Choices"),
    7: ("生产、成本与行业结构", "Production, Costs, and Industry Structure"),
    8: ("完全竞争", "Perfect Competition"),
    9: ("垄断", "Monopoly"),
    10: ("垄断竞争与寡头", "Monopolistic Competition and Oligopoly"),
    11: ("垄断与反垄断政策", "Monopoly and Antitrust Policy"),
    12: ("环境保护与负外部性", "Environmental Protection and Negative Externalities"),
    13: ("正外部性与公共物品", "Positive Externalities and Public Goods"),
    14: ("劳动力市场与收入", "Labor Markets and Income"),
    15: ("贫困与经济不平等", "Poverty and Economic Inequality"),
    16: ("信息、风险与保险", "Information, Risk, and Insurance"),
    17: ("金融市场", "Financial Markets"),
    18: ("公共经济", "Public Economy"),
    19: ("宏观经济学视角", "The Macroeconomic Perspective"),
    20: ("经济增长", "Economic Growth"),
    21: ("失业", "Unemployment"),
    22: ("通货膨胀", "Inflation"),
    23: ("国际贸易与资本流动", "The International Trade and Capital Flows"),
    24: ("总需求与总供给模型", "The Aggregate Demand/Aggregate Supply Model"),
    25: ("凯恩斯主义视角", "The Keynesian Perspective"),
    26: ("新古典主义视角", "The Neoclassical Perspective"),
    27: ("货币与银行", "Money and Banking"),
    28: ("货币政策与银行监管", "Monetary Policy and Bank Regulation"),
    29: ("汇率与国际资本流动", "Exchange Rates and International Capital Flows"),
    30: ("政府预算与财政政策", "Government Budgets and Fiscal Policy"),
    31: ("政府借贷的影响", "The Impacts of Government Borrowing"),
    32: ("世界各国的宏观经济政策", "Macroeconomic Policy Around the World"),
    33: ("国际贸易", "International Trade"),
    34: ("全球化与贸易保护主义", "Globalization and Protectionism"),
    101: ("附录 A：数学在经济学原理中的应用", "Appendix A: The Use of Mathematics in Principles of Economics"),
    102: ("附录 B：无差异曲线", "Appendix B: Indifference Curves"),
    103: ("附录 C：贴现现值", "Appendix C: Present Discounted Value"),
    104: ("附录 D：支出-产出模型", "Appendix D: The Expenditure-Output Model"),
    105: ("附录 E：有限准备金环境下公开市场操作如何影响资产负债表", "Appendix E: How Open Market Operations Affect Balance Sheets in a Limited Reserves Environment"),
}


@dataclass
class ModuleMeta:
    module_id: str
    part: str
    chapter_num: int
    chapter_slug: str
    section_num: str
    title_en: str
    source_path: str
    zh_path: str
    figures: List[str] = field(default_factory=list)
    status: str = "extracted"
    order_index: int = 0
    title_zh: str = ""
    chapter_title_zh: str = ""
    chapter_title_en: str = ""
    is_translated: bool = False


@dataclass
class ChapterGroup:
    chapter_num: int
    part: str
    chapter_slug: str
    title_zh: str
    title_en: str
    modules: List[ModuleMeta] = field(default_factory=list)

    @property
    def label_zh(self) -> str:
        if self.chapter_num == 0:
            return self.title_zh or "前言"
        if self.chapter_num >= 101:
            letter = chr(ord("A") + (self.chapter_num - 101))
            if self.title_zh.startswith("附录"):
                return self.title_zh
            return f"附录 {letter}：{self.title_zh}"
        if re.match(r"^第\s*\d+\s*章", self.title_zh):
            return self.title_zh
        return f"第 {self.chapter_num} 章 {self.title_zh}"

    @property
    def short_code(self) -> str:
        if self.chapter_num == 0:
            return "前言"
        if self.chapter_num >= 101:
            letter = chr(ord("A") + (self.chapter_num - 101))
            return f"附录 {letter}"
        return f"第 {self.chapter_num} 章"


@dataclass
class GlossaryEntry:
    en: str
    zh: str
    aliases_zh: List[str] = field(default_factory=list)
    forbidden_zh: List[str] = field(default_factory=list)
    domain: str = "general"
    definition_zh: str = ""
    definition_en: str = ""
    modules: List[str] = field(default_factory=list)


@dataclass
class RenderedModule:
    meta: ModuleMeta
    title_display: str
    title_en: str
    title_zh: str
    is_translated: bool
    lang: str
    web_html: str
    web_bilingual_html: str
    epub_xhtml: str
    pdf_html: str
    plain_text_zh: str
    plain_text_en: str
    headings: List[Tuple[str, str]] = field(default_factory=list)  # (id, text)
    used_media_en: List[str] = field(default_factory=list)
    used_media_zh_svg: List[str] = field(default_factory=list)
    has_mathml: bool = False
    has_svg: bool = False


def _parse_chapter_key(key: Any) -> Optional[int]:
    if isinstance(key, int):
        return key
    s = str(key).strip().lower()
    if s in ("0", "00", "preface", "00_preface", "front"):
        return 0
    m = re.match(r"^(?:ch|chapter)?[-_]?0*(\d+)$", s)
    if m:
        return int(m.group(1))
    m_app = re.match(r"^(?:app|appendix)[-_ ]?([a-e])$", s)
    if m_app:
        return 101 + (ord(m_app.group(1)) - ord("a"))
    return None


def load_chapter_titles(root: Path) -> Dict[int, Dict[str, str]]:
    """Load glossary/chapter_titles.json with resilient schema normalization."""
    result: Dict[int, Dict[str, str]] = {}
    for num, (zh, en) in DEFAULT_CHAPTER_TITLES.items():
        result[num] = {"title_zh": zh, "title_en": en}

    path = root / "glossary" / "chapter_titles.json"
    if not path.exists():
        return result

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return result

    def _ingest_entry(num: Optional[int], item: Any) -> None:
        if num is None:
            return
        if isinstance(item, str):
            result.setdefault(num, {"title_zh": "", "title_en": ""})
            result[num]["title_zh"] = item
        elif isinstance(item, dict):
            zh = (
                item.get("title_zh")
                or item.get("zh")
                or item.get("chinese")
                or item.get("name_zh")
                or ""
            )
            en = (
                item.get("title_en")
                or item.get("en")
                or item.get("english")
                or item.get("name_en")
                or result.get(num, {}).get("title_en", "")
            )
            if zh or en:
                result[num] = {
                    "title_zh": zh or result.get(num, {}).get("title_zh", ""),
                    "title_en": en or result.get(num, {}).get("title_en", ""),
                }

    if isinstance(data, list):
        for entry in data:
            if isinstance(entry, dict):
                num = _parse_chapter_key(
                    entry.get("chapter_num")
                    if entry.get("chapter_num") is not None
                    else entry.get("id") or entry.get("slug") or entry.get("key")
                )
                _ingest_entry(num, entry)
    elif isinstance(data, dict):
        # Check nested containers like {"chapters": ..., "appendices": ..., "preface": ...}
        if "preface" in data:
            _ingest_entry(0, data["preface"])
        for container_key in ("chapters", "appendices", "items"):
            container = data.get(container_key)
            if isinstance(container, list):
                for entry in container:
                    if isinstance(entry, dict):
                        num = _parse_chapter_key(
                            entry.get("chapter_num")
                            if entry.get("chapter_num") is not None
                            else entry.get("id") or entry.get("slug") or entry.get("code")
                        )
                        _ingest_entry(num, entry)
            elif isinstance(container, dict):
                for k, v in container.items():
                    _ingest_entry(_parse_chapter_key(k), v)
        # Also scan direct keys
        for k, v in data.items():
            if k in ("preface", "chapters", "appendices", "items", "parts", "meta", "metadata", "book"):
                continue
            num = _parse_chapter_key(k)
            if num is not None:
                _ingest_entry(num, v)

    return result


def load_manifest(root: Path, chapter_titles: Dict[int, Dict[str, str]]) -> List[ModuleMeta]:
    """Load progress/manifest.json into an ordered list of ModuleMeta."""
    path = root / "progress" / "manifest.json"
    if not path.exists():
        raise FileNotFoundError(f"Manifest not found: {path}")

    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict):
        entries = raw.get("modules") or raw.get("items") or []
    elif isinstance(raw, list):
        entries = raw
    else:
        raise ValueError(f"Unsupported manifest.json top-level type: {type(raw)}")

    modules: List[ModuleMeta] = []
    for idx, row in enumerate(entries):
        ch_num = int(row.get("chapter_num", 0))
        ch_info = chapter_titles.get(ch_num, {})
        source_path = str(row.get("source_path", "")).replace("\\", "/")
        zh_path = str(row.get("zh_path", "")).replace("\\", "/")
        if not zh_path and source_path.startswith("source_en/"):
            zh_path = "translated_zh/" + source_path[len("source_en/"):]

        zh_file = root / zh_path if zh_path else None
        is_translated = bool(zh_file and zh_file.is_file() and zh_file.stat().st_size > 20)

        modules.append(
            ModuleMeta(
                module_id=str(row.get("module_id", f"m{idx:05d}")),
                part=str(row.get("part", "front")),
                chapter_num=ch_num,
                chapter_slug=str(row.get("chapter_slug", f"ch{ch_num:02d}")),
                section_num=str(row.get("section_num", "")),
                title_en=str(row.get("title_en", "")),
                source_path=source_path,
                zh_path=zh_path,
                figures=list(row.get("figures") or []),
                status=str(row.get("status", "extracted")),
                order_index=idx,
                title_zh=str(row.get("title_zh", "")),
                chapter_title_zh=ch_info.get("title_zh", ""),
                chapter_title_en=ch_info.get("title_en", ""),
                is_translated=is_translated,
            )
        )

    return modules


def filter_modules_by_scope(
    modules: List[ModuleMeta],
    scope: str,
    chapters_override: Optional[List[int]] = None,
) -> List[ModuleMeta]:
    """Select modules according to --scope (pilot|available|full) or explicit chapters."""
    if chapters_override is not None:
        allowed = set(chapters_override)
        return [m for m in modules if m.chapter_num in allowed]

    if scope == "micro":
        return [m for m in modules if m.part in ("front", "micro")]
    if scope == "pilot":
        return [m for m in modules if m.chapter_num in (0, 1, 5)]
    if scope == "available":
        return [m for m in modules if m.is_translated]
    if scope == "full":
        return list(modules)
    raise ValueError(f"Unknown scope: {scope!r}. Expected pilot, available, or full.")


def group_chapters(modules: List[ModuleMeta]) -> List[ChapterGroup]:
    """Group ordered modules into ChapterGroups preserving reading order."""
    groups: List[ChapterGroup] = []
    by_num: Dict[int, ChapterGroup] = {}
    for m in modules:
        if m.chapter_num not in by_num:
            grp = ChapterGroup(
                chapter_num=m.chapter_num,
                part=m.part,
                chapter_slug=m.chapter_slug,
                title_zh=m.chapter_title_zh or m.title_zh or m.title_en,
                title_en=m.chapter_title_en or m.title_en,
            )
            by_num[m.chapter_num] = grp
            groups.append(grp)
        by_num[m.chapter_num].modules.append(m)
    return groups


def load_canonical_glossary(root: Path) -> List[GlossaryEntry]:
    """Load glossary/canonical_glossary.json (supporting list or dict schemas)."""
    path = root / "glossary" / "canonical_glossary.json"
    if not path.exists():
        return []

    raw = json.loads(path.read_text(encoding="utf-8"))
    items: List[Dict[str, Any]] = []
    if isinstance(raw, list):
        items = [x for x in raw if isinstance(x, dict)]
    elif isinstance(raw, dict):
        if isinstance(raw.get("terms"), list):
            items = [x for x in raw["terms"] if isinstance(x, dict)]
        elif isinstance(raw.get("entries"), list):
            items = [x for x in raw["entries"] if isinstance(x, dict)]
        elif isinstance(raw.get("glossary"), list):
            items = [x for x in raw["glossary"] if isinstance(x, dict)]
        else:
            for k, v in raw.items():
                if isinstance(v, dict):
                    row = dict(v)
                    row.setdefault("en", k)
                    items.append(row)

    entries: List[GlossaryEntry] = []
    for row in items:
        en = str(row.get("en") or row.get("term_en") or "").strip()
        zh = str(row.get("zh") or row.get("term_zh") or "").strip()
        if not en:
            continue
        aliases = row.get("aliases_zh") or row.get("aliases") or []
        if isinstance(aliases, str):
            aliases = [aliases] if aliases else []
        forbidden = row.get("forbidden_zh") or row.get("forbidden") or []
        if isinstance(forbidden, str):
            forbidden = [forbidden] if forbidden else []
        mods = row.get("modules") or []
        if isinstance(mods, str):
            mods = [mods] if mods else []
        entries.append(
            GlossaryEntry(
                en=en,
                zh=zh,
                aliases_zh=[str(a) for a in aliases if a],
                forbidden_zh=[str(f) for f in forbidden if f],
                domain=str(row.get("domain") or "general").strip().lower(),
                definition_zh=str(row.get("definition_zh") or row.get("meaning_zh") or "").strip(),
                definition_en=str(row.get("definition_en") or row.get("meaning_en") or "").strip(),
                modules=[str(m) for m in mods if m],
            )
        )

    return entries
