# -*- coding: utf-8 -*-
"""
Appendix B (Indifference Curves)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 6 Appendix B theoretical diagrams under media_zh/:
  1. CNX_Econ3e_A06_001.svg  (Figure B1: Lilly's Indifference Curves)
  2. CNX_Econ3e_A06_002.svg  (Figure B2: Indifference Curves and a Budget Constraint)
  3. CNX_Econ3e_A06_013.svg  (Figure B3: Manuel and Natasha's Indifference Curves)
  4. CNX_Econ3e_A06_005.svg  (Figure B4: Substitution and Income Effects)
  5. CNX_Econ3e_A06_006.svg  (Figure B5: Effects of a Change in Petunia's Wage)
  6. CNX_Econ3e_A06_007.svg  (Figure B6: Indifference Curve and an Intertemporal Budget Constraint)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import List, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
MEDIA_ZH = PROJECT_ROOT / "media_zh"
sys.path.insert(0, str(SCRIPT_DIR))

import style as S


def _shifted_cd(x: float, x_star: float, y_star: float, slope_mag: float, x0: float = 0.0, y0: float = 0.0) -> float:
    """
    Strictly convex indifference curve passing through (x_star, y_star)
    with EXACT derivative -slope_mag at (x_star, y_star):
      y(x) = y0 + (y_star - y0) * ((x_star - x0) / (x - x0)) ** r
    where r = slope_mag * (x_star - x0) / (y_star - y0) > 0.
    """
    r = slope_mag * (x_star - x0) / (y_star - y0)
    return y0 + (y_star - y0) * ((x_star - x0) / (x - x0)) ** r


def _sample_fn(fn, x_min: float, x_max: float, n: int = 120, y_min: float = -1e9, y_max: float = 1e9) -> Tuple[List[float], List[float]]:
    xs, ys = [], []
    for i in range(n + 1):
        x = x_min + (x_max - x_min) * i / n
        y = fn(x)
        if y_min <= y <= y_max:
            xs.append(x)
            ys.append(y)
    return xs, ys


# Shared indifference curves for Lilly (Figures B1 & B2)
# Exact points:
#   Um: A(2, 120), B(3, 84) [tangent to y = 120 - 12x!], C(11, 40), D(12, 35)
#   Ul: H(3, 70), G(6, 48) [on y = 120 - 12x!]
#   Uh: F(5, 100)
def _lilly_curves():
    # Piecewise-smooth convex spline / analytic points verified to stay strictly convex
    # and tangent to budget line y = 120 - 12x ONLY at B(3, 84).
    # For Um: check y - (120 - 12x):
    #   x=1.85: 134 > 97.8
    #   x=2.0:  120 > 96
    #   x=2.45: 96.5 > 90.6
    #   x=3.0:  84 == 84  (tangent, slope -12!)
    #   x=4.0:  74.5 > 72
    #   x=6.0:  61.5 > 48
    #   x=8.5:  50.0 > 18
    #   x=11.0: 40.0
    #   x=12.0: 35.0
    #   x=12.8: 31.4
    um_pts = [
        (1.85, 134.0), (2.0, 120.0), (2.4, 98.5), (3.0, 84.0),
        (3.8, 76.2), (5.2, 66.5), (7.5, 54.5), (9.5, 45.8),
        (11.0, 40.0), (12.0, 35.0), (12.8, 31.4),
    ]
    ul_pts = [
        (0.75, 124.0), (1.15, 105.0), (1.85, 87.5), (3.0, 70.0),
        (4.4, 58.0), (6.0, 48.0), (8.2, 36.5), (10.5, 25.0), (12.3, 16.5),
    ]
    uh_pts = [
        (4.15, 130.0), (4.55, 113.0), (5.0, 100.0), (6.0, 83.5),
        (7.4, 70.0), (9.2, 60.5), (11.0, 55.5), (12.2, 53.5),
    ]
    return ul_pts, um_pts, uh_pts


# =============================================================================
# 1. Figure B1: Lilly's Indifference Curves (CNX_Econ3e_A06_001)
# =============================================================================

def gen_fig_b1_lilly_ic() -> Path:
    c = S.EconCanvas(
        width=760,
        height=560,
        title="莉莉的无差异曲线",
        subtitle="同一无差异曲线上各点效用相等；越向右上方移动，效用水平越高（U_l < U_m < U_h）",
    )
    ax = c.add_axes(
        96, 86, 586, 396,
        xlim=(0.0, 13.6),
        ylim=(0.0, 138.0),
        xlabel="书籍（本）",
        ylabel="甜甜圈（个）",
    )
    ax.draw_axes(
        x_ticks=[0, 2, 4, 6, 8, 10, 12],
        y_ticks=[0, 20, 40, 60, 80, 100, 120],
        ylabel_pos="left",
        ylabel_offset_x=-50.0,
        xlabel_offset_y=38.0,
        origin_label=None,
    )

    ul_pts, um_pts, uh_pts = _lilly_curves()

    ax.plot_curve(
        [p[0] for p in ul_pts], [p[1] for p in ul_pts],
        color=S.DEMAND_BLUE_LIGHT, width=2.5, smooth=True,
        label="*U*_{l}", label_at="end", label_offset=(8, 4), label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in um_pts], [p[1] for p in um_pts],
        color=S.DEMAND_BLUE, width=2.8, smooth=True,
        label="*U*_{m}", label_at="end", label_offset=(8, 4), label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in uh_pts], [p[1] for p in uh_pts],
        color=S.ACCENT_TEAL, width=2.8, smooth=True,
        label="*U*_{h}", label_at="end", label_offset=(8, 2), label_size=14.0,
    )

    # Points on Um and Uh
    ax.point(2.0, 120.0, label="A (2, 120)", offset=(10, -2), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)
    ax.point(3.0, 84.0, label="B (3, 84)", offset=(11, -5), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)
    ax.point(11.0, 40.0, label="C (11, 40)", offset=(-4, -17), anchor="middle", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)
    ax.point(12.0, 35.0, label="D (12, 35)", offset=(10, -14), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)
    ax.point(5.0, 100.0, label="F (5, 100)", offset=(11, -3), anchor="start", color=S.ACCENT_TEAL, radius=5.0, font_size=12.5)

    # Subtle legend
    c.add_callout(
        668, 126,
        "效用水平：*U*_{h} > *U*_{m} > *U*_{l}\n斜率递减（边际替代率递减）",
        bg=S.PALETTE["teal_pale"],
        border=S.ACCENT_TEAL,
        text_color=S.PRIMARY_NAVY,
        font_size=11.5,
        pad_x=11.0,
        pad_y=6.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_A06_001.svg")


# =============================================================================
# 2. Figure B2: Indifference Curves and a Budget Constraint (CNX_Econ3e_A06_002)
# =============================================================================

def gen_fig_b2_ic_budget() -> Path:
    c = S.EconCanvas(
        width=760,
        height=575,
        title="无差异曲线与预算约束",
        subtitle="收入 $60，书籍 $6/本，甜甜圈 $0.50/个；最优点 B (3, 84) 为预算线与 U_m 的切点",
    )
    ax = c.add_axes(
        96, 86, 586, 408,
        xlim=(0.0, 13.6),
        ylim=(0.0, 138.0),
        xlabel="书籍（本）",
        ylabel="甜甜圈（个）",
    )
    ax.draw_axes(
        x_ticks=[0, 2, 4, 6, 8, 10, 12],
        y_ticks=[0, 20, 40, 60, 80, 100, 120],
        ylabel_pos="left",
        ylabel_offset_x=-50.0,
        xlabel_offset_y=38.0,
        origin_label=None,
    )

    ul_pts, um_pts, uh_pts = _lilly_curves()

    # Budget set subtle fill
    ax.shade_polygon([(0.0, 0.0), (0.0, 120.0), (10.0, 0.0)], color=S.SUPPLY_CRIMSON, opacity=0.06)

    # Indifference curves
    ax.plot_curve(
        [p[0] for p in ul_pts], [p[1] for p in ul_pts],
        color=S.DEMAND_BLUE_LIGHT, width=2.4, smooth=True,
        label="*U*_{l}", label_at="end", label_offset=(8, 4), label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in um_pts], [p[1] for p in um_pts],
        color=S.DEMAND_BLUE, width=2.8, smooth=True,
        label="*U*_{m}", label_at="end", label_offset=(8, 4), label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in uh_pts], [p[1] for p in uh_pts],
        color=S.ACCENT_TEAL, width=2.8, smooth=True,
        label="*U*_{h}", label_at="end", label_offset=(8, 2), label_size=14.0,
    )

    # Budget line: y = 120 - 12x from (0, 120) to (10, 0)
    ax.plot_curve(
        [0.0, 10.0], [120.0, 0.0],
        color=S.SUPPLY_CRIMSON, width=2.7, clip=False,
    )
    ax.text(8.9, 10.0, "预算线", font_size=12.5, color=S.SUPPLY_CRIMSON, weight="700", anchor="end", dx_px=-12, dy_px=2)

    # Marked points matching Figure B2
    ax.point(2.0, 120.0, label="A (2, 120)", offset=(10, -2), anchor="start", color=S.DEMAND_BLUE, radius=4.8, font_size=12.5)
    ax.point(3.0, 84.0, label="B (3, 84)", offset=(12, -10), anchor="start", color=S.PRIMARY_NAVY, radius=5.6, font_size=13.0)
    ax.point(5.0, 100.0, label="F (5, 100)", offset=(11, -3), anchor="start", color=S.ACCENT_TEAL, radius=4.8, font_size=12.5)
    ax.point(3.0, 70.0, label="H (3, 70)", offset=(-10, 14), anchor="end", color=S.DEMAND_BLUE_LIGHT, radius=4.8, font_size=12.5, label_color=S.TEXT_DARK)
    ax.point(6.0, 48.0, label="G (6, 48)", offset=(-12, 12), anchor="end", color=S.DEMAND_BLUE_LIGHT, radius=4.8, font_size=12.5, label_color=S.TEXT_DARK)

    c.add_callout(
        668, 128,
        "B：效用最大化最优选择\nF：效用更高但超出预算\nG、H：可负担但效用更低",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        font_size=11.5,
        pad_x=11.0,
        pad_y=6.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_A06_002.svg")


# =============================================================================
# 3. Figure B3: Manuel and Natasha's Indifference Curves (CNX_Econ3e_A06_013)
# =============================================================================

def gen_fig_b3_manuel_natasha() -> Path:
    c = S.EconCanvas(
        width=980,
        height=540,
        title="曼努埃尔与娜塔莎的无差异曲线",
        subtitle="面对完全相同的初始与新预算约束（电影 $4/部，酸奶 $1/杯），偏好差异导致不同的最优选择与收入变动反应",
    )
    boxes = c.add_panel_grid(
        1, 2,
        margin_left=82.0, margin_right=36.0,
        margin_top=108.0, margin_bottom=68.0,
        h_gap=78.0,
    )

    # Panel (a): Manuel: W(3, 28) on y=40-4x, X(7, 32) on y=60-4x
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(0.0, 17.5),
        ylim=(0.0, 68.0),
        xlabel="租借电影（部）",
        ylabel="酸奶（杯）",
        panel_title="(a) 曼努埃尔对收入增加的反应",
        panel_title_offset_y=-20.0,
    )
    ax1.draw_axes(
        x_ticks=[0, 5, 10, 15],
        y_ticks=[0, 20, 40, 60],
        ylabel_pos="left",
        ylabel_offset_x=-44.0,
        xlabel_offset_y=38.0,
        origin_label=None,
    )

    # Panel (b): Natasha: Y(7, 12) on y=40-4x, Z(8, 28) on y=60-4x
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(0.0, 17.5),
        ylim=(0.0, 68.0),
        xlabel="租借电影（部）",
        ylabel="酸奶（杯）",
        panel_title="(b) 娜塔莎对收入增加的反应",
        panel_title_offset_y=-20.0,
    )
    ax2.draw_axes(
        x_ticks=[0, 5, 10, 15],
        y_ticks=[0, 20, 40, 60],
        ylabel_pos="left",
        ylabel_offset_x=-44.0,
        xlabel_offset_y=38.0,
        origin_label=None,
    )

    # Budget lines & shift arrows on both panels
    for ax in (ax1, ax2):
        ax.plot_curve([0.0, 10.0], [40.0, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, clip=False)
        ax.plot_curve([0.0, 15.0], [60.0, 0.0], color=S.SUPPLY_CRIMSON, width=2.7, clip=False)
        ax.shift_arrow(1.6, 42.0, 4.0, 42.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9)
        ax.shift_arrow(5.8, 25.0, 8.2, 25.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9)
        ax.shift_arrow(9.8, 9.0, 12.2, 9.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9)

    # Manuel's indifference curves (exact tangency at W(3, 28) and X(7, 32), slope -4)
    # W(3, 28): x0=-1.5, y0=0 -> r = 4*4.5/28 = 0.643 (smooth, stays well below X's IC)
    xs_w, ys_w = _sample_fn(lambda x: _shifted_cd(x, 3.0, 28.0, 4.0, x0=-0.2, y0=0.0), 0.35, 14.5, y_min=3.0, y_max=64.0)
    xs_x, ys_x = _sample_fn(lambda x: _shifted_cd(x, 7.0, 32.0, 4.0, x0=2.8, y0=4.0), 4.1, 16.0, y_min=8.0, y_max=65.0)
    ax1.plot_curve(xs_w, ys_w, color=S.DEMAND_BLUE_LIGHT, width=2.5)
    ax1.plot_curve(xs_x, ys_x, color=S.DEMAND_BLUE, width=2.8)
    ax1.point(3.0, 28.0, label="W (3, 28)", offset=(10, -14), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=12.0)
    ax1.point(7.0, 32.0, label="X (7, 32)", offset=(10, -10), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.0)
    ax1.text(6.6, 59.0, "新预算约束", font_size=11.5, color=S.SUPPLY_CRIMSON, weight="700", anchor="start")
    ax1.text(0.6, 11.0, "初始预算\n约束", font_size=11.0, color=S.SUPPLY_CRIMSON_LIGHT, weight="700", anchor="start")

    # Natasha's indifference curves (exact tangency at Y(7, 12) and Z(8, 28), slope -4)
    # Y(7, 12): x0=2.0, y0=1.0 -> r = 4*5/11 = 1.818
    # Z(8, 28): x0=2.5, y0=15.0 -> r = 4*5.5/13 = 1.692
    xs_y, ys_y = _sample_fn(lambda x: _shifted_cd(x, 7.0, 12.0, 4.0, x0=2.0, y0=0.0), 3.7, 15.5, y_min=1.5, y_max=40.0)
    xs_z, ys_z = _sample_fn(lambda x: _shifted_cd(x, 8.0, 28.0, 4.0, x0=2.5, y0=14.0), 4.8, 16.0, y_min=14.5, y_max=56.0)
    ax2.plot_curve(xs_y, ys_y, color=S.DEMAND_BLUE_LIGHT, width=2.5)
    ax2.plot_curve(xs_z, ys_z, color=S.DEMAND_BLUE, width=2.8)
    ax2.point(7.0, 12.0, label="Y (7, 12)", offset=(12, -16), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=12.0)
    ax2.point(8.0, 28.0, label="Z (8, 28)", offset=(11, -10), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.0)
    ax2.text(6.8, 59.0, "新预算约束", font_size=11.5, color=S.SUPPLY_CRIMSON, weight="700", anchor="start")
    ax2.text(0.6, 11.0, "初始预算\n约束", font_size=11.0, color=S.SUPPLY_CRIMSON_LIGHT, weight="700", anchor="start")

    return c.save(MEDIA_ZH / "CNX_Econ3e_A06_013.svg")


# =============================================================================
# 4. Figure B4: Substitution and Income Effects (CNX_Econ3e_A06_005)
# =============================================================================

def gen_fig_b4_sub_income() -> Path:
    c = S.EconCanvas(
        width=780,
        height=560,
        title="替代效应与收入效应",
        subtitle="理发价格由 $20 涨至 $30（收入 $120，披萨 $6/份）；A→C 为替代效应 s，C→B 为收入效应 i",
    )
    ax = c.add_axes(
        118, 86, 594, 366,
        xlim=(0.0, 25.5),
        ylim=(0.0, 6.8),
        xlabel="披萨（份）",
        ylabel="理发（次）",
    )
    ax.draw_axes(
        x_ticks=[10, 20],
        y_ticks=[2, 3, 4, 6],
        grid=False,
        ylabel_pos="left",
        ylabel_offset_x=-68.0,
        xlabel_offset_y=64.0,
        origin_label="0",
    )

    # Exact math with U = x * y:
    #   Original budget: y = 6 - 0.3x -> tangent to xy = 30 at A(10, 3)
    #   New budget:      y = 4 - 0.2x -> tangent to xy = 20 at B(10, 2)
    #   Compensated:     y = 4.899 - 0.2x -> tangent to xy = 30 at C(12.247, 2.449)
    xc = math.sqrt(150.0)   # 12.2474
    yc = 30.0 / xc          # 2.4495
    y_comp_int = yc + 0.2 * xc  # 4.8990
    x_comp_int = y_comp_int / 0.2  # 24.4949

    # Original and new budget lines
    ax.plot_curve([0.0, 20.0], [6.0, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, clip=False)
    ax.plot_curve([0.0, 20.0], [4.0, 0.0], color=S.SUPPLY_CRIMSON, width=2.7, clip=False)
    # Compensated dashed budget line
    ax.plot_curve([0.0, x_comp_int], [y_comp_int, 0.0], color=S.ACCENT_PURPLE, width=1.9, dash="7,4", clip=False)

    # Exact indifference curves Uh (xy=30) and Ul (xy=20)
    xs_uh, ys_uh = _sample_fn(lambda x: 30.0 / x, 5.4, 23.0, y_min=0.8, y_max=5.8)
    xs_ul, ys_ul = _sample_fn(lambda x: 20.0 / x, 3.8, 20.5, y_min=0.6, y_max=5.4)
    ax.plot_curve(xs_uh, ys_uh, color=S.DEMAND_BLUE, width=2.8, label="*U*_{h}", label_at="end", label_offset=(6, 0), label_size=13.5)
    ax.plot_curve(xs_ul, ys_ul, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*U*_{l}", label_at="end", label_offset=(6, 10), label_size=13.5)

    # Dashed guides for A, B, and C
    ax.drop_lines(10.0, 3.0, to_x=True, to_y=True, color=S.GUIDE_COLOR, dash="4,4", width=1.2)
    ax.drop_lines(10.0, 2.0, to_x=False, to_y=True, color=S.GUIDE_COLOR, dash="4,4", width=1.2)
    ax.drop_lines(xc, yc, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    # Points A, B, C
    ax.point(10.0, 3.0, label="A (10, 3)", offset=(10, -14), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.0)
    ax.point(10.0, 2.0, label="B (10, 2)", offset=(-12, 14), anchor="end", color=S.SUPPLY_CRIMSON, radius=5.2, font_size=13.0)
    ax.point(xc, yc, label="C", offset=(10, -13), anchor="start", color=S.ACCENT_PURPLE, radius=5.2, font_size=13.5)

    # Substitution (s) and Income (i) arrows along X-axis (below ticks)
    x_a_px = ax.tx(10.0)
    x_c_px = ax.tx(xc)
    y_bot = ax.ty(0.0)
    # s arrow: right (10 -> xc)
    ys_bar = y_bot + 32.0
    c.add(
        "annotations",
        f'<line x1="{x_a_px:.1f}" y1="{ys_bar:.1f}" x2="{x_c_px:.1f}" y2="{ys_bar:.1f}" '
        f'stroke="{S.ACCENT_TEAL}" stroke-width="2.0" marker-end="url(#arrow-sm-teal)"/>',
    )
    c.add_text(x_a_px - 6.0, ys_bar, "*s*", font_size=12.5, color=S.ACCENT_TEAL, weight="700", anchor="end")
    # i arrow: left (xc -> 10)
    yi_bar = y_bot + 48.0
    c.add(
        "annotations",
        f'<line x1="{x_c_px:.1f}" y1="{yi_bar:.1f}" x2="{x_a_px:.1f}" y2="{yi_bar:.1f}" '
        f'stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0" marker-end="url(#arrow-sm-amber)"/>',
    )
    c.add_text(x_c_px + 8.0, yi_bar, "*i*", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="start")

    # Substitution (s) and Income (i) arrows along Y-axis (between y-ticks and ylabel)
    x_left = ax.tx(0.0)
    y3_px = ax.ty(3.0)
    yc_px = ax.ty(yc)
    y2_px = ax.ty(2.0)
    # s arrow: down from 3 to yc
    xs_ybar = x_left - 31.0
    c.add(
        "annotations",
        f'<line x1="{xs_ybar:.1f}" y1="{y3_px:.1f}" x2="{xs_ybar:.1f}" y2="{yc_px:.1f}" '
        f'stroke="{S.ACCENT_TEAL}" stroke-width="2.0" marker-end="url(#arrow-sm-teal)"/>',
    )
    c.add_text(xs_ybar, y3_px - 10.0, "*s*", font_size=12.0, color=S.ACCENT_TEAL, weight="700", anchor="middle")
    # i arrow: down from yc to 2
    xi_ybar = x_left - 47.0
    c.add(
        "annotations",
        f'<line x1="{xi_ybar:.1f}" y1="{yc_px:.1f}" x2="{xi_ybar:.1f}" y2="{y2_px:.1f}" '
        f'stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0" marker-end="url(#arrow-sm-amber)"/>',
    )
    c.add_text(xi_ybar, yc_px - 10.0, "*i*", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle")

    # Legend / explanation box
    c.add_callout(
        696, 134,
        "*s*（替代效应）：A → C\n  理发减少，披萨增加\n*i*（收入效应）：C → B\n  两种商品均减少（披萨净变动为 0）",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        font_size=11.5,
        pad_x=11.0,
        pad_y=7.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_A06_005.svg")


# =============================================================================
# 5. Figure B5: Effects of a Change in Petunia's Wage (CNX_Econ3e_A06_006)
# =============================================================================

def gen_fig_b5_petunia_wage() -> Path:
    c = S.EconCanvas(
        width=810,
        height=600,
        title="佩图妮娅工资变动的影响",
        subtitle="时薪由 $12 涨至 $20（每周可支配 80 小时）；A→C 为替代效应 s，C→B 为收入效应 i",
    )
    ax = c.add_axes(
        150, 86, 600, 404,
        xlim=(0.0, 98.0),
        ylim=(0.0, 1740.0),
        xlabel="闲暇时间（小时/周）",
        ylabel="每周收入（美元）",
    )
    ax.draw_axes(
        x_ticks=[20, 30, 40, 60, 80],
        y_ticks=[300, 600, 960, 1200, 1600],
        y_fmt=lambda v: f"${int(v):,}",
        grid=False,
        ylabel_pos="left",
        ylabel_offset_x=-106.0,
        xlabel_offset_y=64.0,
        origin_label="0",
    )

    # Exact math:
    #   Original budget ($12/hr): y = 960 - 12x, tangent to Ul at A(30, 600)
    #   New budget ($20/hr):      y = 1600 - 20x, tangent to Uh at B(40, 800)
    #   Ul: pure CD y = 600 * (30/x)**0.6  -> exact slope -12 at A(30, 600)
    #   Compensated dashed line (slope -20) tangent to Ul at C:
    #     (30/x)**1.6 = 20/12 = 5/3 -> x_c = 30 / (5/3)**0.625 = 21.800, y_c = 726.6
    #     y_int = 726.6 + 20 * 21.800 = 1162.6, x_int = 58.13
    xc = 30.0 / ((20.0 / 12.0) ** (1.0 / 1.6))
    yc = 600.0 * ((30.0 / xc) ** 0.6)
    y_comp_int = yc + 20.0 * xc
    x_comp_int = y_comp_int / 20.0

    # Budget lines
    ax.plot_curve([0.0, 80.0], [960.0, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, clip=False)
    ax.plot_curve([0.0, 80.0], [1600.0, 0.0], color=S.SUPPLY_CRIMSON, width=2.7, clip=False)
    ax.plot_curve([0.0, x_comp_int], [y_comp_int, 0.0], color=S.ACCENT_PURPLE, width=1.9, dash="7,4", clip=False)

    # Indifference curves Ul and Uh
    xs_ul, ys_ul = _sample_fn(lambda x: 600.0 * ((30.0 / x) ** 0.6), 9.0, 68.0, y_min=200.0, y_max=1320.0)
    xs_uh, ys_uh = _sample_fn(lambda x: _shifted_cd(x, 40.0, 800.0, 20.0, x0=18.0, y0=320.0), 27.2, 72.0, y_min=400.0, y_max=1420.0)
    ax.plot_curve(xs_ul, ys_ul, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*U*_{l}", label_at="end", label_offset=(6, 2), label_size=13.5)
    ax.plot_curve(xs_uh, ys_uh, color=S.DEMAND_BLUE, width=2.8, label="*U*_{h}", label_at="end", label_offset=(6, 0), label_size=13.5)

    # Dashed guides for A(30, 600), C(xc, yc), B(40, 800)
    ax.drop_lines(30.0, 600.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(xc, yc, to_x=True, to_y=True, color=S.GUIDE_COLOR, dash="3,4", width=1.1)
    ax.drop_lines(40.0, 800.0, to_x=True, to_y=True, color=S.GUIDE_COLOR, dash="3,4", width=1.1)

    # Shift arrows between original and new budget lines
    ax.shift_arrow(14.5, 1020.0, 19.5, 1130.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.8)
    ax.shift_arrow(26.5, 760.0, 33.5, 870.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.8)
    ax.shift_arrow(43.5, 500.0, 48.5, 575.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.8)

    # Marked points: A(30, 600), B(40, 800), C, D(30, 1000), F(20, 1200), plus same-income point (50, 600)
    ax.point(30.0, 600.0, label="A (30, $600)", offset=(-10, 15), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=12.5)
    ax.point(40.0, 800.0, label="B (40, $800)", offset=(11, -8), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=12.5)
    ax.point(xc, yc, label="C", offset=(9, -12), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.0)
    ax.point(30.0, 1000.0, label="D", offset=(-11, 5), anchor="end", color=S.SUPPLY_CRIMSON, radius=4.4, font_size=12.5)
    ax.point(20.0, 1200.0, label="F", offset=(10, -8), anchor="start", color=S.SUPPLY_CRIMSON, radius=4.4, font_size=12.5)
    ax.point(50.0, 600.0, color=S.SUPPLY_CRIMSON, radius=4.0)

    # Budget line callout labels with leader arrows
    ax.callout(
        target_data=(8.0, 1440.0),
        box_data=(32.0, 1580.0),
        text="新预算约束（$20/小时）",
        bg=S.PALETTE["crimson_pale"],
        border=S.SUPPLY_CRIMSON,
        text_color=S.SUPPLY_CRIMSON,
        arrow_color_key="crimson",
        font_size=11.5,
        pad_x=9.0,
        pad_y=5.0,
    )
    ax.callout(
        target_data=(68.0, 144.0),
        box_data=(87.0, 215.0),
        text="初始预算约束\n（$12/小时）",
        bg="#FFFFFF",
        border=S.SUPPLY_CRIMSON_LIGHT,
        text_color=S.SUPPLY_CRIMSON,
        arrow_color_key="crimson-light",
        font_size=11.0,
        pad_x=8.0,
        pad_y=5.0,
    )

    # Substitution (s) and Income (i) arrows along X-axis
    y_bot = ax.ty(0.0)
    xa_px, xc_px, xb_px = ax.tx(30.0), ax.tx(xc), ax.tx(40.0)
    # s arrow: left (30 -> xc)
    ys_bar = y_bot + 32.0
    c.add(
        "annotations",
        f'<line x1="{xa_px:.1f}" y1="{ys_bar:.1f}" x2="{xc_px:.1f}" y2="{ys_bar:.1f}" '
        f'stroke="{S.ACCENT_TEAL}" stroke-width="2.0" marker-end="url(#arrow-sm-teal)"/>',
    )
    c.add_text(xa_px + 7.0, ys_bar, "*s*", font_size=12.0, color=S.ACCENT_TEAL, weight="700", anchor="start")
    # i arrow: right (xc -> 40)
    yi_bar = y_bot + 48.0
    c.add(
        "annotations",
        f'<line x1="{xc_px:.1f}" y1="{yi_bar:.1f}" x2="{xb_px:.1f}" y2="{yi_bar:.1f}" '
        f'stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0" marker-end="url(#arrow-sm-amber)"/>',
    )
    c.add_text(xc_px - 7.0, yi_bar, "*i*", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")

    # Substitution (s) and Income (i) arrows along Y-axis (strictly left of tick labels)
    x_left = ax.tx(0.0)
    ya_px, yc_px, yb_px = ax.ty(600.0), ax.ty(yc), ax.ty(800.0)
    xs_ybar = x_left - 80.0
    c.add(
        "annotations",
        f'<line x1="{xs_ybar:.1f}" y1="{ya_px:.1f}" x2="{xs_ybar:.1f}" y2="{yc_px:.1f}" '
        f'stroke="{S.ACCENT_TEAL}" stroke-width="2.0" marker-end="url(#arrow-sm-teal)"/>',
    )
    c.add_text(xs_ybar, ya_px + 12.0, "*s*", font_size=12.0, color=S.ACCENT_TEAL, weight="700", anchor="middle")
    xi_ybar = x_left - 66.0
    c.add(
        "annotations",
        f'<line x1="{xi_ybar:.1f}" y1="{yc_px:.1f}" x2="{xi_ybar:.1f}" y2="{yb_px:.1f}" '
        f'stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0" marker-end="url(#arrow-sm-amber)"/>',
    )
    c.add_text(xi_ybar, yb_px - 11.0, "*i*", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle")

    return c.save(MEDIA_ZH / "CNX_Econ3e_A06_006.svg")


# =============================================================================
# 6. Figure B6: Indifference Curve & Intertemporal Budget Constraint (A06_007)
# =============================================================================

def gen_fig_b6_intertemporal() -> Path:
    c = S.EconCanvas(
        width=790,
        height=610,
        title="无差异曲线与跨期预算约束",
        subtitle="五年期总收益率由 80% 降至 30%（本金 $10,000）；A→C 为替代效应 s，C→B 为收入效应 i",
    )
    ax = c.add_axes(
        146, 86, 584, 412,
        xlim=(0.0, 12000.0),
        ylim=(0.0, 19400.0),
        xlabel="当期消费（美元）",
        ylabel="未来消费（美元）",
    )
    ax.draw_axes(
        x_ticks=[2000, 4000, 6000, 8000, 10000],
        y_ticks=[3000, 6000, 7200, 9000, 12000, 13000, 15000, 18000],
        x_fmt=lambda v: f"${int(v):,}",
        y_fmt=lambda v: f"${int(v):,}",
        grid=False,
        ylabel_pos="left",
        ylabel_offset_x=-106.0,
        xlabel_offset_y=64.0,
        tick_font_size=10.8,
        origin_label="0",
    )

    # Exact math:
    #   Original budget (80% return): y = 18000 - 1.8x, tangent to Uh at A(6000, 7200)
    #   New budget (30% return):      y = 13000 - 1.3x, tangent to Ul at B(7000, 3900)
    #   Uh: y = -10000 + 17200 * (6000/x)**r, r = 1.8*6000/17200 = 0.627907
    #   Compensated dashed line (slope -1.3) tangent to Uh at C:
    #     x_c = 6000 * (1.8/1.3)**(1/(r+1)) = 7328.4, y_c = 5176.2
    #     y_int = 14703.1, x_int = 11310.1
    r_h = 1.8 * 6000.0 / 17200.0
    xc = 6000.0 * ((1.8 / 1.3) ** (1.0 / (r_h + 1.0)))
    yc = -10000.0 + 17200.0 * ((6000.0 / xc) ** r_h)
    y_comp_int = yc + 1.3 * xc
    x_comp_int = y_comp_int / 1.3

    # Budget lines
    ax.plot_curve([0.0, 10000.0], [18000.0, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, clip=False)
    ax.plot_curve([0.0, 10000.0], [13000.0, 0.0], color=S.SUPPLY_CRIMSON, width=2.7, clip=False)
    ax.plot_curve([0.0, x_comp_int], [y_comp_int, 0.0], color=S.ACCENT_PURPLE, width=1.9, dash="7,4", clip=False)

    # Indifference curves Uh and Ul
    xs_uh, ys_uh = _sample_fn(lambda x: -10000.0 + 17200.0 * ((6000.0 / x) ** r_h), 4250.0, 10600.0, y_min=1800.0, y_max=13000.0)
    xs_ul, ys_ul = _sample_fn(lambda x: _shifted_cd(x, 7000.0, 3900.0, 1.3, x0=2000.0, y0=0.0), 4450.0, 11400.0, y_min=1000.0, y_max=12600.0)
    ax.plot_curve(xs_uh, ys_uh, color=S.DEMAND_BLUE, width=2.8, label="*U*_{h}", label_at="end", label_offset=(6, 0), label_size=13.5)
    ax.plot_curve(xs_ul, ys_ul, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*U*_{l}", label_at="end", label_offset=(6, 2), label_size=13.5)

    # Dashed drop lines from A(6000, 7200)
    ax.drop_lines(6000.0, 7200.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)

    # Marked points: A(6000, 7200), C(xc, yc), B(7000, 3900), D(6000, 5200), F(5000, 6500)
    ax.point(6000.0, 7200.0, label="A ($6,000, $7,200)", offset=(11, -12), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=12.0)
    ax.point(xc, yc, label="C", offset=(10, -11), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.0)
    ax.point(5000.0, 6500.0, label="F ($5,000, $6,500)", offset=(-12, 8), anchor="end", color=S.SUPPLY_CRIMSON, radius=4.6, font_size=11.5)
    ax.point(6000.0, 5200.0, label="D ($6,000, $5,200)", offset=(-12, 9), anchor="end", color=S.SUPPLY_CRIMSON, radius=4.6, font_size=11.5)
    ax.point(7000.0, 3900.0, label="B ($7,000, $3,900)", offset=(-12, 11), anchor="end", color=S.DEMAND_BLUE, radius=5.2, font_size=11.8)

    # Substitution (s) and Income (i) arrows along X-axis
    y_bot = ax.ty(0.0)
    xa_px, xc_px, xb_px = ax.tx(6000.0), ax.tx(xc), ax.tx(7000.0)
    ys_bar = y_bot + 32.0
    c.add(
        "annotations",
        f'<line x1="{xa_px:.1f}" y1="{ys_bar:.1f}" x2="{xc_px:.1f}" y2="{ys_bar:.1f}" '
        f'stroke="{S.ACCENT_TEAL}" stroke-width="2.0" marker-end="url(#arrow-sm-teal)"/>',
    )
    c.add_text(xa_px - 7.0, ys_bar, "*s*", font_size=12.0, color=S.ACCENT_TEAL, weight="700", anchor="end")
    yi_bar = y_bot + 48.0
    c.add(
        "annotations",
        f'<line x1="{xc_px:.1f}" y1="{yi_bar:.1f}" x2="{xb_px:.1f}" y2="{yi_bar:.1f}" '
        f'stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0" marker-end="url(#arrow-sm-amber)"/>',
    )
    c.add_text(xc_px + 7.0, yi_bar, "*i*", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="start")

    # Substitution (s) and Income (i) arrows along Y-axis (left of tick labels)
    x_left = ax.tx(0.0)
    ya_px, yc_px, yb_px = ax.ty(7200.0), ax.ty(yc), ax.ty(3900.0)
    xs_ybar = x_left - 68.0
    c.add(
        "annotations",
        f'<line x1="{xs_ybar:.1f}" y1="{ya_px:.1f}" x2="{xs_ybar:.1f}" y2="{yc_px:.1f}" '
        f'stroke="{S.ACCENT_TEAL}" stroke-width="2.0" marker-end="url(#arrow-sm-teal)"/>',
    )
    c.add_text(xs_ybar, ya_px - 11.0, "*s*", font_size=12.0, color=S.ACCENT_TEAL, weight="700", anchor="middle")
    xi_ybar = x_left - 80.0
    c.add(
        "annotations",
        f'<line x1="{xi_ybar:.1f}" y1="{yc_px:.1f}" x2="{xi_ybar:.1f}" y2="{yb_px:.1f}" '
        f'stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0" marker-end="url(#arrow-sm-amber)"/>',
    )
    c.add_text(xi_ybar, yc_px - 11.0, "*i*", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle")

    # Legend / callout in upper right open space
    c.add_callout(
        716, 148,
        "初始预算线：80% 收益率\n新预算线：30% 收益率\n虚线：与新预算线平行的补偿线",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        font_size=11.5,
        pad_x=11.0,
        pad_y=7.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_A06_007.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_b1_lilly_ic(),
        gen_fig_b2_ic_budget(),
        gen_fig_b3_manuel_natasha(),
        gen_fig_b4_sub_income(),
        gen_fig_b5_petunia_wage(),
        gen_fig_b6_intertemporal(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
