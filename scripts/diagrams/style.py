# -*- coding: utf-8 -*-
"""
Publication-grade Academic Economics Vector SVG Diagram Library
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Produces crisp, lightweight, self-contained, responsive SVG diagrams with:
- High-contrast colorblind-safe OpenStax-inspired palette
- Native Simplified Chinese + academic math typography (subscripts, superscripts, italics)
- Clean light card canvas compatible with Web (light/dark themes), EPUB 3, and Headless Edge/Chrome PDF
- Unified support for Cartesian economics plots (Axes, multi-panel) and schematic flowcharts (FlowCanvas)
- Built-in XML validation and Headless Edge/Chrome 2x PNG preview rendering for visual QA
"""

from __future__ import annotations

import math
import os
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Tuple, Union
from xml.sax.saxutils import escape as xml_escape

# =============================================================================
# 1. Color Palette (Colorblind-Safe Academic Textbook Standard)
# =============================================================================

PALETTE: Dict[str, str] = {
    "navy": "#1B365D",          # Primary structural ink: axes, titles, borders, equilibria
    "navy_soft": "#2C4F7C",     # Secondary navy
    "blue": "#0072B2",          # Demand curves (D), consumer side, goods flow
    "blue_light": "#56A3D9",    # Original / baseline demand curve (D0)
    "blue_pale": "#E8F4FA",     # Soft panel / box fill (blue tint)
    "crimson": "#C0392B",       # Supply curves (S), producer side, money flow
    "crimson_light": "#E07A6E", # Original / baseline supply curve (S0)
    "crimson_pale": "#FDEDEC",  # Soft box fill (crimson tint)
    "amber": "#D97706",         # Highlights, tax wedge, shift arrows, deadweight loss
    "amber_pale": "#FEF3C7",    # Callout card background
    "teal": "#0F766E",          # Auxiliary curves (LR, MC, MR, labor market)
    "teal_pale": "#E6F4F1",     # Soft box fill (teal tint)
    "purple": "#6D28D9",        # Fourth distinct series / special curves
    "purple_pale": "#F3EEFF",
    "slate_dark": "#1E293B",    # Primary body text
    "slate": "#475569",         # Secondary text, tick labels, subtitles
    "slate_light": "#94A3B8",   # Minor grid / muted guides
    "guide": "#64748B",         # Dashed drop lines
    "grid": "#E2E8F0",          # Plot gridlines
    "border": "#CBD5E1",        # Outer frame / subtle dividers
    "bg_card": "#FFFFFF",       # Pure white card background (safe on dark/light web & print)
    "bg_plot": "#FAFBFD",       # Subtle cool-white plot interior
    "white": "#FFFFFF",
}

PRIMARY_NAVY = PALETTE["navy"]
DEMAND_BLUE = PALETTE["blue"]
DEMAND_BLUE_LIGHT = PALETTE["blue_light"]
SUPPLY_CRIMSON = PALETTE["crimson"]
SUPPLY_CRIMSON_LIGHT = PALETTE["crimson_light"]
HIGHLIGHT_AMBER = PALETTE["amber"]
ACCENT_TEAL = PALETTE["teal"]
ACCENT_PURPLE = PALETTE["purple"]
TEXT_DARK = PALETTE["slate_dark"]
TEXT_MUTED = PALETTE["slate"]
GRID_COLOR = PALETTE["grid"]
GUIDE_COLOR = PALETTE["guide"]

FONT_SANS = (
    "'Noto Sans SC', 'Microsoft YaHei', 'PingFang SC', "
    "'Source Han Sans SC', 'Hiragino Sans GB', 'SimHei', sans-serif"
)
FONT_MATH = (
    "'Cambria Math', 'STIX Two Text', 'Times New Roman', Georgia, serif"
)

# =============================================================================
# 2. Inline Rich Text Parser (*italic*, _{sub}, ^{sup}) -> SVG <tspan>
# =============================================================================

_TOKEN_RE = re.compile(
    r"(\*[^*]+\*|_\{[^}]+\}|\^\{[^}]+\}|_[A-Za-z0-9\u221e%]+|\^[A-Za-z0-9\+\-\u221e%]+)"
)


def _format_inline_spans(text: str, base_size: float) -> str:
    """
    Convert simple textbook markup into SVG <tspan> fragments:
      *P*       -> italic economic variable
      _{1}, _e  -> subscript
      ^{2}      -> superscript
    Uses dy shifts with immediate reset so it renders reliably across
    Chrome, Edge, Safari, Firefox, Inkscape, and EPUB 3 readers.
    """
    if not text:
        return ""
    parts = _TOKEN_RE.split(text)
    out: List[str] = []
    sub_dy = round(base_size * 0.24, 2)
    sup_dy = round(base_size * 0.32, 2)
    sub_size = round(base_size * 0.72, 2)

    for part in parts:
        if not part:
            continue
        if part.startswith("*") and part.endswith("*") and len(part) >= 2:
            inner = xml_escape(part[1:-1])
            out.append(
                f'<tspan font-family="{xml_escape(FONT_MATH, {chr(34): "&quot;"})}" font-style="italic">{inner}</tspan>'
            )
        elif part.startswith("_{") and part.endswith("}"):
            inner = xml_escape(part[2:-1])
            out.append(
                f'<tspan dy="{sub_dy}" font-size="{sub_size}">{inner}</tspan>'
                f'<tspan dy="{-sub_dy}" font-size="{base_size}">&#8203;</tspan>'
            )
        elif part.startswith("^{") and part.endswith("}"):
            inner = xml_escape(part[2:-1])
            out.append(
                f'<tspan dy="{-sup_dy}" font-size="{sub_size}">{inner}</tspan>'
                f'<tspan dy="{sup_dy}" font-size="{base_size}">&#8203;</tspan>'
            )
        elif part.startswith("_") and len(part) >= 2:
            inner = xml_escape(part[1:])
            out.append(
                f'<tspan dy="{sub_dy}" font-size="{sub_size}">{inner}</tspan>'
                f'<tspan dy="{-sub_dy}" font-size="{base_size}">&#8203;</tspan>'
            )
        elif part.startswith("^") and len(part) >= 2:
            inner = xml_escape(part[1:])
            out.append(
                f'<tspan dy="{-sup_dy}" font-size="{sub_size}">{inner}</tspan>'
                f'<tspan dy="{sup_dy}" font-size="{base_size}">&#8203;</tspan>'
            )
        else:
            out.append(xml_escape(part))
    return "".join(out)


def estimate_text_width(text: str, font_size: float) -> float:
    """Estimate rendered visual width (px) for CJK + Latin textbook labels."""
    clean = re.sub(r"[\*_\^\{\}]", "", text)
    width = 0.0
    for ch in clean:
        code = ord(ch)
        if code > 0x2E80:  # CJK ideographs & fullwidth punctuation
            width += font_size * 1.02
        elif ch in "ilIj1.,:;!|' ":
            width += font_size * 0.34
        elif ch in "MW@#%&":
            width += font_size * 0.85
        else:
            width += font_size * 0.58
    return width


