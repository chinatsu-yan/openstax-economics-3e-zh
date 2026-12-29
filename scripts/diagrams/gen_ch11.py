# -*- coding: utf-8 -*-
"""
Chapter 11 (Monopoly and Antitrust Policy) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates the 1 Chapter 11 theoretical diagram under media_zh/:
  1. CNX_Econ3e_C11_003.svg  (Figure 11.3: Regulatory Choices in Dealing with Natural Monopoly)
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import List

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
MEDIA_ZH = PROJECT_ROOT / "media_zh"
sys.path.insert(0, str(SCRIPT_DIR))

import style as S


# =============================================================================
# 1. Figure 11.3: Regulatory Choices in Dealing with Natural Monopoly (C11_003)
# =============================================================================

def gen_fig_11_3_natural_monopoly_regulation() -> Path:
    c = S.EconCanvas(
        width=760,
        height=520,
        title="应对自然垄断的监管选择",
        subtitle="A 为不受监管的垄断均衡，B 为拆分后成本上升，C 为边际成本定价（亏损），F 为最常见的平均成本定价",
    )
    ax = c.add_axes(
        96, 86, 602, 354,
        xlim=(0, 9.6),
        ylim=(0, 15.0),
        xlabel="数量",
        ylabel="价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
        y_ticks=[0, 2, 4, 6, 8, 10, 12, 14],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v)}",
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Exact key coordinates from Figure 11.3:
    # A(4, 9.3), B(2, 9.75), F(6, 6.5), C(8, 3.5), P(4, 5.0)
    d_pts = [(0.9, 14.1), (4.0, 9.3), (6.0, 6.5), (8.0, 3.5), (9.0, 2.0)]
    mr_pts = [(2.15, 10.6), (4.0, 5.0), (5.7, 0.0)]
    ac_pts = [(1.0, 11.1), (2.0, 9.75), (4.0, 7.85), (6.0, 6.5), (8.0, 5.75), (9.0, 5.55)]
    mc_pts = [(2.0, 7.4), (4.0, 5.0), (6.0, 3.65), (7.3, 3.45), (8.0, 3.5), (9.0, 4.4)]

    # Dashed guides
    ax.drop_lines(2.0, 9.75, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(4.0, 9.30, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(6.0, 6.50, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(8.0, 3.50, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)

    # Curves
    ax.plot_curve([p[0] for p in d_pts], [p[1] for p in d_pts], color=S.DEMAND_BLUE, width=2.8, smooth=True, label="*D*", label_at="end", label_offset=(0, 16), label_anchor="middle", label_size=14.0)
    ax.plot_curve([p[0] for p in mr_pts], [p[1] for p in mr_pts], color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*MR*", label_at="end", label_offset=(-24, -14), label_anchor="end", label_size=13.5)
    ax.plot_curve([p[0] for p in ac_pts], [p[1] for p in ac_pts], color=S.SUPPLY_CRIMSON, width=2.8, smooth=True, label="*AC*", label_at="end", label_offset=(8, -8), label_size=14.0)
    ax.plot_curve([p[0] for p in mc_pts], [p[1] for p in mc_pts], color=S.ACCENT_TEAL, width=2.7, smooth=True, label="*MC*", label_at="end", label_offset=(6, -12), label_size=14.0)

    # Labeled key points A, B, F, C, P
    ax.point(2.0, 9.75, label="B (2，$9.75)", offset=(-12, -18), anchor="middle", color=S.SUPPLY_CRIMSON, radius=5.2, font_size=12.5)
    ax.point(4.0, 9.30, label="A (4，$9.3)", offset=(10, -14), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=12.5)
    ax.point(4.0, 5.00, label="P", offset=(11, -8), anchor="start", color=S.ACCENT_TEAL, radius=5.0, font_size=13.0)
    ax.point(6.0, 6.50, label="F (6，$6.5)", offset=(10, -16), anchor="start", color=S.HIGHLIGHT_AMBER, radius=5.6, font_size=12.5)
    ax.point(8.0, 3.50, label="C (8，$3.5)", offset=(-10, 18), anchor="end", color=S.DEMAND_BLUE, radius=5.2, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C11_003.svg")


def generate_all() -> List[Path]:
    paths = [gen_fig_11_3_natural_monopoly_regulation()]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
