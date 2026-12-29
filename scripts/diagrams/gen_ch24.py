# -*- coding: utf-8 -*-
"""
Chapter 24 (The Aggregate Demand/Aggregate Supply Model)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 9 Chapter 24 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C24_001.svg  (Figure 24.3: The Aggregate Supply Curve)
  2. CNX_Econ3e_C24_002.svg  (Figure 24.4: The Aggregate Demand Curve)
  3. CNX_Econ3e_C24_016.svg  (Figure 24.5: The AD/AS Curves from Table 24.1)
  4. CNX_Econ3e_C24_003.svg  (Figure 24.6: Aggregate Supply and Aggregate Demand)
  5. CNX_Econ3e_C24_013.svg  (Figure 24.7: Shifts in Aggregate Supply)
  6. CNX_Econ3e_C24_014.svg  (Figure 24.8: Shifts in Aggregate Demand)
  7. CNX_Econ3e_C24_008.svg  (Figure 24.9: Recession and Full Employment in the AD/AS Model)
  8. CNX_Econ3e_C24_015.svg  (Figure 24.10: Sources of Inflationary Pressure in the AD/AS Model)
  9. CNX_Econ3e_C24_011.svg  (Figure 24.11: Keynes, Neoclassical, and Intermediate Zones)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Callable, List, Sequence, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
MEDIA_ZH = PROJECT_ROOT / "media_zh"
sys.path.insert(0, str(SCRIPT_DIR))

import style as S


def _solve_x(
    f1: Callable[[float], float],
    f2: Callable[[float], float],
    lo: float = 0.2,
    hi: float = 9.8,
) -> float:
    v_lo = f1(lo) - f2(lo)
    for _ in range(70):
        mid = (lo + hi) / 2.0
        v_mid = f1(mid) - f2(mid)
        if (v_lo > 0 and v_mid > 0) or (v_lo < 0 and v_mid < 0):
            lo = mid
            v_lo = v_mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def _solve_y(
    fn: Callable[[float], float],
    target_y: float,
    lo: float = 0.2,
    hi: float = 10.5,
) -> float:
    return _solve_x(fn, lambda _: target_y, lo=lo, hi=hi)


def _j_sras(x: float, x_shift: float = 0.0, y_shift: float = 0.0) -> float:
    """Signature smooth J-shaped OpenStax SRAS curve (flat left -> vertical right)."""
    u = x - x_shift
    return 1.85 + y_shift + 0.042 * math.exp(0.76 * (u - 1.15))


def _ad_curve(x: float, x_shift: float = 0.0) -> float:
    """Smooth mildly convex downward-sloping AD curve."""
    u = x - x_shift
    return 9.10 - 1.50 * (u - 3.6) + 0.068 * ((u - 3.6) ** 2)


# Exact textbook empirical schedule for Figures 24.3, 24.4, 24.6
_FIG_24_3_AS_PTS: List[Tuple[float, float]] = [
    (6500, 80.5),
    (8000, 85.0),
    (8800, 90.0),
    (9300, 99.0),
    (9500, 105.0),
    (9650, 110.5),
    (9750, 115.0),
    (9820, 120.0),
]

_FIG_24_4_AD_PTS: List[Tuple[float, float]] = [
    (8270, 120.0),
    (8360, 115.0),
    (8440, 110.5),
    (8540, 105.0),
    (8630, 99.0),
    (8800, 90.0),
    (8890, 85.0),
    (9140, 80.5),
]


# =============================================================================
# 1. Figure 24.3: The Aggregate Supply Curve (CNX_Econ3e_C24_001)
# =============================================================================

def gen_fig_24_3_as_curve() -> Path:
    c = S.EconCanvas(
        width=820,
        height=520,
        title="总供给（AS）曲线",
        subtitle="产出价格水平上升而投入价格不变时，企业有动力扩大产出；接近潜在 GDP 时曲线趋于垂直",
    )
    ax = c.add_axes(
        106, 86, 650, 344,
        xlim=(6000, 10250),
        ylim=(75, 128),
        xlabel="实际 GDP（十亿美元，不变价）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[6000, 7000, 8000, 9000, 10000],
        y_ticks=[75, 85, 95, 105, 115, 125],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )

    # Vertical Potential GDP line at 9,500
    ax.plot_vline(
        9500, y_min=75, y_max=125.5,
        color=S.ACCENT_TEAL, width=2.4,
        label="潜在 GDP", label_at="end",
        label_offset=(0.0, -14.0), label_anchor="middle", label_size=13.0,
    )

    # Dashed guides for (8000, 85) and (9500, 105)
    ax.drop_lines(8000, 85, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(9500, 105, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    # AS curve with data points
    xs = [p[0] for p in _FIG_24_3_AS_PTS]
    ys = [p[1] for p in _FIG_24_3_AS_PTS]
    ax.plot_curve(
        xs, ys, color=S.SUPPLY_CRIMSON, width=2.9,
        label="*AS*", label_at="end", label_offset=(12.0, 2.0), label_size=14.0,
    )
    for x, y in _FIG_24_3_AS_PTS:
        ax.point(x, y, color=S.SUPPLY_CRIMSON, radius=4.6)

    # Callout pointing to (9500, 105)
    ax.callout(
        target_data=(9440, 106.0),
        box_data=(8320, 115.5),
        text="价格水平 = 105\n实际 GDP = 9,500",
        bg=S.PALETTE["teal_pale"],
        border=S.ACCENT_TEAL,
        text_color=S.TEXT_DARK,
        arrow_color_key="teal",
        font_size=12.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_001.svg")


# =============================================================================
# 2. Figure 24.4: The Aggregate Demand Curve (CNX_Econ3e_C24_002)
# =============================================================================

def gen_fig_24_4_ad_curve() -> Path:
    c = S.EconCanvas(
        width=820,
        height=520,
        title="总需求（AD）曲线",
        subtitle="价格水平上升会通过财富效应、利率效应与国外价格效应减少对国内商品和服务的总支出",
    )
    ax = c.add_axes(
        106, 86, 650, 344,
        xlim=(6000, 10250),
        ylim=(75, 128),
        xlabel="实际 GDP（十亿美元，不变价）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[6000, 7000, 8000, 9000, 10000],
        y_ticks=[75, 85, 95, 105, 115, 125],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )

    xs = [p[0] for p in _FIG_24_4_AD_PTS]
    ys = [p[1] for p in _FIG_24_4_AD_PTS]
    ax.plot_curve(
        xs, ys, color=S.DEMAND_BLUE, width=2.9,
        label="*AD*", label_at="start", label_offset=(0.0, -16.0),
        label_anchor="middle", label_size=14.0,
    )
    for x, y in _FIG_24_4_AD_PTS:
        ax.point(x, y, color=S.DEMAND_BLUE, radius=4.6)

    c.add_callout(
        262.0, 210.0,
        "*AD* 向右下方倾斜的三大原因：\n① 财富效应（实际购买力下降）\n② 利率效应（利率上升抑制投资）\n③ 国外价格效应（净出口减少）",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.TEXT_DARK,
        font_size=11.5,
        anchor="center",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_002.svg")


# =============================================================================
# 3. Figure 24.5: The AD/AS Curves from Table 24.1 (CNX_Econ3e_C24_016)
# =============================================================================

def gen_fig_24_5_table24_1() -> Path:
    c = S.EconCanvas(
        width=800,
        height=540,
        title="表 24.1 对应的 AD/AS 曲线",
        subtitle="按表 24.1 数据绘制：*AD* 与 *AS* 相交于短期均衡点（价格水平 = 130，实际产出 = $680）",
    )
    ax = c.add_axes(
        104, 86, 636, 362,
        xlim=(550, 825),
        ylim=(88, 188),
        xlabel="实际产出（不变价美元）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[600, 650, 700, 750, 800],
        y_ticks=[100, 110, 120, 130, 140, 150, 160, 170, 180],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )
    ax.draw_axis_break("x", frac=0.09)
    ax.draw_axis_break("y", frac=0.065)

    ad_pts = [(700, 110), (690, 120), (680, 130), (670, 140), (660, 150), (650, 160), (640, 170)]
    as_pts = [(600, 110), (640, 120), (680, 130), (720, 140), (740, 150), (760, 160), (770, 170)]

    # Equilibrium dashed drop lines at (680, 130)
    ax.drop_lines(
        680, 130, to_x=True, to_y=True,
        color=S.ACCENT_PURPLE, dash="5,4", width=1.4,
    )

    ax.plot_curve(
        [p[0] for p in ad_pts], [p[1] for p in ad_pts],
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*", label_at="end", label_offset=(-18.0, 14.0),
        label_anchor="end", label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in as_pts], [p[1] for p in as_pts],
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*AS*", label_at="end", label_offset=(-24.0, 16.0),
        label_anchor="end", label_size=14.0,
    )

    for x, y in ad_pts:
        ax.point(x, y, color=S.DEMAND_BLUE, radius=4.5)
    for x, y in as_pts:
        ax.point(x, y, color=S.SUPPLY_CRIMSON, radius=4.5)

    # Equilibrium highlight
    ax.point(680, 130, color=S.PRIMARY_NAVY, radius=5.8)
    ax.callout(
        target_data=(684, 128.5),
        box_data=(758, 115.0),
        text="宏观均衡点\n实际产出 = $680\n价格水平 = 130",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        arrow_color_key="amber",
        font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_016.svg")


# =============================================================================
# 4. Figure 24.6: Aggregate Supply and Aggregate Demand (CNX_Econ3e_C24_003)
# =============================================================================

def gen_fig_24_6_adas_equilibrium() -> Path:
    c = S.EconCanvas(
        width=820,
        height=520,
        title="总供给与总需求均衡",
        subtitle="总供给（*AS*）与总需求（*AD*）相交于均衡点 *E*（价格水平 = 90，实际 GDP = 8,800）",
    )
    ax = c.add_axes(
        106, 86, 650, 344,
        xlim=(6000, 10250),
        ylim=(75, 128),
        xlabel="实际 GDP（十亿美元，不变价）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[6000, 7000, 8000, 9000, 10000],
        y_ticks=[75, 85, 95, 105, 115, 125],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )

    # Vertical Potential GDP line at 9,500
    ax.plot_vline(
        9500, y_min=75, y_max=125.5,
        color=S.ACCENT_TEAL, width=2.4,
        label="潜在 GDP", label_at="end",
        label_offset=(0.0, -14.0), label_anchor="middle", label_size=13.0,
    )

    # Dashed guides for equilibrium E (8800, 90)
    ax.drop_lines(8800, 90, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)

    # AS and AD curves
    ax.plot_curve(
        [p[0] for p in _FIG_24_3_AS_PTS], [p[1] for p in _FIG_24_3_AS_PTS],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*AS*", label_at="end", label_offset=(12.0, 2.0), label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in _FIG_24_4_AD_PTS], [p[1] for p in _FIG_24_4_AD_PTS],
        color=S.DEMAND_BLUE, width=2.8,
        label="*AD*", label_at="start", label_offset=(-14.0, 6.0),
        label_anchor="end", label_size=14.0,
    )
    for x, y in _FIG_24_3_AS_PTS:
        ax.point(x, y, color=S.SUPPLY_CRIMSON, radius=4.3)
    for x, y in _FIG_24_4_AD_PTS:
        ax.point(x, y, color=S.DEMAND_BLUE, radius=4.3)

    # Equilibrium point E
    ax.point(8800, 90, label="*E*", offset=(14.0, 1.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.8, font_size=14.5)

    ax.callout(
        target_data=(8745, 90.8),
        box_data=(7480, 100.5),
        text="均衡点 *E*\n价格水平 = 90\n实际 GDP = 8,800",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        arrow_color_key="amber",
        font_size=12.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_003.svg")


# =============================================================================
# 5. Figure 24.7: Shifts in Aggregate Supply (CNX_Econ3e_C24_013)
# =============================================================================

def gen_fig_24_7_as_shifts() -> Path:
    c = S.EconCanvas(
        width=1060,
        height=550,
        title="总供给曲线的移动",
        subtitle="生产率提高推动 *SRAS* 与 *LRAS* 同步右移，提高产出并缓解通胀压力（a）；关键投入品涨价使 *SRAS* 左移，推高物价并压缩产出（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=80, margin_right=40,
        margin_top=108, margin_bottom=78,
        h_gap=88,
    )

    # --- Panel (a): Productivity growth shifts AS to the right ---
    ax1 = c.add_axes(
        *boxes[0], xlim=(0.0, 10.4), ylim=(0.0, 10.4),
        xlabel="实际 GDP", ylabel="价格水平",
        panel_title="(a) 生产率增长使总供给右移",
        panel_title_offset_y=-28.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    sras0 = lambda x: _j_sras(x, x_shift=0.0, y_shift=1.40)
    sras1 = lambda x: _j_sras(x, x_shift=0.85, y_shift=0.70)
    sras2 = lambda x: _j_sras(x, x_shift=1.70, y_shift=0.00)
    ad_a = lambda x: 9.00 - 1.32 * (x - 4.0) + 0.055 * ((x - 4.0) ** 2)

    y0 = _solve_x(ad_a, sras0, 3.0, 8.5)
    p0 = sras0(y0)
    y1 = _solve_x(ad_a, sras1, 3.5, 9.0)
    p1 = sras1(y1)
    y2 = _solve_x(ad_a, sras2, 4.0, 9.5)
    p2 = sras2(y2)
    assert y1 - y0 >= 0.55 and y2 - y1 >= 0.55, f"Y spacing tight: {y0:.2f}, {y1:.2f}, {y2:.2f}"
    assert p0 - p1 >= 0.65 and p1 - p2 >= 0.65, f"P spacing tight: {p0:.2f}, {p1:.2f}, {p2:.2f}"

    # Three vertical LRAS lines (staggered label heights slightly for crisp separation)
    lras_xs = [7.65, 8.50, 9.35]
    lras_labels = ["*LRAS*_{0}", "*LRAS*_{1}", "*LRAS*_{2}"]
    lras_offsets = [(-8.0, -14.0), (0.0, -28.0), (8.0, -14.0)]
    for lx, ll, loff in zip(lras_xs, lras_labels, lras_offsets):
        ax1.plot_vline(
            lx, y_min=0.0, y_max=9.75,
            color=S.ACCENT_TEAL, width=1.9,
            label=ll, label_at="end", label_offset=loff,
            label_anchor="middle", label_size=10.5,
        )

    # Drop lines
    for yv, pv, yl, pl in [
        (y0, p0, "*Y*_{0}", "*P*_{0}"),
        (y1, p1, "*Y*_{1}", "*P*_{1}"),
        (y2, p2, "*Y*_{2}", "*P*_{2}"),
    ]:
        ax1.drop_lines(
            yv, pv, to_x=True, to_y=True,
            x_label=yl, y_label=pl,
            color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
            dash="5,4", width=1.3,
            x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
            font_size=12.0,
        )

    # SRAS0, SRAS1, SRAS2 capped cleanly inside plot at y=9.55
    ax1.plot_function(
        sras0, 1.30, _solve_y(sras0, 9.55, 4.0, 10.0), n=110,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.4,
        label="*SRAS*_{0}", label_at="start", label_offset=(-4.0, -13.0),
        label_anchor="start", label_size=11.5, label_color=S.SUPPLY_CRIMSON,
    )
    ax1.plot_function(
        sras1, 1.80, _solve_y(sras1, 9.55, 4.0, 10.5), n=110,
        color=S.SUPPLY_CRIMSON, width=2.6, opacity=0.80,
        label="*SRAS*_{1}", label_at="start", label_offset=(-4.0, -13.0),
        label_anchor="start", label_size=11.5,
    )
    ax1.plot_function(
        sras2, 2.30, _solve_y(sras2, 9.55, 5.0, 11.0), n=110,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*SRAS*_{2}", label_at="start", label_offset=(-4.0, -13.0),
        label_anchor="start", label_size=11.5,
    )

    # AD
    ax1.plot_function(
        ad_a, 4.15, 8.70, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*", label_at="start", label_offset=(-10.0, 4.0),
        label_anchor="end", label_size=13.5,
    )

    # Rightward shift arrows between SRAS curves
    ax1.shift_arrow(6.75, 5.75, 7.65, 5.75, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=1.9)
    ax1.shift_arrow(7.85, 6.45, 8.75, 6.45, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=1.9)

    # Equilibria E0, E1, E2
    ax1.point(y0, p0, label="*E*_{0}", offset=(-10.0, 12.0), anchor="end", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax1.point(y1, p1, label="*E*_{1}", offset=(11.0, -6.0), anchor="start", color=S.SUPPLY_CRIMSON, radius=4.8, font_size=12.5)
    ax1.point(y2, p2, label="*E*_{2}", offset=(11.0, -4.0), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=12.5)

    # --- Panel (b): Higher prices for key inputs shifts AS to the left ---
    ax2 = c.add_axes(
        *boxes[1], xlim=(0.0, 10.4), ylim=(0.0, 10.4),
        xlabel="实际 GDP", ylabel="价格水平",
        panel_title="(b) 关键投入品价格上涨使总供给左移",
        panel_title_offset_y=-28.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    sras0_b = lambda x: _j_sras(x, x_shift=1.20, y_shift=-0.10)
    sras1_b = lambda x: _j_sras(x, x_shift=0.10, y_shift=0.55)
    ad_b = lambda x: 9.10 - 1.38 * (x - 4.2) + 0.055 * ((x - 4.2) ** 2)

    y0_b = _solve_x(ad_b, sras0_b, 3.5, 9.5)
    p0_b = sras0_b(y0_b)
    y1_b = _solve_x(ad_b, sras1_b, 3.0, 9.0)
    p1_b = sras1_b(y1_b)
    assert y0_b - y1_b >= 0.65 and p1_b - p0_b >= 0.70

    # Vertical LRAS
    ax2.plot_vline(
        8.60, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.2,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=12.5,
    )

    ax2.drop_lines(
        y0_b, p0_b, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.35,
        x_label_offset=(2.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )
    ax2.drop_lines(
        y1_b, p1_b, to_x=True, to_y=True,
        x_label="*Y*_{1}", y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.35,
        x_label_offset=(-2.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )

    ax2.plot_function(
        sras0_b, 2.80, _solve_y(sras0_b, 9.55, 5.0, 11.0), n=110,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.5,
        label="*SRAS*_{0}", label_at="start", label_offset=(-8.0, 10.0),
        label_anchor="end", label_size=12.0, label_color=S.SUPPLY_CRIMSON,
    )
    ax2.plot_function(
        sras1_b, 2.15, _solve_y(sras1_b, 9.55, 4.0, 10.5), n=110,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*SRAS*_{1}", label_at="start", label_offset=(-8.0, -6.0),
        label_anchor="end", label_size=12.0,
    )
    ax2.plot_function(
        ad_b, 4.35, 9.05, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*", label_at="start", label_offset=(-10.0, 4.0),
        label_anchor="end", label_size=13.5,
    )

    ax2.shift_arrow(8.45, 5.55, 7.35, 5.55, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.0)

    ax2.point(y0_b, p0_b, label="*E*_{0}", offset=(11.0, 4.0), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax2.point(y1_b, p1_b, label="*E*_{1}", offset=(10.0, -10.0), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_013.svg")


# =============================================================================
# 6. Figure 24.8: Shifts in Aggregate Demand (CNX_Econ3e_C24_014)
# =============================================================================

def gen_fig_24_8_ad_shifts() -> Path:
    c = S.EconCanvas(
        width=1060,
        height=540,
        title="总需求曲线的移动",
        subtitle="消费者与企业信心增强或扩张性政策使 *AD* 右移，推高产出与物价（a）；信心减弱或紧缩政策使 *AD* 左移，压低产出与物价（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=80, margin_right=40,
        margin_top=106, margin_bottom=78,
        h_gap=88,
    )

    sras_fn = lambda x: _j_sras(x, x_shift=0.35, y_shift=0.10)
    ad_left = lambda x: _ad_curve(x, x_shift=-1.55)
    ad_right = lambda x: _ad_curve(x, x_shift=1.05)

    yl = _solve_x(ad_left, sras_fn, 1.5, 8.5)
    pl = sras_fn(yl)
    yr = _solve_x(ad_right, sras_fn, 3.0, 9.0)
    pr = sras_fn(yr)
    assert yr - yl >= 0.70 and pr - pl >= 0.95, f"24.8 tight: dy={yr-yl:.2f}, dp={pr-pl:.2f}"

    # --- Panel (a): AD shifts right ---
    ax1 = c.add_axes(
        *boxes[0], xlim=(0.0, 10.4), ylim=(0.0, 10.4),
        xlabel="实际 GDP", ylabel="价格水平",
        panel_title="(a) 总需求向右移动",
        panel_title_offset_y=-26.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    ax1.plot_vline(
        8.25, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.2,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=12.5,
    )
    ax1.drop_lines(
        yl, pl, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )
    ax1.drop_lines(
        yr, pr, to_x=True, to_y=True,
        x_label="*Y*_{1}", y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )

    x_sras_top_8 = _solve_y(sras_fn, 9.45, 5.0, 10.0)
    ax1.plot_function(
        sras_fn, 0.85, x_sras_top_8, n=120,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*SRAS*", label_at="end", label_offset=(10.0, 6.0), label_size=12.5,
    )
    ax1.plot_function(
        ad_left, 2.30, 6.85, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*AD*_{0}", label_at="end", label_offset=(2.0, 14.0),
        label_anchor="middle", label_size=12.5, label_color=S.DEMAND_BLUE,
    )
    ax1.plot_function(
        ad_right, 4.85, 9.25, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*_{1}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=12.5,
    )

    ax1.shift_arrow(3.55, 7.15, 5.45, 7.15, color=S.DEMAND_BLUE, arrow_key="blue", width=1.9)
    ax1.shift_arrow(4.05, 6.10, 5.95, 6.10, color=S.DEMAND_BLUE, arrow_key="blue", width=1.9)

    ax1.point(yl, pl, label="*E*_{0}", offset=(11.0, 4.0), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax1.point(yr, pr, label="*E*_{1}", offset=(11.0, 2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    # --- Panel (b): AD shifts left ---
    ax2 = c.add_axes(
        *boxes[1], xlim=(0.0, 10.4), ylim=(0.0, 10.4),
        xlabel="实际 GDP", ylabel="价格水平",
        panel_title="(b) 总需求向左移动",
        panel_title_offset_y=-26.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    ax2.plot_vline(
        8.25, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.2,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=12.5,
    )
    ax2.drop_lines(
        yr, pr, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )
    ax2.drop_lines(
        yl, pl, to_x=True, to_y=True,
        x_label="*Y*_{1}", y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )

    ax2.plot_function(
        sras_fn, 0.85, x_sras_top_8, n=120,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*SRAS*", label_at="end", label_offset=(10.0, 6.0), label_size=12.5,
    )
    ax2.plot_function(
        ad_right, 4.85, 9.25, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*AD*_{0}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=12.5, label_color=S.DEMAND_BLUE,
    )
    ax2.plot_function(
        ad_left, 2.30, 6.85, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*_{1}", label_at="end", label_offset=(2.0, 14.0),
        label_anchor="middle", label_size=12.5,
    )

    ax2.shift_arrow(5.45, 7.15, 3.55, 7.15, color=S.DEMAND_BLUE, arrow_key="blue", width=1.9)
    ax2.shift_arrow(5.95, 6.10, 4.05, 6.10, color=S.DEMAND_BLUE, arrow_key="blue", width=1.9)

    ax2.point(yr, pr, label="*E*_{0}", offset=(11.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax2.point(yl, pl, label="*E*_{1}", offset=(11.0, 4.0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_014.svg")


# =============================================================================
# 7. Figure 24.9: Recession and Full Employment in AD/AS (CNX_Econ3e_C24_008)
# =============================================================================

def gen_fig_24_9_recession_full_emp() -> Path:
    c = S.EconCanvas(
        width=800,
        height=540,
        title="AD/AS 模型中的衰退与充分就业",
        subtitle="均衡 *E*_{0}（*Y*_{0}）远离潜在 GDP 线（*LRAS*），表示经济处于衰退；均衡 *E*_{1}（*Y*_{1}）临近 *LRAS*，接近充分就业",
    )
    ax = c.add_axes(
        98, 92, 636, 356,
        xlim=(0.0, 10.4),
        ylim=(0.0, 10.4),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-52.0, xlabel_offset_y=48.0,
    )

    sras_fn = lambda x: _j_sras(x, x_shift=0.30, y_shift=0.05)
    ad0 = lambda x: _ad_curve(x, x_shift=-0.75)
    ad1 = lambda x: _ad_curve(x, x_shift=1.80)

    y0 = _solve_x(ad0, sras_fn, 2.0, 8.0)
    p0 = sras_fn(y0)
    y1 = _solve_x(ad1, sras_fn, 4.5, 9.0)
    p1 = sras_fn(y1)

    ax.plot_vline(
        8.25, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.4,
        label="*LRAS*（潜在 GDP）", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=12.5,
    )

    ax.drop_lines(
        y0, p0, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.0,
    )
    ax.drop_lines(
        y1, p1, to_x=True, to_y=True,
        x_label="*Y*_{1}", y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.0,
    )

    ax.plot_function(
        sras_fn, 0.65, _solve_y(sras_fn, 9.40, 5.0, 10.0), n=120,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="*SRAS*", label_at="end", label_offset=(12.0, 6.0), label_size=13.5,
    )
    ax.plot_function(
        ad0, 3.05, 7.40, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{0}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=13.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, 5.55, 9.75, n=100,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=13.0,
    )

    ax.shift_arrow(4.15, 7.25, 6.25, 7.25, color=S.DEMAND_BLUE, arrow_key="blue", width=2.1)

    ax.point(y0, p0, label="*E*_{0}", offset=(-14.0, -14.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(y1, p1, label="*E*_{1}", offset=(-14.0, -10.0), anchor="end", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    # Clear pedagogical badges cleanly in open whitespace (zero curve collision)
    ax.badge(2.85, 4.15, "衰退期\n（远离潜在 GDP）", bg=S.PALETTE["crimson_pale"], border=S.SUPPLY_CRIMSON, color=S.SUPPLY_CRIMSON, font_size=11.0)
    ax.badge(4.65, 8.75, "接近充分就业\n（低失业率）", bg=S.PALETTE["teal_pale"], border=S.ACCENT_TEAL, color=S.ACCENT_TEAL, font_size=11.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_008.svg")


# =============================================================================
# 8. Figure 24.10: Sources of Inflationary Pressure (CNX_Econ3e_C24_015)
# =============================================================================

def gen_fig_24_10_inflation_sources() -> Path:
    c = S.EconCanvas(
        width=1060,
        height=540,
        title="AD/AS 模型中通货膨胀压力的来源",
        subtitle="接近潜在 GDP 时 *AD* 右移大幅推高物价水平（a）；*SRAS* 左移在减少实际 GDP 的同时推高物价水平（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=80, margin_right=40,
        margin_top=106, margin_bottom=78,
        h_gap=88,
    )

    # --- Panel (a): Inflationary pressure from a shift in AD ---
    ax1 = c.add_axes(
        *boxes[0], xlim=(0.0, 10.4), ylim=(0.0, 10.4),
        xlabel="实际 GDP", ylabel="价格水平",
        panel_title="(a) 总需求移动引发的通货膨胀压力",
        panel_title_offset_y=-26.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    sras_a = lambda x: _j_sras(x, x_shift=0.35, y_shift=0.05)
    ad0_a = lambda x: _ad_curve(x, x_shift=-1.40)
    ad1_a = lambda x: _ad_curve(x, x_shift=2.45)

    lras_a = 7.35
    y0_a = _solve_x(ad0_a, sras_a, 1.5, 8.0)
    p0_a = sras_a(y0_a)
    y1_a = _solve_x(ad1_a, sras_a, 5.0, 9.2)
    p1_a = sras_a(y1_a)
    # Match original Figure 24.10(a): Y0 < LRAS < Y1, large jump in P0 -> P1!
    assert y0_a < lras_a - 0.70 and y1_a > lras_a + 0.30, f"24.10a: y0={y0_a:.2f}, lras={lras_a:.2f}, y1={y1_a:.2f}"
    assert p1_a - p0_a >= 1.80, f"24.10a dp={p1_a-p0_a:.2f}"

    ax1.plot_vline(
        lras_a, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.2,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=12.5,
    )
    ax1.drop_lines(
        y0_a, p0_a, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )
    ax1.drop_lines(
        y1_a, p1_a, to_x=True, to_y=True,
        x_label="*Y*_{1}", y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )

    ax1.plot_function(
        sras_a, 0.70, _solve_y(sras_a, 9.30, 5.0, 10.0), n=120,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*SRAS*", label_at="end", label_offset=(10.0, 4.0), label_size=12.5,
    )
    ax1.plot_function(
        ad0_a, 2.85, 7.05, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*AD*_{0}", label_at="start", label_offset=(-8.0, -8.0),
        label_anchor="end", label_size=12.5, label_color=S.DEMAND_BLUE,
    )
    ax1.plot_function(
        ad1_a, 6.10, 9.85, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*_{1}", label_at="start", label_offset=(-10.0, -4.0),
        label_anchor="end", label_size=12.5,
    )

    ax1.shift_arrow(4.05, 7.35, 6.25, 7.35, color=S.DEMAND_BLUE, arrow_key="blue", width=1.9)

    ax1.point(y0_a, p0_a, label="*E*_{0}", offset=(11.0, 4.0), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax1.point(y1_a, p1_a, label="*E*_{1}", offset=(11.0, 2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    # --- Panel (b): Inflationary pressure from a shift in AS ---
    ax2 = c.add_axes(
        *boxes[1], xlim=(0.0, 10.4), ylim=(0.0, 10.4),
        xlabel="实际 GDP", ylabel="价格水平",
        panel_title="(b) 总供给移动引发的通货膨胀压力",
        panel_title_offset_y=-26.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    sras0_b = lambda x: _j_sras(x, x_shift=1.15, y_shift=-0.20)
    sras1_b = lambda x: _j_sras(x, x_shift=0.05, y_shift=0.45)
    ad_b = lambda x: 9.05 - 1.38 * (x - 4.0) + 0.055 * ((x - 4.0) ** 2)

    y0_b = _solve_x(ad_b, sras0_b, 3.0, 9.2)
    p0_b = sras0_b(y0_b)
    y1_b = _solve_x(ad_b, sras1_b, 2.5, 8.8)
    p1_b = sras1_b(y1_b)
    assert y0_b - y1_b >= 0.65 and p1_b - p0_b >= 0.70

    ax2.plot_vline(
        8.25, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.2,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=12.5,
    )
    ax2.drop_lines(
        y0_b, p0_b, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(2.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )
    ax2.drop_lines(
        y1_b, p1_b, to_x=True, to_y=True,
        x_label="*Y*_{1}", y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(-2.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )

    ax2.plot_function(
        sras0_b, 1.80, _solve_y(sras0_b, 9.35, 5.0, 10.5), n=110,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.5,
        label="*SRAS*_{0}", label_at="end", label_offset=(8.0, 12.0),
        label_anchor="start", label_size=11.8, label_color=S.SUPPLY_CRIMSON,
    )
    ax2.plot_function(
        sras1_b, 1.15, _solve_y(sras1_b, 9.35, 4.0, 10.0), n=110,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*SRAS*_{1}", label_at="end", label_offset=(-8.0, 8.0),
        label_anchor="end", label_size=11.8,
    )
    ax2.plot_function(
        ad_b, 4.05, 8.85, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*", label_at="start", label_offset=(-10.0, 4.0),
        label_anchor="end", label_size=13.5,
    )

    ax2.shift_arrow(8.90, 7.20, 7.95, 7.20, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=1.9)

    ax2.point(y0_b, p0_b, label="*E*_{0}", offset=(11.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax2.point(y1_b, p1_b, label="*E*_{1}", offset=(10.0, -10.0), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_015.svg")


# =============================================================================
# 9. Figure 24.11: Keynes, Neoclassical, and Intermediate Zones
# (CNX_Econ3e_C24_011)
# =============================================================================

def gen_fig_24_11_three_zones() -> Path:
    c = S.EconCanvas(
        width=840,
        height=540,
        title="总供给曲线的凯恩斯区域、中间区域与新古典区域",
        subtitle="凯恩斯区域中 *AD* 主要决定产出；中间区域中 *AD* 同时影响产出与物价；新古典区域中 *AD* 主要影响价格水平",
    )
    ax = c.add_axes(
        96, 92, 686, 356,
        xlim=(0.0, 11.2),
        ylim=(0.0, 10.4),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-50.0, xlabel_offset_y=48.0,
    )

    # Smooth J-shaped SRAS crossing LRAS at (yn, pn) near top right
    sras_fn = lambda x: 2.30 + 0.032 * math.exp(0.76 * (x - 1.0))

    # Three AD curves hitting the Keynesian, Intermediate, and Neoclassical zones
    ad_k = lambda x: 6.20 - 1.75 * (x - 1.65) + 0.14 * ((x - 1.65) ** 2)
    ad_i = lambda x: 7.75 - 1.75 * (x - 5.10) + 0.14 * ((x - 5.10) ** 2)
    ad_n = lambda x: 9.80 - 1.75 * (x - 6.75) + 0.14 * ((x - 6.75) ** 2)

    yk = _solve_x(ad_k, sras_fn, 1.5, 6.0)
    pk = sras_fn(yk)
    yi = _solve_x(ad_i, sras_fn, 4.0, 8.5)
    pi = sras_fn(yi)
    yn = _solve_x(ad_n, sras_fn, 6.0, 9.5)
    pn = sras_fn(yn)

    # Vertical LRAS passing straight through (yn, pn)
    ax.plot_vline(
        yn, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.3,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=13.0,
    )

    # Drop lines for Pk/Yk, Pi/Yi, Pn/Yn
    ax.drop_lines(
        yk, pk, to_x=True, to_y=True,
        x_label="*Y*_{k}", y_label="*P*_{k}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax.drop_lines(
        yi, pi, to_x=True, to_y=True,
        x_label="*Y*_{i}", y_label="*P*_{i}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax.drop_lines(
        yn, pn, to_x=False, to_y=True,
        y_label="*P*_{n}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    # Yn tick label at foot of LRAS
    c.add_text(
        ax.tx(yn), ax.y0 + ax.h + 18.0, "*Y*_{n}",
        font_size=12.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle", layer="ui",
    )

    # SRAS curve capped cleanly inside plot at y=9.45
    ax.plot_function(
        sras_fn, 1.35, _solve_y(sras_fn, 9.45, 5.0, 10.5), n=130,
        color=S.SUPPLY_CRIMSON, width=3.1,
        label="*SRAS*", label_at="end", label_offset=(12.0, 4.0), label_size=13.5,
    )

    # Three AD curves
    ax.plot_function(
        ad_k, 2.05, 5.15, n=90,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{k}", label_at="start", label_offset=(-4.0, -14.0),
        label_anchor="middle", label_size=13.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad_i, 5.20, 8.00, n=90,
        color=S.DEMAND_BLUE, width=2.7, opacity=0.85,
        label="*AD*_{i}", label_at="start", label_offset=(-4.0, -14.0),
        label_anchor="middle", label_size=13.0,
    )
    ax.plot_function(
        ad_n, 6.75, 9.65, n=90,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*_{n}", label_at="start", label_offset=(-4.0, -14.0),
        label_anchor="middle", label_size=13.0,
    )

    # Equilibria Ek, Ei, En
    ax.point(yk, pk, label="*E*_{k}", offset=(-14.0, 14.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(yi, pi, label="*E*_{i}", offset=(-14.0, -12.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(yn, pn, label="*E*_{n}", offset=(-14.0, 10.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)

    # Zone badges in crisp open areas right beside each equilibrium
    ax.badge(yk + 1.95, pk - 0.65, "凯恩斯区域", bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, color=S.DEMAND_BLUE, font_size=11.5)
    ax.badge(yi + 1.85, pi - 0.10, "中间区域", bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, color=S.HIGHLIGHT_AMBER, font_size=11.5)
    ax.badge(yn + 1.55, pn + 0.15, "新古典区域", bg=S.PALETTE["teal_pale"], border=S.ACCENT_TEAL, color=S.ACCENT_TEAL, font_size=11.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C24_011.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_24_3_as_curve(),
        gen_fig_24_4_ad_curve(),
        gen_fig_24_5_table24_1(),
        gen_fig_24_6_adas_equilibrium(),
        gen_fig_24_7_as_shifts(),
        gen_fig_24_8_ad_shifts(),
        gen_fig_24_9_recession_full_emp(),
        gen_fig_24_10_inflation_sources(),
        gen_fig_24_11_three_zones(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