def render_multiline_text(
    x: float,
    y: float,
    text: str,
    font_size: float = 13.0,
    color: str = TEXT_DARK,
    weight: str = "500",
    anchor: str = "start",
    valign: str = "middle",
    line_height: float = 1.32,
    halo: bool = False,
    halo_width: float = 4.0,
    halo_color: str = "#FFFFFF",
    rotate: Optional[float] = None,
    css_class: str = "",
) -> str:
    """Render single- or multi-line rich text with optional white halo."""
    lines = text.split("\n")
    lh = font_size * line_height
    n = len(lines)

    if valign == "top":
        start_y = y + font_size * 0.85
    elif valign == "bottom":
        start_y = y - (n - 1) * lh - font_size * 0.15
    else:  # middle
        start_y = y - ((n - 1) * lh) / 2.0 + font_size * 0.35

    base_attrs = [
        f'x="{x:.1f}"',
        f'y="{start_y:.1f}"',
        f'font-size="{font_size:.1f}"',
        f'font-weight="{weight}"',
        f'text-anchor="{anchor}"',
    ]
    if css_class:
        base_attrs.append(f'class="{css_class}"')
    if rotate is not None:
        base_attrs.append(f'transform="rotate({rotate:.1f} {x:.1f} {y:.1f})"')

    if n == 1:
        content = _format_inline_spans(lines[0], font_size)
    else:
        tspans: List[str] = []
        for idx, line in enumerate(lines):
            dy = 0.0 if idx == 0 else lh
            inner = _format_inline_spans(line, font_size)
            tspans.append(f'<tspan x="{x:.1f}" dy="{dy:.1f}">{inner}</tspan>')
        content = "".join(tspans)

    if halo:
        # Two-pass halo: stroke-only background layer first, then clean fill-only foreground.
        # Prevents adjacent <tspan> strokes (e.g. subscript _0) from erasing italic glyphs (like E_0).
        halo_attrs = base_attrs + [
            'fill="none"',
            f'stroke="{halo_color}"',
            f'stroke-width="{halo_width:.1f}"',
            'stroke-linejoin="round"',
            'aria-hidden="true"',
        ]
        fill_attrs = base_attrs + [f'fill="{color}"']
        return (
            f'<text {" ".join(halo_attrs)}>{content}</text>\n'
            f'<text {" ".join(fill_attrs)}>{content}</text>'
        )

    attrs = base_attrs + [f'fill="{color}"']
    return f'<text {" ".join(attrs)}>{content}</text>'


# =============================================================================
# 3. Geometry & Smooth Curve Helpers
# =============================================================================

def catmull_rom_svg_path(pts: Sequence[Tuple[float, float]], tension: float = 0.5) -> str:
    """Convert pixel points [(x, y), ...] into a smooth cubic Bezier SVG path."""
    if len(pts) < 2:
        return ""
    if len(pts) == 2:
        return f"M {pts[0][0]:.2f},{pts[0][1]:.2f} L {pts[1][0]:.2f},{pts[1][1]:.2f}"

    cmds = [f"M {pts[0][0]:.2f},{pts[0][1]:.2f}"]
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[i + 2] if i + 2 < n else pts[i + 1]

        c1x = p1[0] + (p2[0] - p0[0]) / 6.0 * (tension * 2.0)
        c1y = p1[1] + (p2[1] - p0[1]) / 6.0 * (tension * 2.0)
        c2x = p2[0] - (p3[0] - p1[0]) / 6.0 * (tension * 2.0)
        c2y = p2[1] - (p3[1] - p1[1]) / 6.0 * (tension * 2.0)
        cmds.append(
            f"C {c1x:.2f},{c1y:.2f} {c2x:.2f},{c2y:.2f} {p2[0]:.2f},{p2[1]:.2f}"
        )
    return " ".join(cmds)


def polyline_svg_path(pts: Sequence[Tuple[float, float]], close: bool = False) -> str:
    if not pts:
        return ""
    parts = [f"M {pts[0][0]:.2f},{pts[0][1]:.2f}"]
    for x, y in pts[1:]:
        parts.append(f"L {x:.2f},{y:.2f}")
    if close:
        parts.append("Z")
    return " ".join(parts)


# =============================================================================
# 4. EconCanvas: Top-Level SVG Container with Z-Ordered Layers
# =============================================================================

