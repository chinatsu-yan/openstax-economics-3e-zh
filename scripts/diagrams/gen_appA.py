# -*- coding: utf-8 -*-
"""
Appendix A (The Use of Mathematics in Principles of Economics)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 2 Appendix A theoretical diagrams under media_zh/:
  1. CNX_Econ3e_A01_010.svg  (Figure A1: Slope and the Algebra of Straight Lines)
  2. CNX_Econ3e_A01_024.svg  (Figure A2: Supply and Demand Graph)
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
# 1. Figure A1: Slope and the Algebra of Straight Lines (CNX_Econ3e_A01_010)
# =============================================================================

def gen_fig_a1_slope_algebra() -> Path:
    c = S.EconCanvas(
        width=740,
        height=500,
        title="斜率与直线代数方程",
        subtitle="方程 y = 3x + 9 的纵截距 b = 9，斜率 m = 3（横坐标每增加 1，纵坐标上升 3）",
    )
    ax = c.add_axes(
        92, 86, 566, 336,
        xlim=(0.0, 6.5),
        ylim=(0.0, 31.0),
        xlabel="*x*",
        ylabel="*y*",
    )
    ax.draw_axes(
        x_ticks=[0, 1, 2, 3, 4, 5, 6],
        y_ticks=[0, 5, 10, 15, 20, 25, 30],
        ylabel_pos="left",
        ylabel_offset_x=-44.0,
        xlabel_offset_y=38.0,
        origin_label=None,
    )

    xs = [0, 1, 2, 3, 4, 5, 6]
    ys = [9 + 3 * x for x in xs]

    # Subtle rise/run slope indicator between (3, 18) and (4, 21)
    p_a = ax.pt(3, 18)
    p_corner = ax.pt(4, 18)
    p_b = ax.pt(4, 21)
    c.add(
        "guides",
        f'<path d="M {p_a[0]:.1f},{p_a[1]:.1f} L {p_corner[0]:.1f},{p_corner[1]:.1f} '
        f'L {p_b[0]:.1f},{p_b[1]:.1f}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" '
        f'stroke-width="1.8" stroke-dasharray="5,3.5"/>',
    )
    ax.text(3.5, 16.5, "Δ*x* = 1", font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="700")
    ax.text(4.15, 19.5, "Δ*y* = 3", font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="start")

    # Main straight line
    ax.plot_curve(
        xs, ys,
        color=S.DEMAND_BLUE,
        width=2.9,
        clip=False,
        label="*y* = 3*x* + 9",
        label_at="end",
        label_offset=(12.0, -4.0),
        label_anchor="start",
        label_size=14.0,
    )

    # All 7 data points from Table A1
    for x, y in zip(xs, ys):
        ax.point(x, y, color=S.DEMAND_BLUE, radius=4.8)

    # Subtle callout pointing to y-intercept (0, 9)
    ax.callout(
        target_data=(0.08, 8.8),
        box_data=(1.45, 4.5),
        text="纵截距 *b* = 9\n（点 (0, 9)）",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        arrow_color_key="blue",
        font_size=11.5,
        pad_x=10.0,
        pad_y=6.0,
    )

    # Slope note box
    c.add_callout(
        210, 140,
        "斜率 *m* = Δ*y* / Δ*x* = 3\n直线上各处斜率恒等",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        font_size=11.5,
        pad_x=11.0,
        pad_y=6.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_A01_010.svg")


# =============================================================================
# 2. Figure A2: Supply and Demand Graph (CNX_Econ3e_A01_024)
# =============================================================================

def gen_fig_a2_supply_demand() -> Path:
    c = S.EconCanvas(
        width=760,
        height=470,
        title="供求曲线图",
        subtitle="需求方程 P = 8 − 0.5Q_d 与供给方程 P = −0.4 + 0.2Q_s 在均衡点 (12, 2) 相交",
    )
    ax = c.add_axes(
        92, 86, 594, 306,
        xlim=(0.0, 20.5),
        ylim=(0.0, 9.6),
        xlabel="数量（*Q*）",
        ylabel="价格（*P*，美元）",
    )
    ax.draw_axes(
        x_ticks=[2, 12, 16],
        y_ticks=[2, 8],
        x_tick_labels={2: "2", 12: "12", 16: "16"},
        y_tick_labels={2: "2", 8: "8"},
        grid=False,
        ylabel_pos="left",
        ylabel_offset_x=-46.0,
        xlabel_offset_y=38.0,
        origin_label="0",
    )

    # Demand curve: P = 8 - 0.5 Q_d, from (0, 8) to (16, 0)
    ax.plot_curve(
        [0.0, 16.0], [8.0, 0.0],
        color=S.DEMAND_BLUE,
        width=2.9,
        clip=False,
    )
    ax.text(3.6, 7.75, "需求（*D*）", font_size=13.5, color=S.DEMAND_BLUE, weight="700", anchor="start")
    ax.text(3.6, 6.95, "*P* = 8 − 0.5*Q*_{d}", font_size=11.5, color=S.DEMAND_BLUE, weight="500", anchor="start")

    # Supply curve: P = -0.4 + 0.2 Q_s, starts on x-axis at (2, 0) to (19.5, 3.5)
    ax.plot_curve(
        [2.0, 19.5], [0.0, 3.5],
        color=S.SUPPLY_CRIMSON,
        width=2.9,
        clip=False,
    )
    ax.text(16.6, 4.95, "供给（*S*）", font_size=13.5, color=S.SUPPLY_CRIMSON, weight="700", anchor="middle")
    ax.text(16.6, 4.15, "*P* = −0.4 + 0.2*Q*_{s}", font_size=11.5, color=S.SUPPLY_CRIMSON, weight="500", anchor="middle")

    # Dashed equilibrium drop lines from (12, 2)
    ax.drop_lines(
        12.0, 2.0,
        to_x=True,
        to_y=True,
        color=S.ACCENT_PURPLE,
        dash="6,4",
        width=1.55,
    )

    # Key intercepts & equilibrium point
    ax.point(0.0, 8.0, color=S.DEMAND_BLUE, radius=4.2)
    ax.point(16.0, 0.0, color=S.DEMAND_BLUE, radius=4.2)
    ax.point(2.0, 0.0, color=S.SUPPLY_CRIMSON, radius=4.2)
    ax.point(
        12.0, 2.0,
        label="*E* (12, 2)",
        offset=(6.0, -25.0),
        anchor="middle",
        color=S.PRIMARY_NAVY,
        radius=5.4,
        font_size=13.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_A01_024.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_a1_slope_algebra(),
        gen_fig_a2_supply_demand(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
