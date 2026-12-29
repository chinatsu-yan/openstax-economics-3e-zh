# -*- coding: utf-8 -*-
"""
Media Asset Classifier & Catalog Generator for OpenStax *Principles of Economics 3e* (Chinese Edition).

Reads:
  - progress/manifest.json
  - source_en/**/*.md  (<figure> blocks with alt text and captions)
  - media/*            (image dimensions & color/whiteness statistics via Pillow/numpy)
  - media_zh/*.svg     (tracks already-generated L2 Chinese vector SVG diagrams)

Writes:
  - progress/media_catalog.json

Classifies every referenced textbook figure into one of three tiers:
  - photo          : Real-world photographs, portraits, editorial artwork (keep original raster)
  - l1_data_chart  : Empirical time-series, bar/pie charts, maps, complex data graphics (keep raster + L1 Chinese legend)
  - l2_core_model  : Core theoretical economics models, curves, and schematic diagrams (redraw as L2 Chinese vector SVG)
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
MANIFEST_PATH = PROJECT_ROOT / "progress" / "manifest.json"
MEDIA_DIR = PROJECT_ROOT / "media"
MEDIA_ZH_DIR = PROJECT_ROOT / "media_zh"
CATALOG_OUT = PROJECT_ROOT / "progress" / "media_catalog.json"

# Manual overrides populated after visual inspection with read_file (100% ground-truth verified).
# Format: "filename_stem": ("category", "short verification note")
VERIFIED_OVERRIDES: Dict[str, Tuple[str, str]] = {
    # --- Chapter 01 (all 10 figures visually inspected) ---
    "CNX_Econ3ev1-2_C01_00": ("photo", "Ch01 Fig 1.1: social media icons pinned on corkboard photo"),
    "CNX_Econ_C01_003": ("photo", "Ch01 Fig 1.2: scarcity photograph (homeless individuals on benches)"),
    "CNX_Econ_C01_008": ("photo", "Ch01 Fig 1.3: portrait engraving of Adam Smith"),
    "CNX_Econ_C01_009": ("photo", "Ch01 Fig 1.4: shoe factory assembly line workers photograph"),
    "CNX_Econ3e_C01_011": ("photo", "Ch01 Fig 1.5: portraits of Nobel laureates Duflo, Banerjee, Kremer"),
    "CNX_Econ_C01_004": ("photo", "Ch01 Fig 1.6: archival portrait photograph of John Maynard Keynes"),
    "CNX_Econ2e_C01_002": ("l2_core_model", "Ch01 Fig 1.7: Circular Flow Diagram (Households, Firms, A/B/C/D loops)"),
    "CNX_Econ_C01_005": ("photo", "Ch01 Fig 1.8: Giza pyramids photograph"),
    "CNX_Econ_C01_006": ("photo", "Ch01 Fig 1.9: New York Stock Exchange entrance photograph"),
    "CNX_Econ_C01_007": ("photo", "Ch01 Fig 1.10: container cargo ship photograph"),
    # --- Chapter 05 (all 11 figures visually inspected) ---
    "CNX_Econ3e_C05_000": ("photo", "Ch05 Fig 5.1: woman with credit card and laptop photograph"),
    "CNX_Econ3e_C05_003": ("l2_core_model", "Ch05 Fig 5.2: Calculating Price Elasticity of Demand (linear curve pts A-H)"),
    "CNX_Econ3e_C05_023": ("l2_core_model", "Ch05 Fig 5.3: Price Elasticity of Supply (apartments pts A(10,$650), B(13,$700))"),
    "CNX_Econ3e_C05_006": ("l2_core_model", "Ch05 Fig 5.4: Infinite Elasticity (horizontal D and S panels)"),
    "CNX_Econ3e_C05_008": ("l2_core_model", "Ch05 Fig 5.5: Zero Elasticity (vertical D and S panels)"),
    "CNX_Econ_C05_016": ("l2_core_model", "Ch05 Fig 5.6: Constant Unitary Elasticity Demand Curve (P*Q=320 hyperbola)"),
    "CNX_Econ3e_C05_017": ("l2_core_model", "Ch05 Fig 5.7: Constant Unitary Elasticity Supply Curve (origin ray P=0.05Q)"),
    "CNX_Econ3e_C05_019": ("l2_core_model", "Ch05 Fig 5.8: Passing along Cost Savings (S0->S1 right shift, inelastic vs elastic D)"),
    "CNX_Econ3e_C05_020": ("l2_core_model", "Ch05 Fig 5.9: Passing along Higher Costs (S0->S1 left shift, inelastic vs elastic D)"),
    "CNX_Econ3e_C05_025": ("l2_core_model", "Ch05 Fig 5.10: Elasticity and Tax Incidence (Pc, Pe, Pp, Qt, Qe, tax revenue)"),
    "CNX_Econ3e_C05_021": ("l2_core_model", "Ch05 Fig 5.11: Oil Market Supply Shift (E0(17,12) -> E1(16,25) vs E1(13,14))"),
}

# Audited non-photo / empirical-chart / infographic corrections across Ch 02-34 & Appendices
AUDITED_CATEGORY_FIXES: Dict[str, Tuple[str, str]] = {
    # Colored conceptual charts wrongly caught by photo white_frac rule
    "CNX_Econ3e_C19_001": ("l1_data_chart", "Fig 19.2: colored macroeconomic goals/framework infographic"),
    "CNX_Econ3e_C29_014": ("l1_data_chart", "Fig 29.9: colored international borrowing scenario infographic"),
    # Empirical historical data charts that mention theoretical terms
    "CNX_Econ3e_C25_032": ("l1_data_chart", "Fig 25.9: empirical 1960-1969 U.S. Phillips curve data"),
    "CNX_Econ3e_C25_033": ("l1_data_chart", "Fig 25.10: empirical 1960-1979 U.S. Phillips curve data"),
    "CNX_Econ3ev1-2_C30_13": ("l1_data_chart", "Fig 30.13: empirical historical actual vs standardized deficit"),
    "CNX_Econ3ev1-2_C31_04": ("l1_data_chart", "Fig 31.7: empirical historical U.S. budget deficit vs private investment"),
    "CNX_Econ_A01_008": ("l1_data_chart", "Fig A3: empirical CDC length-weight growth curve"),
    "CNX_Econ3e_A01_009": ("l1_data_chart", "Fig A4: empirical physics altitude-air density curve"),
    "CNX_Econ3e_C14_004": ("l1_data_chart", "Fig 15.8: empirical U.S. 1980 vs 2020 income Lorenz curve"),
    # T-account balance sheet images & conceptual boxes (keep raster + L1 legend)
    "CNX_Econ_C27_001": ("l1_data_chart", "Fig 27.3: M1/M2 Venn/infographic chart"),
    "CNX_Econ3e_C27_004": ("l1_data_chart", "Fig 27.5: Bank T-account balance sheet"),
    "CNX_Econ3e_C27_005": ("l1_data_chart", "Fig 27.6: Bank T-account balance sheet"),
    "CNX_Econ3e_C27_006": ("l1_data_chart", "Fig 27.7: Bank T-account balance sheet"),
    "CNX_Econ3e_C27_007": ("l1_data_chart", "Fig 27.8: Bank T-account balance sheet"),
    "CNX_Econ3e_C27_008": ("l1_data_chart", "Fig 27.9: Bank T-account balance sheet"),
    "CNX_Econ3e_C27_009": ("l1_data_chart", "Fig 27.10: Bank T-account balance sheet"),
    "CNX_Econ3e_C28_011": ("l1_data_chart", "Fig 28.7: monetary policy transmission flowchart infographic"),
    "CNX_Econ3e_C28_014": ("l1_data_chart", "App E Fig E1: Federal Reserve balance sheet diagram"),
    "CNX_Econ3e_C28_015": ("l1_data_chart", "App E Fig E2: Federal Reserve balance sheet diagram"),
    "CNX_Econ3e_C29_020": ("l1_data_chart", "Fig 29.2: portfolio investor FX workflow diagram"),
    "CNX_Econ2e_C29_016": ("l1_data_chart", "Fig 29.10: spectrum of exchange rate policies graphic"),
    "CNX_Econ3e_C18_001": ("l1_data_chart", "Fig 18.2: voting cycle preference infographic"),
    "CNX_Econ3e_C07_001": ("l1_data_chart", "Fig 7.2: spectrum of competition infographic"),
    "CNX_Econ3e_C03_026": ("l1_data_chart", "Fig 3.9: bulleted text diagram of demand shift factors"),
    "CNX_Econ3e_C03_027": ("l1_data_chart", "Fig 3.15: bulleted text diagram of supply shift factors"),
    "CNX_Econ3e_C04_015": ("l1_data_chart", "Fig 4.10: BLS 2020-2030 nursing wage projection chart"),
    "CNX_Econ3e_C04_016": ("l1_data_chart", "Fig 4.11: BLS 2020-2030 nursing supply projection chart"),
}

# Regex for extracting <figure> blocks from source_en Markdown
FIGURE_RE = re.compile(
    r'<figure(?:\s+[^>]*)?>(.*?)</figure>',
    re.DOTALL | re.IGNORECASE,
)
FIG_ID_RE = re.compile(r'<figure[^>]*\bid="([^"]+)"', re.IGNORECASE)
IMG_SRC_RE = re.compile(r'<img[^>]*\bsrc="([^"]+)"', re.IGNORECASE)
IMG_ALT_RE = re.compile(r'<img[^>]*\balt="([^"]*)"', re.IGNORECASE)
CAPTION_RE = re.compile(r'<figcaption[^>]*>(.*?)</figcaption>', re.DOTALL | re.IGNORECASE)
HTML_TAG_RE = re.compile(r'<[^>]+>')

# Semantic keyword sets
PHOTO_CREDIT_CUES = [
    "modification of work by",
    "flickr",
    "wikimedia",
    "getty",
    "pixabay",
    "unsplash",
    "shutterstock",
    "photograph",
    "photo by",
    "public domain",
    "u.s. department of",
    "white house",
    "library of congress",
]

PHOTO_ALT_CUES = [
    "photograph",
    "photo of",
    "picture of",
    "image shows a man",
    "image shows a woman",
    "image shows people",
    "portrait",
    "statue",
    "building",
    "storefront",
    "supermarket",
    "grocery",
    "container ship",
    "cargo ship",
    "factory",
    "workers",
    "farmer",
    "crowd",
    "protest",
    "dollar bill",
    "currency notes",
    "coins",
    "bridge",
    "highway",
    "airport",
    "solar panel",
    "wind turbine",
    "oil rig",
    "hospital",
    "classroom",
    "university",
    "coffee",
    "bread",
    "pizza",
    "gas station",
    "money",
    "bank building",
    "stock exchange",
    "painting",
    "sketch of adam smith",
    "adam smith",
]

DATA_SOURCE_CUES = [
    "fred",
    "bureau of labor statistics",
    "bureau of economic analysis",
    "u.s. census",
    "census bureau",
    "world bank",
    "international monetary fund",
    "imf",
    "oecd",
    "cia world factbook",
    "federal reserve economic data",
    "u.s. department of commerce",
    "u.s. treasury",
    "congressional budget office",
    "energy information administration",
    "eia",
    "environmental protection agency",
    "pew research",
    "tax foundation",
    "national bureau of economic research",
    "nber",
    "world trade organization",
    "u.s. bureau of",
    "economic report of the president",
    "wall street journal",
    "the economist",
    "our world in data",
    "statista",
    "historical",
]

L1_CHART_CUES = [
    "bar graph",
    "bar chart",
    "pie chart",
    "time series",
    "time-series",
    "world map",
    "map of",
    "geographic",
    "scatter plot",
    "histogram",
    "from 19",
    "from 20",
    "1960–",
    "1970–",
    "1980–",
    "1990–",
    "2000–",
    "between 19",
    "between 20",
    "since 19",
    "since 20",
    "by country",
    "by state",
    "by race",
    "by gender",
    "by age",
    "by education",
    "quintile",
    "u.s. gdp",
    "unemployment rate",
    "inflation rate",
    "consumer price index",
    "federal debt",
    "budget deficit",
    "trade balance",
    "current account",
    "exchange rate between",
    "stock market",
    "dow jones",
    "s&p 500",
    "median household income",
    "poverty rate",
    "gini",
    "lorenz curve for the u.s.",
    "percentage of gdp",
    "percent of gdp",
    "share of gdp",
    "per capita gdp",
    "gdp per capita",
    "federal spending",
    "federal revenue",
    "tax revenue",
    "hourly wage",
    "union membership",
    "health care spending",
    "carbon dioxide",
    "co2 emissions",
    "oil prices",
    "gasoline prices",
]

L2_MODEL_CUES = [
    "demand curve",
    "supply curve",
    "demand and supply",
    "supply and demand",
    "equilibrium",
    "circular flow",
    "production possibilities",
    "ppf",
    "budget constraint",
    "budget line",
    "indifference curve",
    "elasticity",
    "unitary elasticity",
    "infinite elasticity",
    "zero elasticity",
    "perfectly elastic",
    "perfectly inelastic",
    "tax incidence",
    "price ceiling",
    "price floor",
    "rent control",
    "minimum wage",
    "consumer surplus",
    "producer surplus",
    "social surplus",
    "deadweight loss",
    "marginal cost",
    "average total cost",
    "average variable cost",
    "average fixed cost",
    "marginal revenue",
    "total cost",
    "total revenue",
    "total utility",
    "marginal utility",
    "long-run average cost",
    "lrac",
    "srac",
    "economies of scale",
    "perfect competition",
    "perfectly competitive",
    "shutdown point",
    "zero-profit",
    "monopoly",
    "monopolistic competition",
    "oligopoly",
    "kinked demand",
    "prisoner",
    "payoff matrix",
    "negative externality",
    "positive externality",
    "social cost",
    "social benefit",
    "marginal social",
    "marginal private",
    "pollution",
    "marketable permit",
    "labor market",
    "financial market",
    "loanable funds",
    "aggregate demand",
    "aggregate supply",
    "ad/as",
    "as/ad",
    "keynesian",
    "neoclassical",
    "phillips curve",
    "expenditure-output",
    "45-degree",
    "money market",
    "money supply",
    "foreign exchange market",
    "exchange rate market",
    "tariff",
    "import quota",
    "laffer curve",
    "shift in demand",
    "shift in supply",
    "shifts to the right",
    "shifts to the left",
    "short-run",
    "long-run",
    "slope of",
    "inverse relationship",
    "positive relationship",
    "non-linear",
    "isoquant",
    "lorenz curve",
    "comparative advantage",
    "division of labor",
    "economies of",
    "command economy",
    "market economy",
    "balance sheet",
    "t-account",
    "crowding out",
    "monetary policy",
    "fiscal policy",
    "expansionary",
    "contractionary",
    "recessionary gap",
    "inflationary gap",
    "potential gdp",
    "natural rate",
    "sticky wage",
    "price stickiness",
    "menu cost",
]

YEAR_RE = re.compile(r"\b(?:18|19|20)\d{2}\b")


def strip_html(text: str) -> str:
    return re.sub(r"\s+", " ", HTML_TAG_RE.sub(" ", text)).strip()


def analyze_image(img_path: Path) -> Dict[str, Any]:
    """Compute lightweight image metrics to separate photos from white-bg diagrams."""
    if not img_path.exists():
        return {
            "exists": False,
            "width": 0,
            "height": 0,
            "file_bytes": 0,
            "white_frac": 0.0,
            "near_white_frac": 0.0,
            "color_std": 0.0,
            "border_white_frac": 0.0,
        }
    file_bytes = img_path.stat().st_size
    try:
        with Image.open(img_path) as im:
            w, h = im.size
            rgb = im.convert("RGB")
            # Downsample for fast, consistent analysis
            thumb = rgb.resize((min(w, 240), max(1, int(h * min(w, 240) / max(w, 1)))))
            arr = np.asarray(thumb, dtype=np.uint8)
            white_mask = (arr[:, :, 0] >= 242) & (arr[:, :, 1] >= 242) & (arr[:, :, 2] >= 242)
            near_white_mask = (arr[:, :, 0] >= 225) & (arr[:, :, 1] >= 225) & (arr[:, :, 2] >= 225)
            # Border pixels (top/bottom/left/right 4px strip)
            border_pixels = np.concatenate([
                arr[:4, :, :].reshape(-1, 3),
                arr[-4:, :, :].reshape(-1, 3),
                arr[:, :4, :].reshape(-1, 3),
                arr[:, -4:, :].reshape(-1, 3),
            ], axis=0)
            border_white = np.mean(
                (border_pixels[:, 0] >= 235)
                & (border_pixels[:, 1] >= 235)
                & (border_pixels[:, 2] >= 235)
            )
            # Fraction of saturated mid-tone natural pixels
            max_c = arr.max(axis=2).astype(np.int16)
            min_c = arr.min(axis=2).astype(np.int16)
            sat = max_c - min_c
            # Unique quantized RGB colors (photos have many smooth gradations; vector diagrams have few)
            quant = (arr // 16).astype(np.uint32)
            q_codes = (quant[:, :, 0] << 8) | (quant[:, :, 1] << 4) | quant[:, :, 2]
            unique_q_colors = int(np.unique(q_codes).size)

            return {
                "exists": True,
                "width": w,
                "height": h,
                "file_bytes": file_bytes,
                "white_frac": round(float(np.mean(white_mask)), 4),
                "near_white_frac": round(float(np.mean(near_white_mask)), 4),
                "border_white_frac": round(float(border_white), 4),
                "unique_q_colors": unique_q_colors,
                "mean_sat": round(float(np.mean(sat)), 2),
            }
    except Exception as exc:
        return {
            "exists": True,
            "width": 0,
            "height": 0,
            "file_bytes": file_bytes,
            "white_frac": 0.0,
            "near_white_frac": 0.0,
            "border_white_frac": 0.0,
            "unique_q_colors": 0,
            "error": str(exc),
        }


def classify_figure(
    stem: str,
    alt: str,
    caption: str,
    img_stats: Dict[str, Any],
    chapter_num: int,
    section_num: str,
) -> Tuple[str, str, bool]:
    """
    Returns (category, reason, visually_verified).
    category in {'photo', 'l1_data_chart', 'l2_core_model'}.
    """
    if stem in VERIFIED_OVERRIDES:
        cat, reason = VERIFIED_OVERRIDES[stem]
        return cat, f"[visually verified] {reason}", True

    if stem in AUDITED_CATEGORY_FIXES:
        cat, reason = AUDITED_CATEGORY_FIXES[stem]
        return cat, f"[audited] {reason}", False

    alt_l = alt.lower()
    cap_l = caption.lower()
    combined = f"{alt_l} {cap_l}"

    # Uncaptioned or bare-number exercise/solution supplemental mini-graphs -> l1_data_chart
    cap_stripped = caption.strip()
    is_bare_fig_num = bool(re.fullmatch(r"Figure\s+[A-Z0-9.\-]+", cap_stripped))
    if (not cap_stripped or is_bare_fig_num) and chapter_num > 0:
        return "l1_data_chart", "supplemental exercise/solution figure (keep raster + L1 legend)", False

    white_frac = img_stats.get("white_frac", 0.0)
    near_white = img_stats.get("near_white_frac", 0.0)
    border_white = img_stats.get("border_white_frac", 0.0)
    uniq_colors = img_stats.get("unique_q_colors", 0)

    # 1. Strong visual photo detection: real photographs have low white/border-white ratio
    #    and rich quantized color count.
    is_chapter_opener = stem.endswith("_000") or stem.endswith("_00") or section_num.endswith(".0")
    has_photo_credit = any(cue in cap_l for cue in PHOTO_CREDIT_CUES)
    has_photo_alt = any(cue in alt_l for cue in PHOTO_ALT_CUES)
    has_data_source = any(cue in combined for cue in DATA_SOURCE_CUES)
    has_l1_chart = any(cue in combined for cue in L1_CHART_CUES)
    has_l2_model = any(cue in combined for cue in L2_MODEL_CUES)
    years_found = YEAR_RE.findall(combined)

    # Rule A: Dark/full-bleed raster image -> photo (unless explicitly a map/chart)
    if border_white < 0.45 and white_frac < 0.25:
        if has_data_source or "map" in combined or "chart" in combined or "graph" in combined:
            if not has_photo_credit and not has_photo_alt and not is_chapter_opener:
                return "l1_data_chart", "non-white chart/map with empirical/chart cues", False
        return "photo", f"full-bleed raster photo (white={white_frac:.2f}, border_white={border_white:.2f})", False

    # Rule B: Chapter opener image with photo credit or high color diversity -> photo
    if is_chapter_opener and (has_photo_credit or uniq_colors > 350 or white_frac < 0.55):
        return "photo", f"chapter opener photograph (white={white_frac:.2f}, colors={uniq_colors})", False

    # Rule C: Explicit photo credit without empirical chart/model diagram structure
    if has_photo_credit and not has_l2_model and not has_l1_chart and not has_data_source:
        return "photo", "editorial/credit photo without chart or model cues", False

    if has_photo_alt and white_frac < 0.50 and not has_l2_model:
        return "photo", "alt-text photo cues with moderate/low whitespace", False

    # Rule D: High color diversity & low white background -> photo / illustration
    if white_frac < 0.38 and near_white < 0.48 and uniq_colors > 450 and not has_l2_model:
        return "photo", f"photographic color distribution (white={white_frac:.2f}, colors={uniq_colors})", False

    # Now image is almost certainly a diagram or chart (white-background textbook figure).
    # Distinguish l1_data_chart vs l2_core_model!

    # Rule E: Explicit empirical data source (FRED, BLS, BEA, Census, World Bank, etc.)
    #         or multiple historical years + chart cues -> l1_data_chart
    if has_data_source and not ("circular flow" in combined):
        # Exception: some textbook model diagrams cite data inspiration but are stylized curves?
        # Almost all FRED/BLS/BEA figures in OpenStax are empirical time-series/bar charts.
        return "l1_data_chart", "empirical institutional data chart (FRED/BLS/BEA/Census/etc.)", False

    if ("bar graph" in combined or "bar chart" in combined or "pie chart" in combined or "world map" in combined or "map of" in combined):
        return "l1_data_chart", "bar/pie/map empirical visualization", False

    if len(set(years_found)) >= 2 and not has_l2_model:
        return "l1_data_chart", f"multi-year empirical time-series ({', '.join(sorted(set(years_found))[:4])})", False

    if has_l1_chart and not has_l2_model:
        return "l1_data_chart", "empirical chart terminology without theoretical model curves", False

    # Rule F: Core theoretical economics models & curves -> l2_core_model
    if has_l2_model:
        # Guard: if caption has strong empirical data series markers AND >=2 years and NO curve/equilibrium/model word
        strict_model_words = [
            "curve", "equilibrium", "shift", "elasticity", "surplus", "deadweight",
            "ceiling", "floor", "circular flow", "ppf", "production possibilities",
            "budget constraint", "indifference", "marginal", "monopoly", "oligopoly",
            "externality", "ad/as", "as/ad", "keynesian", "neoclassical", "phillips",
            "expenditure-output", "money market", "loanable", "tariff", "laffer",
            "tax incidence", "slope", "t-account", "balance sheet", "45-degree",
        ]
        if len(set(years_found)) >= 2 and not any(w in combined for w in strict_model_words):
            return "l1_data_chart", "historical series mentioning economic concept", False
        return "l2_core_model", "core theoretical economics model/diagram", False

    # Rule G: Remaining white-background graphics: check if graph/diagram/figure
    if any(w in combined for w in ["graph", "diagram", "axis", "axes", "horizontal", "vertical", "line", "point a", "point b"]):
        if len(set(years_found)) >= 2:
            return "l1_data_chart", "time-series graph with historical years", False
        return "l2_core_model", "white-bg schematic/graph diagram", False

    if white_frac >= 0.55 and uniq_colors < 260:
        return "l1_data_chart", "clean white-bg graphic/chart (default L1 pending review)", False

    return "photo", f"fallback raster image (white={white_frac:.2f}, colors={uniq_colors})", False


def extract_figures_from_md(md_path: Path) -> List[Dict[str, str]]:
    text = md_path.read_text(encoding="utf-8")
    out: List[Dict[str, str]] = []
    for match in FIGURE_RE.finditer(text):
        full = match.group(0)
        body = match.group(1)
        fid_m = FIG_ID_RE.search(full)
        src_m = IMG_SRC_RE.search(body)
        alt_m = IMG_ALT_RE.search(body)
        cap_m = CAPTION_RE.search(body)
        if not src_m:
            continue
        src = src_m.group(1)
        filename = Path(src).name
        out.append({
            "figure_id": fid_m.group(1) if fid_m else "",
            "src": src,
            "filename": filename,
            "stem": Path(filename).stem,
            "alt": strip_html(alt_m.group(1)) if alt_m else "",
            "caption_en": strip_html(cap_m.group(1)) if cap_m else "",
        })
    return out


def build_catalog() -> Dict[str, Any]:
    if not MANIFEST_PATH.exists():
        raise FileNotFoundError(f"Manifest not found: {MANIFEST_PATH}")

    manifest_raw = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    modules = manifest_raw["modules"] if isinstance(manifest_raw, dict) and "modules" in manifest_raw else manifest_raw

    existing_svgs = {p.stem for p in MEDIA_ZH_DIR.glob("*.svg")} if MEDIA_ZH_DIR.exists() else set()
    all_media_files = sorted(p.name for p in MEDIA_DIR.iterdir() if p.is_file()) if MEDIA_DIR.exists() else []

    figures_list: List[Dict[str, Any]] = []
    by_filename: Dict[str, Dict[str, Any]] = {}
    referenced_filenames = set()

    # Pass 1: Collect all raw figure occurrences across modules so duplicate images
    # (e.g., a Ch 04/Ch 20 figure previewed in Preface without caption) inherit the
    # richest caption & canonical category consistently.
    raw_occurrences: List[Tuple[Dict[str, Any], Dict[str, str]]] = []
    richest_by_file: Dict[str, Tuple[Dict[str, Any], Dict[str, str]]] = {}

    for mod in modules:
        src_rel = mod["source_path"]
        md_path = PROJECT_ROOT / src_rel
        if not md_path.exists():
            continue
        extracted = extract_figures_from_md(md_path)
        for fig in extracted:
            raw_occurrences.append((mod, fig))
            fn = fig["filename"]
            prev = richest_by_file.get(fn)
            if prev is None or len(fig["caption_en"]) > len(prev[1]["caption_en"]):
                richest_by_file[fn] = (mod, fig)

    # Compute canonical classification once per unique referenced media file
    canonical_by_file: Dict[str, Tuple[str, str, bool, Dict[str, Any]]] = {}
    for fn, (mod, fig) in richest_by_file.items():
        img_path = MEDIA_DIR / fn
        stats = analyze_image(img_path)
        cat, reason, verified = classify_figure(
            stem=fig["stem"],
            alt=fig["alt"],
            caption=fig["caption_en"],
            img_stats=stats,
            chapter_num=mod["chapter_num"],
            section_num=str(mod.get("section_num", "")),
        )
        canonical_by_file[fn] = (cat, reason, verified, stats)

    for mod, fig in raw_occurrences:
        mod_id = mod["module_id"]
        ch_num = mod["chapter_num"]
        sec_num = str(mod.get("section_num", ""))
        fn = fig["filename"]
        stem = fig["stem"]
        referenced_filenames.add(fn)
        cat, reason, verified, stats = canonical_by_file[fn]

        has_svg = stem in existing_svgs
        l2_status = (
            "generated" if has_svg
            else ("planned" if cat == "l2_core_model" else "n/a")
        )
        entry = {
            "figure_id": fig["figure_id"],
            "filename": fn,
            "stem": stem,
            "module_id": mod_id,
            "chapter_num": ch_num,
            "section_num": sec_num,
            "part": mod.get("part", ""),
            "category": cat,
            "classification_reason": reason,
            "visually_verified": verified,
            "l2_svg_path": f"media_zh/{stem}.svg" if (cat == "l2_core_model" or has_svg) else None,
            "l2_status": l2_status,
            "width": stats.get("width", 0),
            "height": stats.get("height", 0),
            "file_bytes": stats.get("file_bytes", 0),
            "white_frac": stats.get("white_frac", 0.0),
            "alt_en": fig["alt"],
            "caption_en": fig["caption_en"],
        }
        figures_list.append(entry)
        if fn not in by_filename:
            by_filename[fn] = entry

    # Also catalog unreferenced legacy/unused media files in media/
    unreferenced = [fn for fn in all_media_files if fn not in referenced_filenames]

    # Summaries
    cat_counts = Counter(f["category"] for f in figures_list)
    unique_cat_counts = Counter(v["category"] for v in by_filename.values())
    by_chapter: Dict[str, Dict[str, int]] = defaultdict(lambda: {"total": 0, "photo": 0, "l1_data_chart": 0, "l2_core_model": 0})
    for f in figures_list:
        ck = f"ch{f['chapter_num']:02d}" if f["chapter_num"] < 100 else f"app{f['chapter_num'] - 100}"
        by_chapter[ck]["total"] += 1
        by_chapter[ck][f["category"]] += 1

    catalog = {
        "schema_version": "1.0",
        "book": "OpenStax Principles of Economics 3e (Simplified Chinese Edition)",
        "summary": {
            "total_media_files_on_disk": len(all_media_files),
            "referenced_figure_occurrences": len(figures_list),
            "unique_referenced_media_files": len(by_filename),
            "unreferenced_media_files_on_disk": len(unreferenced),
            "by_category_occurrences": dict(cat_counts),
            "by_category_unique_files": dict(unique_cat_counts),
            "l2_svgs_generated": len(existing_svgs),
            "visually_verified_count": sum(1 for f in figures_list if f["visually_verified"]),
        },
        "by_chapter": dict(sorted(by_chapter.items())),
        "figures": figures_list,
        "unreferenced_media_files": unreferenced,
    }

    CATALOG_OUT.parent.mkdir(parents=True, exist_ok=True)
    CATALOG_OUT.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
    return catalog


if __name__ == "__main__":
    cat = build_catalog()
    s = cat["summary"]
    print("=== Media Catalog Generated ===")
    print(f"Total files in media/: {s['total_media_files_on_disk']}")
    print(f"Referenced occurrences: {s['referenced_figure_occurrences']} (unique files: {s['unique_referenced_media_files']})")
    print(f"Unreferenced files in media/: {s['unreferenced_media_files_on_disk']}")
    print(f"By category (occurrences): {s['by_category_occurrences']}")
    print(f"By category (unique):      {s['by_category_unique_files']}")
    print(f"L2 SVGs generated: {s['l2_svgs_generated']}")
    print(f"Visually verified: {s['visually_verified_count']}")