class EconCanvas:
    """
    Publication-grade responsive SVG canvas with strict Z-ordering:
      bg -> grid -> fills -> guides -> curves -> markers -> flow -> annotations -> ui
    """

    LAYERS = (
        "bg",
        "grid",
        "fills",
        "guides",
        "curves",
        "markers",
        "flow",
        "annotations",
        "ui",
    )

    def __init__(
        self,
        width: int = 760,
        height: int = 520,
        title: str = "",
        subtitle: str = "",
        footer: str = "",
        card_border: bool = True,
        bg_color: str = PALETTE["bg_card"],
    ) -> None:
        self.width = width
        self.height = height
        self.title = title
        self.subtitle = subtitle
        self.footer = footer
        self.card_border = card_border
        self.bg_color = bg_color
        self._layers: Dict[str, List[str]] = {k: [] for k in self.LAYERS}
        self._extra_defs: List[str] = []
        self._marker_colors: Dict[str, str] = {
            "navy": PRIMARY_NAVY,
            "blue": DEMAND_BLUE,
            "blue-light": DEMAND_BLUE_LIGHT,
            "crimson": SUPPLY_CRIMSON,
            "crimson-light": SUPPLY_CRIMSON_LIGHT,
            "amber": HIGHLIGHT_AMBER,
            "teal": ACCENT_TEAL,
            "purple": ACCENT_PURPLE,
            "dark": TEXT_DARK,
            "muted": TEXT_MUTED,
        }
        self._clip_counter = 0

        self._init_chrome()

    def _init_chrome(self) -> None:
        self._extra_defs.append(
            f'<clipPath id="card-clip">'
            f'<rect x="1" y="1" width="{self.width - 2}" height="{self.height - 2}" rx="10" ry="10"/>'
            f'</clipPath>'
        )
        # Card background (always opaque light background so it looks crisp in dark mode too)
        stroke_attr = f'stroke="{PALETTE["border"]}" stroke-width="1.2"' if self.card_border else 'stroke="none"'
        self.add(
            "bg",
            f'<rect x="1" y="1" width="{self.width - 2}" height="{self.height - 2}" '
            f'rx="10" ry="10" fill="{self.bg_color}" {stroke_attr}/>',
        )
        # Smooth clipped top academic accent bar
        self.add(
            "bg",
            f'<rect x="1" y="1" width="{self.width - 2}" height="5" '
            f'fill="{PRIMARY_NAVY}" opacity="0.92" clip-path="url(#card-clip)"/>',
        )
        if self.title:
            self.add(
                "ui",
                render_multiline_text(
                    self.width / 2.0,
                    29.0,
                    self.title,
                    font_size=17.0,
                    color=PRIMARY_NAVY,
                    weight="700",
                    anchor="middle",
                    valign="middle",
                ),
            )
        if self.subtitle:
            self.add(
                "ui",
                render_multiline_text(
                    self.width / 2.0,
                    51.0,
                    self.subtitle,
                    font_size=12.5,
                    color=TEXT_MUTED,
                    weight="400",
                    anchor="middle",
                    valign="middle",
                ),
            )
        if self.footer:
            self.add(
                "ui",
                render_multiline_text(
                    self.width - 18.0,
                    self.height - 12.0,
                    self.footer,
                    font_size=10.5,
                    color=PALETTE["slate_light"],
                    weight="400",
                    anchor="end",
                    valign="middle",
                ),
            )

    def add(self, layer: str, element: str) -> None:
        if layer not in self._layers:
            raise ValueError(f"Unknown SVG layer: {layer}")
        self._layers[layer].append(element)

    def register_arrow_color(self, key: str, hex_color: str) -> str:
        self._marker_colors[key] = hex_color
        return key

    def add_clip_rect(self, x: float, y: float, w: float, h: float) -> str:
        self._clip_counter += 1
        cid = f"clip-plot-{self._clip_counter}"
        self._extra_defs.append(
            f'<clipPath id="{cid}">'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/>'
            f'</clipPath>'
        )
        return cid

    def _build_defs(self) -> str:
        defs: List[str] = []
        # Arrowhead markers (both end and start, crisp filled triangles)
        for name, color in self._marker_colors.items():
            defs.append(
                f'<marker id="arrow-{name}" viewBox="0 0 10 10" refX="8.2" refY="5" '
                f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M 0.8 1.4 L 9.2 5 L 0.8 8.6 L 2.5 5 Z" fill="{color}"/>'
                f'</marker>'
            )
            defs.append(
                f'<marker id="arrow-sm-{name}" viewBox="0 0 10 10" refX="8.2" refY="5" '
                f'markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">'
                f'<path d="M 0.8 1.5 L 9.0 5 L 0.8 8.5 L 2.5 5 Z" fill="{color}"/>'
                f'</marker>'
            )
            defs.append(
                f'<marker id="arrow-lg-{name}" viewBox="0 0 12 12" refX="9.8" refY="6" '
                f'markerWidth="9" markerHeight="9" orient="auto-start-reverse">'
                f'<path d="M 1.0 1.6 L 10.8 6 L 1.0 10.4 L 3.2 6 Z" fill="{color}"/>'
                f'</marker>'
            )

        # Diagonal hatch patterns for colorblind & B/W print differentiation
        hatch_specs = [
            ("hatch-blue", DEMAND_BLUE, 45, 0.24),
            ("hatch-crimson", SUPPLY_CRIMSON, -45, 0.24),
            ("hatch-amber", HIGHLIGHT_AMBER, 45, 0.28),
            ("hatch-teal", ACCENT_TEAL, -45, 0.24),
            ("hatch-navy", PRIMARY_NAVY, 45, 0.18),
        ]
        for hid, hcolor, angle, opacity in hatch_specs:
            defs.append(
                f'<pattern id="{hid}" width="8" height="8" '
                f'patternUnits="userSpaceOnUse" patternTransform="rotate({angle})">'
                f'<rect width="8" height="8" fill="{hcolor}" fill-opacity="{opacity * 0.48:.2f}"/>'
                f'<line x1="0" y1="0" x2="0" y2="8" stroke="{hcolor}" '
                f'stroke-width="1.8" stroke-opacity="{opacity:.2f}"/>'
                f'</pattern>'
            )

        # Soft drop shadow for callout cards and flowchart boxes
        defs.append(
            '<filter id="soft-shadow" x="-10%" y="-10%" width="125%" height="130%">'
            '<feDropShadow dx="0" dy="2" stdDeviation="2.8" flood-color="#0F172A" flood-opacity="0.09"/>'
            '</filter>'
        )
        defs.extend(self._extra_defs)
        return "<defs>\n" + "\n".join(defs) + "\n</defs>"

    def add_axes(
        self,
        x_px: float,
        y_px: float,
        w_px: float,
        h_px: float,
        xlim: Tuple[float, float],
        ylim: Tuple[float, float],
        xlabel: str = "数量（*Q*）",
        ylabel: str = "价格（*P*）",
        panel_title: str = "",
        bg_plot: bool = True,
        panel_title_offset_y: float = -22.0,
    ) -> "Axes":
        return Axes(
            canvas=self,
            x_px=x_px,
            y_px=y_px,
            w_px=w_px,
            h_px=h_px,
            xlim=xlim,
            ylim=ylim,
            xlabel=xlabel,
            ylabel=ylabel,
            panel_title=panel_title,
            bg_plot=bg_plot,
            panel_title_offset_y=panel_title_offset_y,
        )

    def add_panel_grid(
        self,
        rows: int,
        cols: int,
        margin_left: float = 82.0,
        margin_right: float = 42.0,
        margin_top: float = 108.0,
        margin_bottom: float = 64.0,
        h_gap: float = 84.0,
        v_gap: float = 84.0,
    ) -> List[Tuple[float, float, float, float]]:
        """Compute clean (x_px, y_px, w_px, h_px) boxes for multi-panel plots."""
        avail_w = self.width - margin_left - margin_right - h_gap * (cols - 1)
        avail_h = self.height - margin_top - margin_bottom - v_gap * (rows - 1)
        pw = avail_w / cols
        ph = avail_h / rows
        boxes: List[Tuple[float, float, float, float]] = []
        for r in range(rows):
            for c in range(cols):
                bx = margin_left + c * (pw + h_gap)
                by = margin_top + r * (ph + v_gap)
                boxes.append((bx, by, pw, ph))
        return boxes

    def add_badge(
        self,
        x: float,
        y: float,
        text: str,
        bg: str = PALETTE["blue_pale"],
        border: str = DEMAND_BLUE,
        color: str = DEMAND_BLUE,
        font_size: float = 11.5,
        pad_x: float = 10.0,
        pad_y: float = 5.0,
        anchor: str = "center",
    ) -> None:
        lines = text.split("\n")
        max_w = max(estimate_text_width(ln, font_size) for ln in lines)
        bw = max_w + pad_x * 2
        lh = font_size * 1.32
        bh = len(lines) * lh + pad_y * 2 - (lh - font_size) * 0.3
        if anchor == "left":
            bx = x
        elif anchor == "right":
            bx = x - bw
        else:
            bx = x - bw / 2.0
        by = y - bh / 2.0
        self.add(
            "annotations",
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" '
            f'rx="{min(bh / 2.0, 11.0):.1f}" ry="{min(bh / 2.0, 11.0):.1f}" '
            f'fill="{bg}" stroke="{border}" stroke-width="1.2"/>',
        )
        self.add(
            "annotations",
            render_multiline_text(
                bx + bw / 2.0, by + bh / 2.0, text,
                font_size=font_size,
                color=color,
                weight="600",
                anchor="middle",
                valign="middle",
            ),
        )

    def add_text(
        self,
        x: float,
        y: float,
        text: str,
        font_size: float = 13.0,
        color: str = TEXT_DARK,
        weight: str = "500",
        anchor: str = "start",
        valign: str = "middle",
        halo: bool = False,
        rotate: Optional[float] = None,
        layer: str = "annotations",
    ) -> None:
        self.add(
            layer,
            render_multiline_text(
                x, y, text,
                font_size=font_size,
                color=color,
                weight=weight,
                anchor=anchor,
                valign=valign,
                halo=halo,
                rotate=rotate,
            ),
        )

    def add_callout(
        self,
        x: float,
        y: float,
        text: str,
        target: Optional[Tuple[float, float]] = None,
        bg: str = PALETTE["amber_pale"],
        border: str = HIGHLIGHT_AMBER,
        text_color: str = TEXT_DARK,
        font_size: float = 12.0,
        pad_x: float = 10.0,
        pad_y: float = 7.0,
        anchor: str = "center",  # "center", "left", "right"
        arrow_color_key: str = "amber",
        width_override: Optional[float] = None,
        curve_ctrl: Optional[Tuple[float, float]] = None,
    ) -> Tuple[float, float, float, float]:
        """Draw a styled annotation callout card with optional leader arrow."""
        lines = text.split("\n")
        max_w = max(estimate_text_width(ln, font_size) for ln in lines)
        box_w = width_override if width_override is not None else (max_w + pad_x * 2)
        line_h = font_size * 1.35
        box_h = len(lines) * line_h + pad_y * 2 - (line_h - font_size) * 0.3

        if anchor == "left":
            bx = x
        elif anchor == "right":
            bx = x - box_w
        else:
            bx = x - box_w / 2.0
        by = y - box_h / 2.0
        cx = bx + box_w / 2.0
        cy = by + box_h / 2.0

        # Leader arrow from nearest edge of box to target
        if target is not None:
            tx, ty = target
            # Compute exit point on box boundary toward target
            dx = tx - cx
            dy = ty - cy
            if abs(dx) > 1e-6 or abs(dy) > 1e-6:
                scale_x = (box_w / 2.0) / abs(dx) if abs(dx) > 1e-6 else 1e9
                scale_y = (box_h / 2.0) / abs(dy) if abs(dy) > 1e-6 else 1e9
                s = min(scale_x, scale_y)
                sx = cx + dx * s
                sy = cy + dy * s
                if curve_ctrl is not None:
                    d = f"M {sx:.1f},{sy:.1f} Q {curve_ctrl[0]:.1f},{curve_ctrl[1]:.1f} {tx:.1f},{ty:.1f}"
                else:
                    d = f"M {sx:.1f},{sy:.1f} L {tx:.1f},{ty:.1f}"
                self.add(
                    "annotations",
                    f'<path d="{d}" fill="none" stroke="{border}" stroke-width="1.6" '
                    f'marker-end="url(#arrow-sm-{arrow_color_key})"/>',
                )

        self.add(
            "annotations",
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{box_w:.1f}" height="{box_h:.1f}" '
            f'rx="6" ry="6" fill="{bg}" stroke="{border}" stroke-width="1.3" filter="url(#soft-shadow)"/>',
        )
        self.add(
            "annotations",
            render_multiline_text(
                cx, cy, text,
                font_size=font_size,
                color=text_color,
                weight="500",
                anchor="middle",
                valign="middle",
                line_height=1.35,
            ),
        )
        return (bx, by, box_w, box_h)

    def add_legend(
        self,
        x: float,
        y: float,
        items: Sequence[Dict[str, str]],
        anchor: str = "left",  # "left", "right", "center"
        font_size: float = 12.0,
        cols: int = 1,
        bg: str = "#FFFFFF",
        border: str = PALETTE["border"],
    ) -> None:
        """
        Draw a clean legend box.
        Each item dict supports:
          - label: str
          - kind: "line" | "dashed" | "box" | "hatch" | "dot"
          - color: hex color
          - hatch_id: e.g. "hatch-blue" (for kind="hatch")
        """
        row_h = 22.0
        swatch_w = 22.0
        gap = 8.0
        col_gap = 18.0
        pad_x = 12.0
        pad_y = 8.0

        n_items = len(items)
        n_rows = math.ceil(n_items / cols)
        col_widths = [0.0] * cols
        for idx, item in enumerate(items):
            c = idx % cols
            w = swatch_w + gap + estimate_text_width(item["label"], font_size)
            col_widths[c] = max(col_widths[c], w)

        total_w = sum(col_widths) + col_gap * (cols - 1) + pad_x * 2
        total_h = n_rows * row_h + pad_y * 2 - 4.0

        if anchor == "right":
            bx = x - total_w
        elif anchor == "center":
            bx = x - total_w / 2.0
        else:
            bx = x
        by = y

        self.add(
            "ui",
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{total_w:.1f}" height="{total_h:.1f}" '
            f'rx="6" ry="6" fill="{bg}" fill-opacity="0.96" stroke="{border}" stroke-width="1.1"/>',
        )

        for idx, item in enumerate(items):
            r = idx // cols
            c = idx % cols
            ix = bx + pad_x + sum(col_widths[:c]) + c * col_gap
            iy = by + pad_y + r * row_h + row_h * 0.42
            kind = item.get("kind", "line")
            color = item.get("color", PRIMARY_NAVY)

            if kind == "line":
                self.add(
                    "ui",
                    f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{ix + swatch_w:.1f}" y2="{iy:.1f}" '
                    f'stroke="{color}" stroke-width="2.8" stroke-linecap="round"/>',
                )
            elif kind == "dashed":
                self.add(
                    "ui",
                    f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{ix + swatch_w:.1f}" y2="{iy:.1f}" '
                    f'stroke="{color}" stroke-width="2.4" stroke-dasharray="5,3.5" stroke-linecap="round"/>',
                )
            elif kind == "box":
                opacity = item.get("opacity", "0.26")
                self.add(
                    "ui",
                    f'<rect x="{ix + 2:.1f}" y="{iy - 6.5:.1f}" width="{swatch_w - 4:.1f}" height="13" '
                    f'rx="2" fill="{color}" fill-opacity="{opacity}" stroke="{color}" stroke-width="1.2"/>',
                )
            elif kind == "hatch":
                hid = item.get("hatch_id", "hatch-blue")
                self.add(
                    "ui",
                    f'<rect x="{ix + 2:.1f}" y="{iy - 6.5:.1f}" width="{swatch_w - 4:.1f}" height="13" '
                    f'rx="2" fill="url(#{hid})" stroke="{color}" stroke-width="1.2"/>',
                )
            elif kind == "dot":
                self.add(
                    "ui",
                    f'<circle cx="{ix + swatch_w / 2:.1f}" cy="{iy:.1f}" r="4.5" '
                    f'fill="{color}" stroke="#FFFFFF" stroke-width="1.5"/>',
                )

            self.add(
                "ui",
                render_multiline_text(
                    ix + swatch_w + gap, iy, item["label"],
                    font_size=font_size,
                    color=TEXT_DARK,
                    weight="500",
                    anchor="start",
                    valign="middle",
                ),
            )

    # -------------------------------------------------------------------------
    # Schematic / Flowchart Primitives (e.g., Circular Flow Diagram)
    # -------------------------------------------------------------------------

    def add_flow_box(
        self,
        cx: float,
        cy: float,
        w: float,
        h: float,
        title: str,
        subtitle: str = "",
        fill: str = "#FFFFFF",
        stroke: str = PRIMARY_NAVY,
        header_fill: Optional[str] = None,
        title_color: Optional[str] = None,
        title_size: float = 15.0,
        subtitle_size: float = 11.5,
        rx: float = 10.0,
    ) -> None:
        x = cx - w / 2.0
        y = cy - h / 2.0
        self.add(
            "flow",
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{rx:.1f}" ry="{rx:.1f}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="2.0" filter="url(#soft-shadow)"/>',
        )
        if header_fill:
            hh = min(32.0, h * 0.44)
            self.add(
                "flow",
                f'<path d="M {x + rx:.1f},{y:.1f} L {x + w - rx:.1f},{y:.1f} '
                f'Q {x + w:.1f},{y:.1f} {x + w:.1f},{y + rx:.1f} '
                f'L {x + w:.1f},{y + hh:.1f} L {x:.1f},{y + hh:.1f} '
                f'L {x:.1f},{y + rx:.1f} Q {x:.1f},{y:.1f} {x + rx:.1f},{y:.1f} Z" '
                f'fill="{header_fill}"/>',
            )
            self.add(
                "flow",
                render_multiline_text(
                    cx, y + hh / 2.0, title,
                    font_size=title_size,
                    color=title_color or "#FFFFFF",
                    weight="700",
                    anchor="middle",
                    valign="middle",
                ),
            )
            if subtitle:
                self.add(
                    "flow",
                    render_multiline_text(
                        cx, y + hh + (h - hh) / 2.0, subtitle,
                        font_size=subtitle_size,
                        color=TEXT_DARK,
                        weight="500",
                        anchor="middle",
                        valign="middle",
                    ),
                )
        else:
            if subtitle:
                self.add(
                    "flow",
                    render_multiline_text(
                        cx, cy - h * 0.16, title,
                        font_size=title_size,
                        color=title_color or stroke,
                        weight="700",
                        anchor="middle",
                        valign="middle",
                    ),
                )
                self.add(
                    "flow",
                    render_multiline_text(
                        cx, cy + h * 0.20, subtitle,
                        font_size=subtitle_size,
                        color=TEXT_MUTED,
                        weight="500",
                        anchor="middle",
                        valign="middle",
                    ),
                )
            else:
                self.add(
                    "flow",
                    render_multiline_text(
                        cx, cy, title,
                        font_size=title_size,
                        color=title_color or stroke,
                        weight="700",
                        anchor="middle",
                        valign="middle",
                    ),
                )

    def add_curved_flow(
        self,
        p1: Tuple[float, float],
        ctrl: Tuple[float, float],
        p2: Tuple[float, float],
        color: str = DEMAND_BLUE,
        arrow_key: str = "blue",
        width: float = 3.0,
        dash: Optional[str] = None,
        label: str = "",
        label_pos: Optional[Tuple[float, float]] = None,
        label_bg: str = "#FFFFFF",
        label_size: float = 12.0,
    ) -> None:
        dash_attr = f'stroke-dasharray="{dash}"' if dash else ""
        self.add(
            "flow",
            f'<path d="M {p1[0]:.1f},{p1[1]:.1f} Q {ctrl[0]:.1f},{ctrl[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="{width:.1f}" {dash_attr} '
            f'stroke-linecap="round" marker-end="url(#arrow-lg-{arrow_key})"/>',
        )
        if label:
            if label_pos is None:
                # Quadratic Bezier midpoint at t=0.5
                lx = 0.25 * p1[0] + 0.5 * ctrl[0] + 0.25 * p2[0]
                ly = 0.25 * p1[1] + 0.5 * ctrl[1] + 0.25 * p2[1]
            else:
                lx, ly = label_pos
            lines = label.split("\n")
            max_w = max(estimate_text_width(ln, label_size) for ln in lines)
            pw = max_w + 16.0
            ph = len(lines) * label_size * 1.32 + 8.0
            self.add(
                "annotations",
                f'<rect x="{lx - pw / 2:.1f}" y="{ly - ph / 2:.1f}" width="{pw:.1f}" height="{ph:.1f}" '
                f'rx="11" ry="11" fill="{label_bg}" stroke="{color}" stroke-width="1.3"/>',
            )
            self.add(
                "annotations",
                render_multiline_text(
                    lx, ly, label,
                    font_size=label_size,
                    color=color,
                    weight="600",
                    anchor="middle",
                    valign="middle",
                ),
            )

    def to_svg(self) -> str:
        style_block = (
            "<style>\n"
            f"  text {{ font-family: {FONT_SANS}; user-select: none; }}\n"
            "</style>"
        )
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
            f'width="{self.width}" height="{self.height}" role="img" '
            f'aria-label="{xml_escape(self.title or "经济学示意图", {chr(34): "&quot;"})}">',
            style_block,
            self._build_defs(),
        ]
        for layer in self.LAYERS:
            if self._layers[layer]:
                parts.append(f'<g id="layer-{layer}">')
                parts.extend(self._layers[layer])
                parts.append("</g>")
        parts.append("</svg>")
        return "\n".join(parts) + "\n"

    def save(self, path: Union[str, Path]) -> Path:
        svg_str = self.to_svg()
        # Strict XML well-formedness check before writing
        ET.fromstring(svg_str.encode("utf-8"))
        out_path = Path(path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(svg_str, encoding="utf-8")
        return out_path


# =============================================================================
# 5. Axes: Cartesian Economics Diagram Plotting System
# =============================================================================

class Axes:
    def __init__(
        self,
        canvas: EconCanvas,
        x_px: float,
        y_px: float,
        w_px: float,
        h_px: float,
        xlim: Tuple[float, float],
        ylim: Tuple[float, float],
        xlabel: str = "数量 (*Q*)",
        ylabel: str = "价格 (*P*)",
        panel_title: str = "",
        bg_plot: bool = True,
        panel_title_offset_y: float = -22.0,
    ) -> None:
        self.canvas = canvas
        self.x0 = x_px
        self.y0 = y_px  # Top edge of plot box in SVG pixel space
        self.w = w_px
        self.h = h_px
        self.xlim = xlim
        self.ylim = ylim
        self.xlabel = xlabel
        self.ylabel = ylabel
        self.panel_title = panel_title
        self.clip_id = canvas.add_clip_rect(x_px, y_px, w_px, h_px)

        if bg_plot:
            canvas.add(
                "bg",
                f'<rect x="{x_px:.1f}" y="{y_px:.1f}" width="{w_px:.1f}" height="{h_px:.1f}" '
                f'fill="{PALETTE["bg_plot"]}"/>',
            )
        if panel_title:
            canvas.add(
                "ui",
                render_multiline_text(
                    x_px + w_px / 2.0,
                    y_px + panel_title_offset_y,
                    panel_title,
                    font_size=14.0,
                    color=PRIMARY_NAVY,
                    weight="700",
                    anchor="middle",
                    valign="middle",
                ),
            )

    def tx(self, x: float) -> float:
        xmin, xmax = self.xlim
        return self.x0 + (x - xmin) / (xmax - xmin) * self.w

    def ty(self, y: float) -> float:
        ymin, ymax = self.ylim
        return self.y0 + self.h - (y - ymin) / (ymax - ymin) * self.h

    def pt(self, x: float, y: float) -> Tuple[float, float]:
        return (self.tx(x), self.ty(y))

    def draw_axes(
        self,
        x_ticks: Optional[Sequence[float]] = None,
        y_ticks: Optional[Sequence[float]] = None,
        x_tick_labels: Optional[Dict[float, str]] = None,
        y_tick_labels: Optional[Dict[float, str]] = None,
        x_fmt: Optional[Callable[[float], str]] = None,
        y_fmt: Optional[Callable[[float], str]] = None,
        grid: bool = True,
        arrows: bool = True,
        origin_label: Optional[str] = "0",
        xlabel_pos: str = "bottom",   # "bottom" (centered below X) or "right" (end of X axis)
        ylabel_pos: str = "top",      # "top" (horizontal above Y arrow) or "left" (rotated left)
        tick_font_size: float = 11.5,
        label_font_size: float = 13.0,
        xlabel_offset_y: float = 38.0,
        ylabel_offset_x: float = -46.0,
    ) -> None:
        c = self.canvas
        left, top = self.x0, self.y0
        right, bottom = self.x0 + self.w, self.y0 + self.h

        # Gridlines & ticks
        if x_ticks:
            for xv in x_ticks:
                px = self.tx(xv)
                if grid and xv > self.xlim[0]:
                    c.add(
                        "grid",
                        f'<line x1="{px:.1f}" y1="{top:.1f}" x2="{px:.1f}" y2="{bottom:.1f}" '
                        f'stroke="{GRID_COLOR}" stroke-width="1.0"/>',
                    )
                c.add(
                    "grid",
                    f'<line x1="{px:.1f}" y1="{bottom:.1f}" x2="{px:.1f}" y2="{bottom + 5:.1f}" '
                    f'stroke="{PRIMARY_NAVY}" stroke-width="1.2"/>',
                )
                lbl = (
                    x_tick_labels[xv]
                    if (x_tick_labels and xv in x_tick_labels)
                    else (x_fmt(xv) if x_fmt else (f"{xv:g}"))
                )
                if lbl != "":
                    c.add(
                        "ui",
                        render_multiline_text(
                            px, bottom + 17.0, lbl,
                            font_size=tick_font_size,
                            color=TEXT_MUTED,
                            weight="500",
                            anchor="middle",
                            valign="middle",
                        ),
                    )

        if y_ticks:
            for yv in y_ticks:
                py = self.ty(yv)
                if grid and yv > self.ylim[0]:
                    c.add(
                        "grid",
                        f'<line x1="{left:.1f}" y1="{py:.1f}" x2="{right:.1f}" y2="{py:.1f}" '
                        f'stroke="{GRID_COLOR}" stroke-width="1.0"/>',
                    )
                c.add(
                    "grid",
                    f'<line x1="{left - 5:.1f}" y1="{py:.1f}" x2="{left:.1f}" y2="{py:.1f}" '
                    f'stroke="{PRIMARY_NAVY}" stroke-width="1.2"/>',
                )
                lbl = (
                    y_tick_labels[yv]
                    if (y_tick_labels and yv in y_tick_labels)
                    else (y_fmt(yv) if y_fmt else (f"{yv:g}"))
                )
                if lbl != "":
                    c.add(
                        "ui",
                        render_multiline_text(
                            left - 10.0, py, lbl,
                            font_size=tick_font_size,
                            color=TEXT_MUTED,
                            weight="500",
                            anchor="end",
                            valign="middle",
                        ),
                    )

        # Origin label (only if not already drawn by ticks)
        if origin_label is not None:
            has_x0 = x_ticks and any(abs(v - self.xlim[0]) < 1e-9 for v in x_ticks)
            has_y0 = y_ticks and any(abs(v - self.ylim[0]) < 1e-9 for v in y_ticks)
            if not (has_x0 or has_y0):
                c.add(
                    "ui",
                    render_multiline_text(
                        left - 10.0, bottom + 14.0, origin_label,
                        font_size=tick_font_size,
                        color=TEXT_MUTED,
                        weight="500",
                        anchor="end",
                        valign="middle",
                    ),
                )

        # Primary X & Y axes with crisp arrows
        arrow_attr = 'marker-end="url(#arrow-navy)"' if arrows else ""
        overshoot = 10.0 if arrows else 0.0
        # Y axis
        c.add(
            "ui",
            f'<line x1="{left:.1f}" y1="{bottom:.1f}" x2="{left:.1f}" y2="{top - overshoot:.1f}" '
            f'stroke="{PRIMARY_NAVY}" stroke-width="2.0" stroke-linecap="square" {arrow_attr}/>',
        )
        # X axis
        c.add(
            "ui",
            f'<line x1="{left:.1f}" y1="{bottom:.1f}" x2="{right + overshoot:.1f}" y2="{bottom:.1f}" '
            f'stroke="{PRIMARY_NAVY}" stroke-width="2.0" stroke-linecap="square" {arrow_attr}/>',
        )

        # Axis Titles
        if self.xlabel:
            if xlabel_pos == "right":
                c.add(
                    "ui",
                    render_multiline_text(
                        right + overshoot + 8.0, bottom, self.xlabel,
                        font_size=label_font_size,
                        color=PRIMARY_NAVY,
                        weight="700",
                        anchor="start",
                        valign="middle",
                    ),
                )
            else:
                c.add(
                    "ui",
                    render_multiline_text(
                        left + self.w / 2.0, bottom + xlabel_offset_y, self.xlabel,
                        font_size=label_font_size,
                        color=PRIMARY_NAVY,
                        weight="700",
                        anchor="middle",
                        valign="middle",
                    ),
                )

        if self.ylabel:
            if ylabel_pos == "top":
                c.add(
                    "ui",
                    render_multiline_text(
                        left, top - overshoot - 13.0, self.ylabel,
                        font_size=label_font_size,
                        color=PRIMARY_NAVY,
                        weight="700",
                        anchor="middle",
                        valign="middle",
                    ),
                )
            elif ylabel_pos == "top-left":
                c.add(
                    "ui",
                    render_multiline_text(
                        left - 8.0, top - overshoot - 12.0, self.ylabel,
                        font_size=label_font_size,
                        color=PRIMARY_NAVY,
                        weight="700",
                        anchor="start",
                        valign="middle",
                    ),
                )
            else:  # rotated left
                c.add(
                    "ui",
                    render_multiline_text(
                        left + ylabel_offset_x, top + self.h / 2.0, self.ylabel,
                        font_size=label_font_size,
                        color=PRIMARY_NAVY,
                        weight="700",
                        anchor="middle",
                        valign="middle",
                        rotate=-90.0,
                    ),
                )

    def plot_curve(
        self,
        xs: Sequence[float],
        ys: Sequence[float],
        color: str = DEMAND_BLUE,
        width: float = 2.8,
        dash: Optional[str] = None,
        smooth: bool = False,
        clip: bool = True,
        label: Optional[str] = None,
        label_at: Union[str, int] = "end",  # "end", "start", or index
        label_offset: Tuple[float, float] = (8.0, 0.0),
        label_anchor: str = "start",
        label_size: float = 13.5,
        label_color: Optional[str] = None,
        opacity: float = 1.0,
    ) -> None:
        pts = [self.pt(x, y) for x, y in zip(xs, ys)]
        d = catmull_rom_svg_path(pts) if smooth else polyline_svg_path(pts)
        dash_attr = f'stroke-dasharray="{dash}"' if dash else ""
        clip_attr = f'clip-path="url(#{self.clip_id})"' if clip else ""
        self.canvas.add(
            "curves",
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width:.1f}" '
            f'stroke-opacity="{opacity:.2f}" stroke-linecap="round" stroke-linejoin="round" '
            f'{dash_attr} {clip_attr}/>',
        )
        if label:
            if label_at == "end":
                lx, ly = pts[-1]
            elif label_at == "start":
                lx, ly = pts[0]
            else:
                lx, ly = pts[int(label_at)]
            self.canvas.add(
                "annotations",
                render_multiline_text(
                    lx + label_offset[0],
                    ly + label_offset[1],
                    label,
                    font_size=label_size,
                    color=label_color or color,
                    weight="700",
                    anchor=label_anchor,
                    valign="middle",
                    halo=True,
                ),
            )

    def plot_function(
        self,
        fn: Callable[[float], float],
        x_min: float,
        x_max: float,
        n: int = 120,
        **kwargs,
    ) -> None:
        xs: List[float] = []
        ys: List[float] = []
        for i in range(n + 1):
            x = x_min + (x_max - x_min) * (i / n)
            y = fn(x)
            xs.append(x)
            ys.append(y)
        self.plot_curve(xs, ys, smooth=False, **kwargs)

    def plot_hline(
        self,
        y: float,
        x_min: Optional[float] = None,
        x_max: Optional[float] = None,
        **kwargs,
    ) -> None:
        xa = self.xlim[0] if x_min is None else x_min
        xb = self.xlim[1] if x_max is None else x_max
        self.plot_curve([xa, xb], [y, y], **kwargs)

    def plot_vline(
        self,
        x: float,
        y_min: Optional[float] = None,
        y_max: Optional[float] = None,
        **kwargs,
    ) -> None:
        ya = self.ylim[0] if y_min is None else y_min
        yb = self.ylim[1] if y_max is None else y_max
        self.plot_curve([x, x], [ya, yb], **kwargs)

    def shade_polygon(
        self,
        pts_data: Sequence[Tuple[float, float]],
        color: str = DEMAND_BLUE,
        opacity: float = 0.18,
        hatch_id: Optional[str] = None,
        stroke: Optional[str] = None,
        stroke_width: float = 1.2,
        label: Optional[str] = None,
        label_pos: Optional[Tuple[float, float]] = None,
        label_color: Optional[str] = None,
        label_size: float = 12.0,
    ) -> None:
        pts_px = [self.pt(x, y) for x, y in pts_data]
        d = polyline_svg_path(pts_px, close=True)
        fill_attr = f'url(#{hatch_id})' if hatch_id else color
        fill_op = "1.0" if hatch_id else f"{opacity:.2f}"
        stroke_attr = f'stroke="{stroke}" stroke-width="{stroke_width:.1f}"' if stroke else 'stroke="none"'
        self.canvas.add(
            "fills",
            f'<path d="{d}" fill="{fill_attr}" fill-opacity="{fill_op}" {stroke_attr} '
            f'clip-path="url(#{self.clip_id})"/>',
        )
        if label:
            if label_pos is not None:
                lx, ly = self.pt(label_pos[0], label_pos[1])
            else:
                lx = sum(p[0] for p in pts_px) / len(pts_px)
                ly = sum(p[1] for p in pts_px) / len(pts_px)
            self.canvas.add(
                "annotations",
                render_multiline_text(
                    lx, ly, label,
                    font_size=label_size,
                    color=label_color or color,
                    weight="700",
                    anchor="middle",
                    valign="middle",
                    halo=True,
                    halo_width=3.5,
                ),
            )

    def shade_between(
        self,
        xs: Sequence[float],
        y1s: Sequence[float],
        y2s: Sequence[float],
        **kwargs,
    ) -> None:
        poly = list(zip(xs, y1s)) + list(reversed(list(zip(xs, y2s))))
        self.shade_polygon(poly, **kwargs)

    def drop_lines(
        self,
        x: float,
        y: float,
        to_x: bool = True,
        to_y: bool = True,
        x_label: Optional[str] = None,
        y_label: Optional[str] = None,
        color: str = GUIDE_COLOR,
        label_color: str = PRIMARY_NAVY,
        dash: str = "5,4",
        width: float = 1.35,
        x_label_offset: Tuple[float, float] = (0.0, 17.0),
        y_label_offset: Tuple[float, float] = (-10.0, 0.0),
        font_size: float = 12.0,
        pill_bg: bool = False,
    ) -> None:
        px, py = self.pt(x, y)
        left, bottom = self.x0, self.y0 + self.h
        if to_x:
            self.canvas.add(
                "guides",
                f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{bottom:.1f}" '
                f'stroke="{color}" stroke-width="{width:.1f}" stroke-dasharray="{dash}"/>',
            )
            if x_label:
                lx = px + x_label_offset[0]
                ly = bottom + x_label_offset[1]
                if pill_bg:
                    pw = estimate_text_width(x_label, font_size) + 8.0
                    self.canvas.add(
                        "ui",
                        f'<rect x="{lx - pw/2:.1f}" y="{ly - 9:.1f}" width="{pw:.1f}" height="18" '
                        f'rx="3" fill="#FFFFFF"/>',
                    )
                self.canvas.add(
                    "ui",
                    render_multiline_text(
                        lx, ly, x_label,
                        font_size=font_size,
                        color=label_color,
                        weight="700",
                        anchor="middle",
                        valign="middle",
                    ),
                )
        if to_y:
            self.canvas.add(
                "guides",
                f'<line x1="{left:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{py:.1f}" '
                f'stroke="{color}" stroke-width="{width:.1f}" stroke-dasharray="{dash}"/>',
            )
            if y_label:
                lx = left + y_label_offset[0]
                ly = py + y_label_offset[1]
                if pill_bg:
                    pw = estimate_text_width(y_label, font_size) + 8.0
                    self.canvas.add(
                        "ui",
                        f'<rect x="{lx - pw:.1f}" y="{ly - 9:.1f}" width="{pw:.1f}" height="18" '
                        f'rx="3" fill="#FFFFFF"/>',
                    )
                self.canvas.add(
                    "ui",
                    render_multiline_text(
                        lx, ly, y_label,
                        font_size=font_size,
                        color=label_color,
                        weight="700",
                        anchor="end",
                        valign="middle",
                    ),
                )

    def point(
        self,
        x: float,
        y: float,
        label: Optional[str] = None,
        offset: Tuple[float, float] = (9.0, -9.0),
        anchor: str = "start",
        color: str = PRIMARY_NAVY,
        radius: float = 4.6,
        hollow: bool = False,
        font_size: float = 12.5,
        label_color: Optional[str] = None,
    ) -> None:
        px, py = self.pt(x, y)
        if hollow:
            self.canvas.add(
                "markers",
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{radius:.1f}" '
                f'fill="#FFFFFF" stroke="{color}" stroke-width="2.4"/>',
            )
        else:
            self.canvas.add(
                "markers",
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{radius:.1f}" '
                f'fill="{color}" stroke="#FFFFFF" stroke-width="1.8"/>',
            )
        if label:
            self.canvas.add(
                "annotations",
                render_multiline_text(
                    px + offset[0],
                    py + offset[1],
                    label,
                    font_size=font_size,
                    color=label_color or color,
                    weight="700",
                    anchor=anchor,
                    valign="middle",
                    halo=True,
                    halo_width=4.6,
                ),
            )

    def badge(
        self,
        x: float,
        y: float,
        text: str,
        **kwargs,
    ) -> None:
        px, py = self.pt(x, y)
        self.canvas.add_badge(px, py, text, **kwargs)

    def bracket_x(
        self,
        x1: float,
        x2: float,
        y: float,
        label: str,
        direction: str = "down",  # "down" or "up"
        depth_px: float = 8.0,
        color: str = HIGHLIGHT_AMBER,
        font_size: float = 11.5,
    ) -> None:
        p1x, py = self.pt(x1, y)
        p2x, _ = self.pt(x2, y)
        s = 1.0 if direction == "down" else -1.0
        mx = (p1x + p2x) / 2.0
        d = (
            f"M {p1x:.1f},{py:.1f} L {p1x:.1f},{py + s * depth_px:.1f} "
            f"L {p2x:.1f},{py + s * depth_px:.1f} L {p2x:.1f},{py:.1f}"
        )
        self.canvas.add(
            "annotations",
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6" stroke-linejoin="round"/>',
        )
        self.canvas.add(
            "annotations",
            render_multiline_text(
                mx, py + s * (depth_px + 13.0), label,
                font_size=font_size,
                color=color,
                weight="700",
                anchor="middle",
                valign="middle",
                halo=True,
            ),
        )

    def bracket_y(
        self,
        y1: float,
        y2: float,
        x: float,
        label: str,
        direction: str = "right",  # "right" or "left"
        depth_px: float = 8.0,
        color: str = HIGHLIGHT_AMBER,
        font_size: float = 11.5,
    ) -> None:
        px, p1y = self.pt(x, y1)
        _, p2y = self.pt(x, y2)
        s = 1.0 if direction == "right" else -1.0
        my = (p1y + p2y) / 2.0
        d = (
            f"M {px:.1f},{p1y:.1f} L {px + s * depth_px:.1f},{p1y:.1f} "
            f"L {px + s * depth_px:.1f},{p2y:.1f} L {px:.1f},{p2y:.1f}"
        )
        self.canvas.add(
            "annotations",
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6" stroke-linejoin="round"/>',
        )
        self.canvas.add(
            "annotations",
            render_multiline_text(
                px + s * (depth_px + 8.0), my, label,
                font_size=font_size,
                color=color,
                weight="700",
                anchor="start" if direction == "right" else "end",
                valign="middle",
                halo=True,
            ),
        )

    def draw_axis_break(self, axis: str = "y", frac: float = 0.08) -> None:
        """Draw a crisp textbook zigzag break mark near the origin of an axis."""
        if axis == "y":
            bx = self.x0
            by = self.y0 + self.h * (1.0 - frac)
            self.canvas.add(
                "ui",
                f'<rect x="{bx - 4:.1f}" y="{by - 6:.1f}" width="8" height="12" fill="{PALETTE["bg_card"]}"/>'
                f'<path d="M {bx:.1f},{by + 7:.1f} L {bx - 5:.1f},{by + 3:.1f} '
                f'L {bx + 5:.1f},{by - 3:.1f} L {bx:.1f},{by - 7:.1f}" '
                f'fill="none" stroke="{PRIMARY_NAVY}" stroke-width="1.8" stroke-linejoin="round"/>',
            )
        else:
            bx = self.x0 + self.w * frac
            by = self.y0 + self.h
            self.canvas.add(
                "ui",
                f'<rect x="{bx - 6:.1f}" y="{by - 4:.1f}" width="12" height="8" fill="{PALETTE["bg_card"]}"/>'
                f'<path d="M {bx - 7:.1f},{by:.1f} L {bx - 3:.1f},{by - 5:.1f} '
                f'L {bx + 3:.1f},{by + 5:.1f} L {bx + 7:.1f},{by:.1f}" '
                f'fill="none" stroke="{PRIMARY_NAVY}" stroke-width="1.8" stroke-linejoin="round"/>',
            )

    def curved_arrow(
        self,
        p1_data: Tuple[float, float],
        p2_data: Tuple[float, float],
        bend_px: Tuple[float, float] = (0.0, -24.0),
        color: str = HIGHLIGHT_AMBER,
        arrow_key: str = "amber",
        width: float = 2.0,
        dash: Optional[str] = None,
        label: Optional[str] = None,
        label_offset: Tuple[float, float] = (0.0, -10.0),
        anchor: str = "middle",
        font_size: float = 11.5,
    ) -> None:
        p1 = self.pt(*p1_data)
        p2 = self.pt(*p2_data)
        cx = (p1[0] + p2[0]) / 2.0 + bend_px[0]
        cy = (p1[1] + p2[1]) / 2.0 + bend_px[1]
        dash_attr = f'stroke-dasharray="{dash}"' if dash else ""
        self.canvas.add(
            "annotations",
            f'<path d="M {p1[0]:.1f},{p1[1]:.1f} Q {cx:.1f},{cy:.1f} {p2[0]:.1f},{p2[1]:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="{width:.1f}" {dash_attr} '
            f'marker-end="url(#arrow-sm-{arrow_key})"/>',
        )
        if label:
            mx = 0.25 * p1[0] + 0.5 * cx + 0.25 * p2[0] + label_offset[0]
            my = 0.25 * p1[1] + 0.5 * cy + 0.25 * p2[1] + label_offset[1]
            self.canvas.add(
                "annotations",
                render_multiline_text(
                    mx, my, label,
                    font_size=font_size,
                    color=color,
                    weight="700",
                    anchor=anchor,
                    valign="middle",
                    halo=True,
                ),
            )

    def shift_arrow(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        color: str = HIGHLIGHT_AMBER,
        arrow_key: str = "amber",
        width: float = 2.4,
        label: Optional[str] = None,
        label_offset: Tuple[float, float] = (0.0, -12.0),
        anchor: str = "middle",
        font_size: float = 12.0,
    ) -> None:
        p1 = self.pt(x1, y1)
        p2 = self.pt(x2, y2)
        self.canvas.add(
            "annotations",
            f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" '
            f'stroke="{color}" stroke-width="{width:.1f}" stroke-linecap="round" '
            f'marker-end="url(#arrow-{arrow_key})"/>',
        )
        if label:
            mx = (p1[0] + p2[0]) / 2.0 + label_offset[0]
            my = (p1[1] + p2[1]) / 2.0 + label_offset[1]
            self.canvas.add(
                "annotations",
                render_multiline_text(
                    mx, my, label,
                    font_size=font_size,
                    color=color,
                    weight="700",
                    anchor=anchor,
                    valign="middle",
                    halo=True,
                ),
            )

    def double_arrow(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        color: str = HIGHLIGHT_AMBER,
        arrow_key: str = "amber",
        width: float = 2.0,
        label: Optional[str] = None,
        label_offset: Tuple[float, float] = (10.0, 0.0),
        anchor: str = "start",
        font_size: float = 12.0,
    ) -> None:
        p1 = self.pt(x1, y1)
        p2 = self.pt(x2, y2)
        self.canvas.add(
            "annotations",
            f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" '
            f'stroke="{color}" stroke-width="{width:.1f}" '
            f'marker-start="url(#arrow-sm-{arrow_key})" marker-end="url(#arrow-sm-{arrow_key})"/>',
        )
        if label:
            mx = (p1[0] + p2[0]) / 2.0 + label_offset[0]
            my = (p1[1] + p2[1]) / 2.0 + label_offset[1]
            self.canvas.add(
                "annotations",
                render_multiline_text(
                    mx, my, label,
                    font_size=font_size,
                    color=color,
                    weight="700",
                    anchor=anchor,
                    valign="middle",
                    halo=True,
                ),
            )

    def text(
        self,
        x: float,
        y: float,
        text: str,
        font_size: float = 12.5,
        color: str = TEXT_DARK,
        weight: str = "600",
        anchor: str = "middle",
        valign: str = "middle",
        halo: bool = True,
        dx_px: float = 0.0,
        dy_px: float = 0.0,
    ) -> None:
        px, py = self.pt(x, y)
        self.canvas.add(
            "annotations",
            render_multiline_text(
                px + dx_px, py + dy_px, text,
                font_size=font_size,
                color=color,
                weight=weight,
                anchor=anchor,
                valign=valign,
                halo=halo,
            ),
        )

    def callout(
        self,
        target_data: Tuple[float, float],
        box_data: Tuple[float, float],
        text: str,
        **kwargs,
    ) -> Tuple[float, float, float, float]:
        tpx = self.pt(*target_data)
        bpx = self.pt(*box_data)
        return self.canvas.add_callout(bpx[0], bpx[1], text, target=tpx, **kwargs)


