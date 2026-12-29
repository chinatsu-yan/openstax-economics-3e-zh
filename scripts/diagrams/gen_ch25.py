# -*- coding: utf-8 -*-
"""
Chapter 25 (The Keynesian Perspective)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 6 Chapter 25 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C25_031.svg  (Figure 25.3: The Keynesian AD/AS Model)
  2. CNX_Econ3e_C25_024.svg  (Figure 25.4: Sticky Prices and Falling Demand in Labor & Goods Markets)
  3. CNX_Econ3e_C25_035.svg  (Figure 25.6: A Keynesian Perspective of Recession)
  4. CNX_Econ3e_C25_034.svg  (Figure 25.7: Keynes, Neoclassical, and Intermediate Zones)
  5. CNX_Econ3e_C25_006.svg  (Figure 25.8: A Keynesian Phillips Curve Tradeoff)
  6. CNX_Econ2e_C25_010.svg  (Figure 25.11: Fighting Recession and Inflation with Keynesian Policy)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Callable, List

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
MEDIA_ZH = PROJECT_ROOT / "media_zh"
sys.path.insert(0, str(SCRIPT_DIR))

import style as S


def _solve_x(
    f1: Callable[[float], float],
    f2: Callable[[float], float],
    lo: float = 0.2,
    hi: float = 10.5,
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
    hi: float = 10.8,
) -> float:
    return _solve_x(fn, lambda _: target_y, lo=lo, hi=hi)


def _keynesian_ad(x: float, x_shift: float = 0.0) -> float:
    """Convex downward-sloping AD curve matching Figures 25.3 and 25.6."""
    u = x - x_shift
    return 0.65 + 4.35 / (u - 2.35)


# =============================================================================
# 1. Figure 25.3: The Keynesian AD/AS Model (CNX_Econ3e_C25_031)
# =============================================================================

def gen_fig_25_3_keynesian_adas() -> Path:
    c = S.EconCanvas(
        width=820,
        height=510,
        title="凯恩斯主义 AD/AS 模型",
        subtitle="在低于潜在产出 *Y*_{p} 时 *SRAS* 呈水平，达到 *Y*_{p} 后转为垂直；*AD* 下降只减少产出而不降低价格水平",
    )
    ax = c.add_axes(
        96, 86, 660, 340,
        xlim=(0.0, 10.2),
        ylim=(0.0, 10.2),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-52.0, xlabel_offset_y=46.0,
    )

    p0 = 4.35
    yp = 6.95
    y1 = 3.55

    # AD0 passes cleanly through (yp, p0); AD1 passes cleanly through (y1, p0)
    # Solve shift for _keynesian_ad(u) = p0 => 4.35 / (u - 2.35) = 3.70 => u = 3.5257
    u_at_p0 = 2.35 + 4.35 / (p0 - 0.65)
    ad0 = lambda x: _keynesian_ad(x, x_shift=yp - u_at_p0)
    ad1 = lambda x: _keynesian_ad(x, x_shift=y1 - u_at_p0)

    # Vertical dashed drop lines to Y1 and Yp
    ax.drop_lines(
        y1, p0, to_x=True, to_y=False,
        x_label="*Y*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), font_size=13.0,
    )
    ax.drop_lines(
        yp, p0, to_x=True, to_y=False,
        x_label="*Y*_{p}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), font_size=13.0,
    )
    # P0 tick label on Y-axis
    c.add_text(
        ax.x0 - 12.0, ax.ty(p0), "*P*_{0}",
        font_size=13.0, color=S.PRIMARY_NAVY, weight="700", anchor="end", layer="ui",
    )

    # Signature backward-L Keynesian SRAS curve: horizontal (0 -> Yp) at P0, then vertical at Yp
    ax.plot_curve(
        [0.0, yp, yp], [p0, p0, 8.75],
        color=S.SUPPLY_CRIMSON, width=3.2,
        label="*SRAS*", label_at="end", label_offset=(0.0, -16.0),
        label_anchor="middle", label_size=14.0,
    )

    # AD0 (right) and AD1 (left)
    x0_start = _solve_y(ad0, 7.65, yp - 1.0, yp)
    x1_start = _solve_y(ad1, 7.65, y1 - 1.0, y1)
    ax.plot_function(
        ad0, x0_start, 9.75, n=110,
        color=S.DEMAND_BLUE_LIGHT, width=2.7,
        label="*AD*_{0}", label_at="start", label_offset=(-8.0, -12.0),
        label_anchor="end", label_size=13.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, x1_start, 6.45, n=110,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="start", label_offset=(-4.0, -14.0),
        label_anchor="middle", label_size=13.5,
    )

    # Leftward shift arrow
    ax.shift_arrow(5.75, 6.20, 4.15, 6.20, color=S.DEMAND_BLUE, arrow_key="blue", width=2.1)

    ax.point(yp, p0, color=S.PRIMARY_NAVY, radius=5.0)
    ax.point(y1, p0, color=S.DEMAND_BLUE, radius=5.0)

    # Clean explanatory callout in open bottom-left whitespace below horizontal SRAS
    ax.badge(
        1.78, 2.15,
        "低于 *Y*_{p}：工资与价格黏性\n产出变动而物价不变",
        bg=S.PALETTE["crimson_pale"], border=S.SUPPLY_CRIMSON, color=S.SUPPLY_CRIMSON, font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_031.svg")


# =============================================================================
# 2. Figure 25.4: Sticky Prices and Falling Demand in Labor and Goods Markets
# (CNX_Econ3e_C25_024)
# =============================================================================

def gen_fig_25_4_sticky_labor_goods() -> Path:
    c = S.EconCanvas(
        width=1040,
        height=535,
        title="劳动力市场与商品市场中的黏性价格与需求下降",
        subtitle="当需求从 *D*_{0} 左移至 *D*_{1} 且工资或价格未能及时下降时，劳动力市场产生失业（a），商品市场产生超额供给（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=80, margin_right=36,
        margin_top=104, margin_bottom=78,
        h_gap=90,
    )

    # --- Panel (a): Sticky wages in the labor market ---
    ax1 = c.add_axes(
        *boxes[0], xlim=(0.0, 10.0), ylim=(0.0, 10.2),
        xlabel="劳动", ylabel="工资",
        panel_title="(a) 劳动力市场中的黏性工资",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    sa = lambda x: 1.40 + 0.25 * (x - 0.8) + 0.088 * ((x - 0.8) ** 2)
    d0a = lambda x: 9.20 - 1.38 * (x - 3.6) + 0.068 * ((x - 3.6) ** 2)
    d1a = lambda x: d0a(x + 2.75)

    q0_a = _solve_x(d0a, sa, 3.0, 9.0)
    w0_a = sa(q0_a)
    q1_a = _solve_y(d1a, w0_a, 1.0, q0_a)
    assert q0_a - q1_a >= 2.2

    ax1.drop_lines(
        q0_a, w0_a, to_x=True, to_y=True,
        x_label="*Q*_{0}", y_label="*W*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax1.drop_lines(
        q1_a, w0_a, to_x=True, to_y=False,
        x_label="*Q*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), font_size=12.5,
    )

    ax1.plot_function(
        sa, 0.90, 9.25, n=110,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{0}", label_at="end", label_offset=(6.0, -4.0), label_size=13.0,
    )
    ax1.plot_function(
        d0a, 3.60, 9.25, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*D*_{0}", label_at="end", label_offset=(6.0, 10.0), label_size=13.0,
        label_color=S.DEMAND_BLUE,
    )
    ax1.plot_function(
        d1a, 1.75, 7.20, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(8.0, 6.0), label_size=13.0,
    )

    ax1.shift_arrow(7.45, 3.45, 5.75, 3.45, color=S.DEMAND_BLUE, arrow_key="blue", width=1.9)

    # Bracket at W0 + 0.16 with label cleanly placed in open V-space above E0 (zero curve collision)
    ax1.bracket_x(
        q1_a, q0_a, w0_a + 0.16,
        label="",
        direction="up", depth_px=9.0,
        color=S.HIGHLIGHT_AMBER, font_size=11.5,
    )
    mid_qa = (q1_a + q0_a) / 2.0
    ax1.callout(
        target_data=(mid_qa, w0_a + 0.45),
        box_data=(mid_qa - 1.55, w0_a + 2.45),
        text="超额供给\n（失业）",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        arrow_color_key="amber",
        font_size=11.5,
    )

    ax1.point(q0_a, w0_a, label="*E*_{0}", offset=(12.0, 0.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax1.point(q1_a, w0_a, color=S.DEMAND_BLUE, radius=4.8)

    # --- Panel (b): Sticky prices in the goods market ---
    ax2 = c.add_axes(
        *boxes[1], xlim=(0.0, 10.0), ylim=(0.0, 10.2),
        xlabel="产出", ylabel="价格",
        panel_title="(b) 商品市场中的黏性价格",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=48.0,
    )

    sb = lambda x: 1.60 + 0.22 * (x - 0.8) + 0.088 * ((x - 0.8) ** 2)
    d0b = lambda x: 9.20 - 1.95 * (x - 4.7) + 0.085 * ((x - 4.7) ** 2)
    d1b = lambda x: d0b(x + 2.25)

    q0_b = _solve_x(d0b, sb, 3.5, 9.0)
    p0_b = sb(q0_b)
    q1_b = _solve_y(d1b, p0_b, 1.5, q0_b)
    assert q0_b - q1_b >= 1.9

    ax2.drop_lines(
        q0_b, p0_b, to_x=True, to_y=True,
        x_label="*Q*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax2.drop_lines(
        q1_b, p0_b, to_x=True, to_y=False,
        x_label="*Q*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), font_size=12.5,
    )

    ax2.plot_function(
        sb, 0.90, 9.20, n=110,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{0}", label_at="end", label_offset=(6.0, -4.0), label_size=13.0,
    )
    ax2.plot_function(
        d0b, 4.75, 8.65, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*D*_{0}", label_at="end", label_offset=(6.0, 10.0), label_size=13.0,
        label_color=S.DEMAND_BLUE,
    )
    ax2.plot_function(
        d1b, 2.95, 6.75, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(8.0, 2.0),
        label_anchor="start", label_size=13.0,
    )

    ax2.shift_arrow(7.40, 3.65, 5.75, 3.65, color=S.DEMAND_BLUE, arrow_key="blue", width=1.9)

    ax2.bracket_x(
        q1_b, q0_b, p0_b + 0.16,
        label="",
        direction="up", depth_px=9.0,
        color=S.HIGHLIGHT_AMBER, font_size=11.5,
    )
    mid_qb = (q1_b + q0_b) / 2.0
    ax2.callout(
        target_data=(mid_qb, p0_b + 0.45),
        box_data=(mid_qb - 2.30, p0_b + 2.40),
        text="超额供给",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        arrow_color_key="amber",
        font_size=11.5,
    )

    ax2.point(q0_b, p0_b, label="*E*_{0}", offset=(12.0, 0.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax2.point(q1_b, p0_b, color=S.DEMAND_BLUE, radius=4.8)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_024.svg")


# =============================================================================
# 3. Figure 25.6: A Keynesian Perspective of Recession (CNX_Econ3e_C25_035)
# =============================================================================

def gen_fig_25_6_keynesian_recession() -> Path:
    c = S.EconCanvas(
        width=820,
        height=510,
        title="凯恩斯主义视角下的经济衰退",
        subtitle="总需求由 *AD*_{0} 降至 *AD*_{1} 且价格黏性使 *SRAS* 在潜在 GDP 下方呈水平，均衡由 *E*_{0} 移至衰退点 *E*_{1}",
    )
    ax = c.add_axes(
        96, 86, 660, 340,
        xlim=(0.0, 10.2),
        ylim=(0.0, 10.2),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-52.0, xlabel_offset_y=46.0,
    )

    p0 = 4.55
    yp = 6.95
    y1 = 3.55

    u_at_p0 = 2.35 + 4.35 / (p0 - 0.65)
    ad0 = lambda x: _keynesian_ad(x, x_shift=yp - u_at_p0)
    ad1 = lambda x: _keynesian_ad(x, x_shift=y1 - u_at_p0)

    ax.drop_lines(
        y1, p0, to_x=True, to_y=False,
        x_label="*Y*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), font_size=13.0,
    )
    ax.drop_lines(
        yp, p0, to_x=True, to_y=False,
        x_label="*Y*_{p}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), font_size=13.0,
    )
    c.add_text(
        ax.x0 - 12.0, ax.ty(p0), "*P*_{0}",
        font_size=13.0, color=S.PRIMARY_NAVY, weight="700", anchor="end", layer="ui",
    )

    ax.plot_curve(
        [0.0, yp, yp], [p0, p0, 8.75],
        color=S.SUPPLY_CRIMSON, width=3.2,
        label="*SRAS*", label_at="end", label_offset=(0.0, -16.0),
        label_anchor="middle", label_size=14.0,
    )

    x0_start = _solve_y(ad0, 7.65, yp - 1.0, yp)
    x1_start = _solve_y(ad1, 7.65, y1 - 1.0, y1)
    ax.plot_function(
        ad0, x0_start, 9.75, n=110,
        color=S.DEMAND_BLUE_LIGHT, width=2.7,
        label="*AD*_{0}", label_at="start", label_offset=(-8.0, -12.0),
        label_anchor="end", label_size=13.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, x1_start, 6.45, n=110,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="start", label_offset=(-4.0, -14.0),
        label_anchor="middle", label_size=13.5,
    )

    ax.shift_arrow(5.75, 6.40, 4.15, 6.40, color=S.DEMAND_BLUE, arrow_key="blue", width=2.1)

    ax.point(yp, p0, label="*E*_{0}", offset=(14.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=14.0)
    ax.point(y1, p0, label="*E*_{1}", offset=(-14.0, 14.0), anchor="end", color=S.DEMAND_BLUE, radius=5.4, font_size=14.0)

    # Clear recessionary gap bracket above X-axis in open space
    ax.bracket_x(
        y1, yp, 0.95,
        label="衰退缺口（产出低于 *Y*_{p}）",
        direction="up", depth_px=8.0,
        color=S.HIGHLIGHT_AMBER, font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_035.svg")


# =============================================================================
# 4. Figure 25.7: Keynes, Neoclassical, and Intermediate Zones
# (CNX_Econ3e_C25_034)
# =============================================================================

def gen_fig_25_7_three_zones() -> Path:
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

    sras_fn = lambda x: 2.30 + 0.032 * math.exp(0.76 * (x - 1.0))

    ad_k = lambda x: 6.20 - 1.75 * (x - 1.65) + 0.14 * ((x - 1.65) ** 2)
    ad_i = lambda x: 7.75 - 1.75 * (x - 5.10) + 0.14 * ((x - 5.10) ** 2)
    ad_n = lambda x: 9.80 - 1.75 * (x - 6.75) + 0.14 * ((x - 6.75) ** 2)

    yk = _solve_x(ad_k, sras_fn, 1.5, 6.0)
    pk = sras_fn(yk)
    yi = _solve_x(ad_i, sras_fn, 4.0, 8.5)
    pi = sras_fn(yi)
    yn = _solve_x(ad_n, sras_fn, 6.0, 9.5)
    pn = sras_fn(yn)

    ax.plot_vline(
        yn, y_min=0.0, y_max=9.95,
        color=S.ACCENT_TEAL, width=2.3,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=13.0,
    )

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
    c.add_text(
        ax.tx(yn), ax.y0 + ax.h + 18.0, "*Y*_{n}",
        font_size=12.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle", layer="ui",
    )

    ax.plot_function(
        sras_fn, 1.35, _solve_y(sras_fn, 9.45, 5.0, 10.5), n=130,
        color=S.SUPPLY_CRIMSON, width=3.1,
        label="*SRAS*", label_at="end", label_offset=(12.0, 4.0), label_size=13.5,
    )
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

    ax.point(yk, pk, label="*E*_{k}", offset=(-14.0, 14.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(yi, pi, label="*E*_{i}", offset=(-14.0, -12.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(yn, pn, label="*E*_{n}", offset=(-14.0, 10.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)

    ax.badge(yk + 1.95, pk - 0.65, "凯恩斯区域", bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, color=S.DEMAND_BLUE, font_size=11.5)
    ax.badge(yi + 1.85, pi - 0.10, "中间区域", bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, color=S.HIGHLIGHT_AMBER, font_size=11.5)
    ax.badge(yn + 1.55, pn + 0.15, "新古典区域", bg=S.PALETTE["teal_pale"], border=S.ACCENT_TEAL, color=S.ACCENT_TEAL, font_size=11.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_034.svg")


# =============================================================================
# 5. Figure 25.8: A Keynesian Phillips Curve Tradeoff (CNX_Econ3e_C25_006)
# =============================================================================

def gen_fig_25_8_phillips_curve() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="凯恩斯菲利普斯曲线：失业率与通货膨胀率的权衡",
        subtitle="短期内通胀率与失业率呈反向权衡：通胀率从 5%（*A* 点）降至 2%（*B* 点）时，失业率由 4% 升至 7%",
    )
    ax = c.add_axes(
        98, 86, 622, 344,
        xlim=(0.0, 9.2),
        ylim=(0.0, 9.2),
        xlabel="失业率（%）",
        ylabel="通货膨胀率（%）",
    )
    ax.draw_axes(
        x_ticks=list(range(0, 10)),
        y_ticks=list(range(0, 10)),
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-50.0,
        xlabel_offset_y=44.0,
    )

    # Exact smooth hyperbola passing through (3.1, 8.0), A(4.0, 5.0), B(7.0, 2.0)
    def phillips(u: float) -> float:
        return -0.57142857 + 14.3265306 / (u - 1.42857143)

    assert abs(phillips(4.0) - 5.0) < 1e-3
    assert abs(phillips(7.0) - 2.0) < 1e-3

    ax.drop_lines(4.0, 5.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)
    ax.drop_lines(7.0, 2.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)

    ax.plot_function(
        phillips, 3.10, 8.55, n=120,
        color=S.DEMAND_BLUE, width=3.1,
        label="菲利普斯曲线", label_at="start",
        label_offset=(14.0, 6.0), label_anchor="start", label_size=13.0,
    )

    ax.point(4.0, 5.0, label="*A*（4%, 5%）", offset=(14.0, -10.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.6, font_size=13.0)
    ax.point(7.0, 2.0, label="*B*（7%, 2%）", offset=(10.0, -16.0), anchor="start", color=S.DEMAND_BLUE, radius=5.6, font_size=13.0)

    ax.curved_arrow(
        (4.35, 4.75), (6.55, 2.45),
        bend_px=(26.0, -14.0),
        color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0,
        label="压低通胀 → 失业上升", label_offset=(36.0, -12.0), anchor="start", font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_006.svg")


# =============================================================================
# 6. Figure 25.11: Fighting Recession and Inflation with Keynesian Policy
# (CNX_Econ2e_C25_010)
# =============================================================================

def gen_fig_25_11_keynesian_policy() -> Path:
    c = S.EconCanvas(
        width=820,
        height=550,
        title="运用凯恩斯主义政策应对衰退与通货膨胀",
        subtitle="经济衰退时（*E*_{r}）实施扩张性政策使 *AD*_{r} 右移至 *AD*_{f}；面临通胀压力时（*E*_{i}）实施紧缩性政策使 *AD*_{i} 左移至 *AD*_{f}",
    )
    ax = c.add_axes(
        96, 92, 656, 366,
        xlim=(0.0, 10.6),
        ylim=(0.0, 10.4),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-50.0, xlabel_offset_y=48.0,
    )

    sras_fn = lambda x: 1.75 + 0.040 * math.exp(0.75 * (x - 1.10))

    ad_r = lambda x: 8.15 - 1.72 * (x - 1.05) + 0.11 * ((x - 1.05) ** 2)
    ad_f = lambda x: 9.25 - 1.72 * (x - 4.00) + 0.11 * ((x - 4.00) ** 2)
    ad_i = lambda x: 9.85 - 1.72 * (x - 6.30) + 0.11 * ((x - 6.30) ** 2)

    yr = _solve_x(ad_r, sras_fn, 1.0, 7.5)
    pr = sras_fn(yr)
    yf = _solve_x(ad_f, sras_fn, 4.0, 8.8)
    pf = sras_fn(yf)
    yi = _solve_x(ad_i, sras_fn, 6.0, 9.8)
    pi = sras_fn(yi)
    assert yf - yr >= 1.50 and yi - yf >= 0.70, f"25.11 Y tight: {yr:.2f}, {yf:.2f}, {yi:.2f}"
    assert pf - pr >= 1.20 and pi - pf >= 1.60, f"25.11 P tight: {pr:.2f}, {pf:.2f}, {pi:.2f}"

    # Vertical LRAS passing straight through Ef (Yf, Pf)
    ax.plot_vline(
        yf, y_min=0.0, y_max=9.90,
        color=S.ACCENT_TEAL, width=2.4,
        label="*LRAS*", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=13.0,
    )

    # Drop lines for Er, Ef, Ei
    ax.drop_lines(
        yr, pr, to_x=True, to_y=True,
        x_label="*Y*_{r}", y_label="*P*_{r}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax.drop_lines(
        yf, pf, to_x=False, to_y=True,
        y_label="*P*_{f}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    c.add_text(
        ax.tx(yf), ax.y0 + ax.h + 18.0, "*Y*_{f}",
        font_size=12.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle", layer="ui",
    )
    ax.drop_lines(
        yi, pi, to_x=True, to_y=True,
        x_label="*Y*_{i}", y_label="*P*_{i}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )

    # SRAS capped cleanly at y=9.40
    ax.plot_function(
        sras_fn, 0.65, _solve_y(sras_fn, 9.40, 5.0, 10.5), n=130,
        color=S.SUPPLY_CRIMSON, width=3.1,
        label="*SRAS*", label_at="end", label_offset=(10.0, 2.0), label_size=13.5,
    )

    # Three AD curves
    ax.plot_function(
        ad_r, 1.15, 5.75, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{r}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=13.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad_f, 4.10, 8.20, n=100,
        color=S.DEMAND_BLUE, width=3.1,
        label="*AD*_{f}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=13.0,
    )
    ax.plot_function(
        ad_i, 6.40, 10.10, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{i}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=13.0, label_color=S.DEMAND_BLUE,
    )

    # Policy shift arrows well above Pi dashed line so zero line collision
    ax.shift_arrow(1.65, 8.20, 4.10, 8.20, color=S.ACCENT_TEAL, arrow_key="teal", width=2.1,
                   label="扩张性政策", label_offset=(0.0, -15.0), font_size=11.5)
    ax.shift_arrow(7.25, 8.20, 5.15, 8.20, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1,
                   label="紧缩性政策", label_offset=(-8.0, -15.0), font_size=11.5)

    # Equilibria Er, Ef, Ei
    ax.point(yr, pr, label="*E*_{r}", offset=(-10.0, -14.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.5)
    ax.point(yf, pf, label="*E*_{f}", offset=(-13.0, 14.0), anchor="end", color=S.ACCENT_TEAL, radius=5.4, font_size=13.5)
    ax.point(yi, pi, label="*E*_{i}", offset=(14.0, 0.0), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ2e_C25_010.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_25_3_keynesian_adas(),
        gen_fig_25_4_sticky_labor_goods(),
        gen_fig_25_6_keynesian_recession(),
        gen_fig_25_7_three_zones(),
        gen_fig_25_8_phillips_curve(),
        gen_fig_25_11_keynesian_policy(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
