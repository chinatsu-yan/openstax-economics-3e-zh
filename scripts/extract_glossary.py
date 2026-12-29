#!/usr/bin/env python3
"""Extract all <glossary><definition> terms and inline <term> occurrences across all 182 CNXML modules.

Writes:
  glossary/raw_terms.json
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Set

# Reuse collection parser & MathML converter from extract_book.py
sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_book import (
    NS_CNX,
    NS_MATH,
    local_tag,
    mathml_to_latex,
    normalize_term_key,
    normalize_ws,
    parse_collection,
    tag_ns,
)


def render_meaning_plain(el: ET.Element) -> str:
    """Convert a <meaning> element to clean plain/Markdown+LaTeX text without raw XML."""
    parts: List[str] = []
    if el.text:
        parts.append(normalize_ws(el.text))
    for ch in el:
        tag = local_tag(ch.tag)
        ns = tag_ns(ch.tag)
        if ns == NS_MATH and tag == "math":
            tex = re.sub(r"\s*\n\s*", " ", mathml_to_latex(ch)).strip()
            if tex:
                parts.append(f"${tex}$")
        elif tag == "sub":
            parts.append(f"_{normalize_ws(''.join(ch.itertext())).strip()}")
        elif tag == "sup":
            parts.append(f"^{normalize_ws(''.join(ch.itertext())).strip()}")
        else:
            parts.append(render_meaning_plain(ch))
        if ch.tail:
            parts.append(normalize_ws(ch.tail))
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def infer_domain(chapters: Set[int], parts: Set[str]) -> str:
    """Suggest domain (micro|macro|international|general) based on chapter occurrences."""
    intl_chapters = {23, 29, 32, 33, 34}
    intro_chapters = {0, 1, 2, 101}
    if chapters and chapters.issubset(intl_chapters):
        return "international"
    if chapters and chapters.issubset(intro_chapters):
        return "general"
    has_micro = "micro" in parts or bool(chapters & {102, 103})
    has_macro = "macro" in parts or bool(chapters & {104, 105})
    has_intl = bool(chapters & intl_chapters)
    if has_intl and not has_micro and not (chapters - intl_chapters - intro_chapters):
        return "international"
    if has_micro and has_macro:
        return "general"
    if has_macro:
        return "macro"
    if has_micro:
        return "micro"
    return "general"


def main() -> int:
    project_root = Path(__file__).resolve().parent.parent
    upstream_dir = project_root / "upstream"
    glossary_dir = project_root / "glossary"
    glossary_dir.mkdir(parents=True, exist_ok=True)

    modules = parse_collection(upstream_dir)

    entries: Dict[str, Dict[str, Any]] = {}
    glossary_defs_raw = 0
    inline_occurrences_raw = 0

    def get_entry(key: str) -> Dict[str, Any]:
        if key not in entries:
            entries[key] = {
                "en": key,
                "display_forms": [],
                "in_glossary": False,
                "in_inline": False,
                "definition_en": "",
                "alt_definitions_en": [],
                "glossary_modules": [],
                "inline_modules": [],
                "modules": [],
                "chapters": set(),
                "parts": set(),
                "inline_count": 0,
                "no_emphasis_count": 0,
            }
        return entries[key]

    for info in modules:
        mod_id = info["module_id"]
        ch_num = info["chapter_num"]
        part = info["part"]
        cnxml_path = upstream_dir / "modules" / mod_id / "index.cnxml"
        root = ET.parse(cnxml_path).getroot()

        # 1. Extract <glossary><definition>
        glossary_el = root.find(f"{{{NS_CNX}}}glossary")
        if glossary_el is not None:
            for defn in glossary_el.findall(f"{{{NS_CNX}}}definition"):
                term_el = defn.find(f"{{{NS_CNX}}}term")
                mean_el = defn.find(f"{{{NS_CNX}}}meaning")
                if term_el is None:
                    continue
                raw_term = normalize_ws("".join(term_el.itertext())).strip()
                key = normalize_term_key(raw_term)
                if not key:
                    continue
                glossary_defs_raw += 1
                meaning = render_meaning_plain(mean_el) if mean_el is not None else ""

                rec = get_entry(key)
                rec["in_glossary"] = True
                if raw_term not in rec["display_forms"]:
                    rec["display_forms"].append(raw_term)
                if meaning:
                    if not rec["definition_en"]:
                        rec["definition_en"] = meaning
                    elif meaning != rec["definition_en"] and meaning not in rec["alt_definitions_en"]:
                        rec["alt_definitions_en"].append(meaning)
                if mod_id not in rec["glossary_modules"]:
                    rec["glossary_modules"].append(mod_id)
                if mod_id not in rec["modules"]:
                    rec["modules"].append(mod_id)
                rec["chapters"].add(ch_num)
                rec["parts"].add(part)

        # 2. Extract inline <term> inside <content>
        content_el = root.find(f"{{{NS_CNX}}}content")
        if content_el is not None:
            for term_el in content_el.iter(f"{{{NS_CNX}}}term"):
                raw_term = normalize_ws("".join(term_el.itertext())).strip()
                key = normalize_term_key(raw_term)
                if not key:
                    continue
                inline_occurrences_raw += 1
                cls = normalize_ws(term_el.attrib.get("class", "")).strip().lower()

                rec = get_entry(key)
                rec["in_inline"] = True
                rec["inline_count"] += 1
                if "no-emphasis" in cls or "no emphasis" in cls:
                    rec["no_emphasis_count"] += 1
                if raw_term not in rec["display_forms"]:
                    rec["display_forms"].append(raw_term)
                if mod_id not in rec["inline_modules"]:
                    rec["inline_modules"].append(mod_id)
                if mod_id not in rec["modules"]:
                    rec["modules"].append(mod_id)
                rec["chapters"].add(ch_num)
                rec["parts"].add(part)

    # Finalize sorted term list
    sorted_terms: List[Dict[str, Any]] = []
    for key in sorted(entries.keys()):
        rec = entries[key]
        chapters_sorted = sorted(rec["chapters"])
        parts_sorted = sorted(rec["parts"])
        sorted_terms.append({
            "en": rec["en"],
            "display_forms": rec["display_forms"],
            "in_glossary": rec["in_glossary"],
            "in_inline": rec["in_inline"],
            "definition_en": rec["definition_en"],
            "alt_definitions_en": rec["alt_definitions_en"],
            "glossary_modules": rec["glossary_modules"],
            "inline_modules": rec["inline_modules"],
            "modules": rec["modules"],
            "chapters": chapters_sorted,
            "parts": parts_sorted,
            "inline_count": rec["inline_count"],
            "no_emphasis_count": rec["no_emphasis_count"],
            "suggested_domain": infer_domain(rec["chapters"], rec["parts"]),
        })

    unique_glossary = sum(1 for t in sorted_terms if t["in_glossary"])
    unique_inline = sum(1 for t in sorted_terms if t["in_inline"])
    inline_only = sum(1 for t in sorted_terms if t["in_inline"] and not t["in_glossary"])
    glossary_only = sum(1 for t in sorted_terms if t["in_glossary"] and not t["in_inline"])
    domain_counts = dict(Counter(t["suggested_domain"] for t in sorted_terms))

    payload = {
        "meta": {
            "book": "Principles of Economics 3e",
            "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "total_modules": len(modules),
            "glossary_definitions_raw": glossary_defs_raw,
            "unique_glossary_terms": unique_glossary,
            "inline_term_occurrences": inline_occurrences_raw,
            "unique_inline_terms": unique_inline,
            "inline_only_terms": inline_only,
            "glossary_only_terms": glossary_only,
            "total_unique_terms": len(sorted_terms),
            "domain_counts": domain_counts,
        },
        "terms": sorted_terms,
    }

    out_path = glossary_dir / "raw_terms.json"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")

    print("=== GLOSSARY EXTRACTION COMPLETE ===")
    for k, v in payload["meta"].items():
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