# =============================================================================
# 6. Visual QA Renderer (Headless Chrome / Edge -> 2x PNG for inspection)
# =============================================================================

_BROWSER_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


def find_chromium_browser() -> str:
    for path in _BROWSER_CANDIDATES:
        if os.path.exists(path):
            return path
    raise RuntimeError("No Chrome or Edge executable found for headless SVG preview rendering.")


def render_svg_to_png(
    svg_path: Union[str, Path],
    png_path: Union[str, Path],
    scale: float = 2.0,
    padding: int = 8,
) -> Path:
    """
    Render an SVG file to a crisp PNG screenshot using Headless Chrome/Edge
    with exact viewport dimensions extracted from the SVG viewBox.
    """
    svg_file = Path(svg_path).resolve()
    out_png = Path(png_path).resolve()
    out_png.parent.mkdir(parents=True, exist_ok=True)

    svg_text = svg_file.read_text(encoding="utf-8")
    root = ET.fromstring(svg_text.encode("utf-8"))
    vb = root.attrib.get("viewBox", "")
    if vb:
        parts = [float(v) for v in vb.split()]
        w, h = int(math.ceil(parts[2])), int(math.ceil(parts[3]))
    else:
        w = int(float(root.attrib.get("width", "760")))
        h = int(float(root.attrib.get("height", "520")))

    win_w = w + padding * 2
    win_h = h + padding * 2
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
  html, body {{
    margin: 0;
    padding: 0;
    width: {win_w}px;
    height: {win_h}px;
    background: #F1F5F9;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }}
  svg {{
    display: block;
    width: {w}px;
    height: {h}px;
  }}
</style>
</head>
<body>
{svg_text}
</body>
</html>
"""
    browser = find_chromium_browser()
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", encoding="utf-8", delete=False
    ) as tf:
        tf.write(html)
        html_path = Path(tf.name)

    try:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={win_w},{win_h}",
            f"--force-device-scale-factor={scale}",
            f"--screenshot={str(out_png)}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode != 0 or not out_png.exists():
            # Fallback to legacy --headless if --headless=new fails
            cmd[1] = "--headless"
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            if res.returncode != 0 or not out_png.exists():
                raise RuntimeError(
                    f"Headless browser PNG render failed (rc={res.returncode}): {res.stderr}"
                )
    finally:
        try:
            html_path.unlink(missing_ok=True)
        except OSError:
            pass

    return out_png


def validate_svg_file(svg_path: Union[str, Path]) -> Dict[str, object]:
    """Verify XML well-formedness, viewBox, and rough text-in-bounds integrity."""
    p = Path(svg_path)
    raw = p.read_text(encoding="utf-8")
    root = ET.fromstring(raw.encode("utf-8"))
    vb = [float(v) for v in root.attrib["viewBox"].split()]
    w, h = vb[2], vb[3]
    out_of_bounds: List[str] = []
    text_count = 0
    for elem in root.iter():
        if elem.tag.endswith("text"):
            text_count += 1
            tx = float(elem.attrib.get("x", "0"))
            ty = float(elem.attrib.get("y", "0"))
            if tx < 0 or tx > w or ty < 0 or ty > h:
                txt = "".join(elem.itertext()).strip()
                out_of_bounds.append(f"({tx:.1f},{ty:.1f}) '{txt}'")
    return {
        "file": p.name,
        "bytes": len(raw.encode("utf-8")),
        "width": w,
        "height": h,
        "text_elements": text_count,
        "out_of_bounds": out_of_bounds,
        "ok": len(out_of_bounds) == 0,
    }


def render_batch_previews(
    svg_paths: Sequence[Union[str, Path]],
    out_dir: Union[str, Path],
    scale: float = 2.0,
) -> List[Path]:
    out_root = Path(out_dir)
    out_root.mkdir(parents=True, exist_ok=True)
    pngs: List[Path] = []
    for sp in svg_paths:
        sp = Path(sp)
        out_png = out_root / f"{sp.stem}.png"
        render_svg_to_png(sp, out_png, scale=scale)
        pngs.append(out_png)
    return pngs
