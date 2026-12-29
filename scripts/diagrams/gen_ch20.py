# -*- coding: utf-8 -*-
"""
Chapter 20 (Economic Growth)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 1 Chapter 20 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C20_006.svg  (Figure 20.7: Capital Deepening and New Technology)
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
# 1. Figure 20.7: Capital Deepening and New Technology (CNX_Econ3e_C20_006)
# =============================================================================

def gen_fig_20_7_capital_deepening() -> Path:
    c = S.EconCanvas(
        width=820,
        height=510,
        title="资本深化与新技术",
        subtitle="技术不变时资本深化面临边际收益递减（*R* → *U* → *W*）；结合技术进步则持续提高人均产出（*R* → *S* → *T*）",
    )
    ax = c.add_axes(
        96, 84, 650, 344,
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.2),
        xlabel="资本（物质资本与人力资本）",
        ylabel="人均产出",
    )
    ax.draw_axes(
        x_ticks=None,
        y_ticks=None,
        grid=False,
        origin_label="0",
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=44.0,
    )

    x_end = 7.5
    c1, c2, c3 = 2.0, 3.6, 5.2

    def shape(x: float) -> float:
        return 1.0 - (1.0 - x / x_end) ** 2.35

    def tech1(x: float) -> float:
        return 5.2 * shape(x)

    def tech2(x: float) -> float:
        return 7.2 * shape(x)

    def tech3(x: float) -> float:
        return 9.2 * shape(x)

    g1 = tech1(c1)
    g2 = tech2(c2)
    g3 = tech3(c3)

    # Dashed guide lines matching original Figure 20.7
    ax.drop_lines(
        c1, g1, to_x=True, to_y=True,
        x_label="*C*_{1}", y_label="*G*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.0,
    )
    ax.drop_lines(
        c2, g2, to_x=True, to_y=True,
        x_label="*C*_{2}", y_label="*G*_{2}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.0,
    )
    ax.drop_lines(
        c3, g3, to_x=True, to_y=True,
        x_label="*C*_{3}", y_label="*G*_{3}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.0,
    )

    # Three upward-arching production functions (Technology 1, 2, 3)
    ax.plot_function(
        tech1, 0.0, x_end, n=120,
        color=S.DEMAND_BLUE_LIGHT, width=2.8,
        label="技术 1（Technology 1）", label_at="end",
        label_offset=(10.0, 0.0), label_anchor="start", label_size=12.5,
        label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        tech2, 0.0, x_end, n=120,
        color=S.DEMAND_BLUE, width=2.9,
        label="技术 2（Technology 2）", label_at="end",
        label_offset=(10.0, 0.0), label_anchor="start", label_size=12.5,
    )
    ax.plot_function(
        tech3, 0.0, x_end, n=120,
        color=S.ACCENT_TEAL, width=3.0,
        label="技术 3（Technology 3）", label_at="end",
        label_offset=(10.0, 0.0), label_anchor="start", label_size=12.5,
    )

    # Highlight points R, U, W (Tech 1), S, V (Tech 2), T (Tech 3)
    ax.point(c1, g1, label="*R*", offset=(12.0, 14.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=14.0)
    ax.point(c2, tech1(c2), label="*U*", offset=(12.0, 14.0), anchor="start", color=S.DEMAND_BLUE_LIGHT, label_color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax.point(c3, tech1(c3), label="*W*", offset=(12.0, 14.0), anchor="start", color=S.DEMAND_BLUE_LIGHT, label_color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)

    ax.point(c2, g2, label="*S*", offset=(12.0, 14.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=14.0)
    ax.point(c3, tech2(c3), label="*V*", offset=(12.0, 14.0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)

    ax.point(c3, g3, label="*T*", offset=(12.0, 14.0), anchor="start", color=S.ACCENT_TEAL, radius=5.2, font_size=14.0)

    # Subtle explanatory badge in bottom-right open space
    c.add_callout(
        615.0, 355.0,
        "仅靠资本深化：*R* → *U* → *W*（增速递减）\n资本深化 + 技术进步：*R* → *S* → *T*（持续增长）",
        bg=S.PALETTE["teal_pale"],
        border=S.ACCENT_TEAL,
        text_color=S.TEXT_DARK,
        font_size=11.5,
        anchor="center",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C20_006.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_20_7_capital_deepening(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
