# -*- coding: utf-8 -*-
"""
Chapter 03 (Demand and Supply) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 21 Chapter 03 theoretical diagrams under media_zh/:
  1.  CNX_Econ3e_C03_001.svg  (Figure 3.2: A Demand Curve for Gasoline)
  2.  CNX_Econ3e_C03_002.svg  (Figure 3.3: A Supply Curve for Gasoline)
  3.  CNX_Econ3e_C03_003.svg  (Figure 3.4: Demand and Supply for Gasoline)
  4.  CNX_Econ3e_C03_004.svg  (Figure 3.5: Shifts in Demand: A Car Example)
  5.  CNX_Econ3e_C03_019.svg  (Figure 3.6: Demand Curve — Step 1)
  6.  CNX_Econ3e_C03_020.svg  (Figure 3.7: Demand Curve with Income Increase — Step 2)
  7.  CNX_Econ3e_C03_021.svg  (Figure 3.8: Demand Curve Shifted Right — Step 3)
  8.  CNX_Econ3e_C03_007.svg  (Figure 3.10: Shifts in Supply: A Car Example)
  9.  CNX_Econ3e_C03_022.svg  (Figure 3.11: Supply Curve — Step 1)
 10.  CNX_Econ3e_C03_023.svg  (Figure 3.12: Setting Prices — Step 2)
 11.  CNX_Econ3e_C03_024.svg  (Figure 3.13: Increasing Costs Leads to Increasing Price — Step 3)
 12.  CNX_Econ3e_C03_025.svg  (Figure 3.14: Supply Curve Shifts — Step 4)
 13.  CNX_Econ3e_C03_010.svg  (Figure 3.16: Good Weather for Salmon Fishing)
 14.  CNX_Econ3e_C03_011.svg  (Figure 3.17: The Print News Market)
 15.  CNX_Econ3e_C03_029.svg  (Figure 3.18: Higher Compensation for Postal Workers)
 16.  CNX_Econ3e_C03_030.svg  (Figure 3.19: Combined Effect of Decreased Demand & Supply)
 17.  CNX_Econ3e_C03_018.svg  (Figure 3.20: Shifts vs. Movements along a Curve)
 18.  CNX_Econ3e_C03_012.svg  (Figure 3.21: A Price Ceiling Example—Rent Control)
 19.  CNX_Econ3e_C03_013.svg  (Figure 3.22: European Wheat Prices—Price Floor)
 20.  CNX_Econ3e_C03_015.svg  (Figure 3.23: Consumer and Producer Surplus)
 21.  CNX_Econ3e_C03_028.svg  (Figure 3.24: Efficiency and Price Floors and Ceilings)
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


def _curly_brace_path(
    p1: Tuple[float, float],
    p2: Tuple[float, float],
    height: float = 11.0,
    side: float = 1.0,
) -> str:
    """Clean curly brace path from p1 to p2 bulging perpendicular by height*side px."""
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return ""
    ux, uy = dx / L, dy / L
    nx, ny = -uy * side, ux * side

    def pt(t: float, n: float) -> Tuple[float, float]:
        return (x1 + dx * t + nx * n, y1 + dy * t + ny * n)

    a0 = pt(0.0, 0.0)
    a1 = pt(0.05, height * 0.45)
    a2 = pt(0.18, height * 0.45)
    m1 = pt(0.42, height * 0.48)
    tip = pt(0.50, height)
    m2 = pt(0.58, height * 0.48)
    b2 = pt(0.82, height * 0.45)
    b1 = pt(0.95, height * 0.45)
    b0 = pt(1.0, 0.0)
    return (
        f"M {a0[0]:.1f},{a0[1]:.1f} "
        f"Q {a1[0]:.1f},{a1[1]:.1f} {a2[0]:.1f},{a2[1]:.1f} "
        f"L {m1[0]:.1f},{m1[1]:.1f} "
        f"Q {pt(0.49, height * 0.50)[0]:.1f},{pt(0.49, height * 0.50)[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} "
        f"Q {pt(0.51, height * 0.50)[0]:.1f},{pt(0.51, height * 0.50)[1]:.1f} {m2[0]:.1f},{m2[1]:.1f} "
        f"L {b2[0]:.1f},{b2[1]:.1f} "
        f"Q {b1[0]:.1f},{b1[1]:.1f} {b0[0]:.1f},{b0[1]:.1f}"
    )


def _draw_axis_dir_arrow(
    c: S.EconCanvas,
    x1: float, y1: float, x2: float, y2: float,
    color: str = S.PRIMARY_NAVY,
    arrow_key: str = "navy",
) -> None:
    c.add(
        "annotations",
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="2.0" stroke-linecap="round" '
        f'marker-end="url(#arrow-sm-{arrow_key})"/>',
    )


# =============================================================================
# 1. Figure 3.2: A Demand Curve for Gasoline (CNX_Econ3e_C03_001)
# =============================================================================

def gen_fig_3_2_gas_demand() -> Path:
    c = S.EconCanvas(
        width=840,
        height=490,
        title="汽油需求曲线",
        subtitle="价格上升时需求量下降，需求曲线向右下方倾斜，体现了需求定律",
    )
    ax = c.add_axes(
        104, 88, 678, 326,
        xlim=(300, 1080),
        ylim=(0.72, 2.45),
        xlabel="汽油数量（百万加仑）",
        ylabel="价格（美元/加仑）",
    )
    ax.draw_axes(
        x_ticks=[300, 400, 500, 600, 700, 800, 900],
        y_ticks=[1.00, 1.20, 1.40, 1.60, 1.80, 2.00, 2.20],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${v:.2f}",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )
    ax.draw_axis_break("y", frac=0.07)
    ax.draw_axis_break("x", frac=0.04)

    pts = [
        (420, 2.20),
        (460, 2.00),
        (500, 1.80),
        (550, 1.60),
        (600, 1.40),
        (700, 1.20),
        (800, 1.00),
    ]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot_curve(xs, ys, color=S.DEMAND_BLUE, width=2.8)
    ax.text(405, 2.30, "*D*", font_size=15.0, color=S.DEMAND_BLUE, weight="700")

    for q, p in pts:
        lbl = f"（${p:.2f}/加仑，{q / 100:g} 亿加仑）"
        dy = -9 if q == 800 else -2
        ax.point(
            q, p,
            label=lbl,
            offset=(12, dy),
            anchor="start",
            color=S.DEMAND_BLUE,
            radius=4.6,
            font_size=11.5,
            label_color=S.PRIMARY_NAVY,
        )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_001.svg")


# =============================================================================
# 2. Figure 3.3: A Supply Curve for Gasoline (CNX_Econ3e_C03_002)
# =============================================================================

def gen_fig_3_3_gas_supply() -> Path:
    c = S.EconCanvas(
        width=840,
        height=490,
        title="汽油供给曲线",
        subtitle="价格上升时供给量增加，供给曲线向右上方倾斜，体现了供给定律",
    )
    ax = c.add_axes(
        104, 88, 678, 326,
        xlim=(300, 1080),
        ylim=(0.72, 2.45),
        xlabel="汽油数量（百万加仑）",
        ylabel="价格（美元/加仑）",
    )
    ax.draw_axes(
        x_ticks=[300, 400, 500, 600, 700, 800, 900],
        y_ticks=[1.00, 1.20, 1.40, 1.60, 1.80, 2.00, 2.20],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${v:.2f}",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )
    ax.draw_axis_break("y", frac=0.07)
    ax.draw_axis_break("x", frac=0.04)

    pts = [
        (500, 1.00),
        (550, 1.20),
        (600, 1.40),
        (640, 1.60),
        (680, 1.80),
        (700, 2.00),
        (720, 2.20),
    ]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot_curve(xs, ys, color=S.SUPPLY_CRIMSON, width=2.8)
    ax.text(712, 2.33, "*S*", font_size=15.0, color=S.SUPPLY_CRIMSON, weight="700")

    for q, p in pts:
        lbl = f"（${p:.2f}/加仑，{q / 100:g} 亿加仑）"
        ax.point(
            q, p,
            label=lbl,
            offset=(14, 0),
            anchor="start",
            color=S.SUPPLY_CRIMSON,
            radius=4.6,
            font_size=11.5,
            label_color=S.PRIMARY_NAVY,
        )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_002.svg")


# =============================================================================
# 3. Figure 3.4: Demand and Supply for Gasoline (CNX_Econ3e_C03_003)
# =============================================================================

def gen_fig_3_4_gas_equilibrium() -> Path:
    c = S.EconCanvas(
        width=820,
        height=520,
        title="汽油市场的需求与供给均衡",
        subtitle="需求曲线与供给曲线在均衡点 E（$1.40，6 亿加仑）相交",
    )
    ax = c.add_axes(
        104, 88, 650, 354,
        xlim=(300, 990),
        ylim=(0.60, 2.45),
        xlabel="汽油数量（百万加仑）",
        ylabel="价格（美元/加仑）",
    )
    ax.draw_axes(
        x_ticks=[300, 400, 500, 600, 700, 800, 900],
        y_ticks=[0.60, 1.00, 1.20, 1.40, 1.80, 2.20],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${v:.2f}",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    d_pts = [(420, 2.20), (460, 2.00), (500, 1.80), (550, 1.60), (600, 1.40), (700, 1.20), (800, 1.00)]
    s_pts = [(500, 1.00), (550, 1.20), (600, 1.40), (640, 1.60), (680, 1.80), (700, 2.00), (720, 2.20)]

    # Guides for $1.80 (excess supply), $1.40 (equilibrium), $1.20 (excess demand)
    ax.drop_lines(500, 1.80, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(680, 1.80, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(600, 1.40, to_x=True, to_y=True, color=S.PRIMARY_NAVY, dash="5,4", width=1.45)
    ax.drop_lines(550, 1.20, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(700, 1.20, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)

    ax.plot_curve(
        [p[0] for p in d_pts], [p[1] for p in d_pts],
        color=S.DEMAND_BLUE, width=2.8,
        label="*D*", label_at="end", label_offset=(12, 4), label_size=15.0,
    )
    ax.plot_curve(
        [p[0] for p in s_pts], [p[1] for p in s_pts],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(10, -8), label_size=15.0,
    )

    for q, p in d_pts:
        if (q, p) != (600, 1.40):
            ax.point(q, p, color=S.DEMAND_BLUE, radius=4.2)
    for q, p in s_pts:
        if (q, p) != (600, 1.40):
            ax.point(q, p, color=S.SUPPLY_CRIMSON, radius=4.2)

    # Equilibrium point E
    ax.point(600, 1.40, label="*E*", offset=(0, -17), anchor="middle", color=S.PRIMARY_NAVY, radius=5.6, font_size=14.0)

    # Curly braces for Excess Supply and Excess Demand
    p_es1 = ax.pt(505, 1.84)
    p_es2 = ax.pt(675, 1.84)
    c.add("annotations", f'<path d="{_curly_brace_path(p_es1, p_es2, height=13.0, side=-1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>')
    c.add_text(
        (p_es1[0] + p_es2[0]) / 2.0, p_es1[1] - 34,
        "超额供给（过剩）", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    p_ed1 = ax.pt(554, 1.15)
    p_ed2 = ax.pt(696, 1.15)
    c.add("annotations", f'<path d="{_curly_brace_path(p_ed1, p_ed2, height=13.0, side=1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>')
    c.add_text(
        (p_ed1[0] + p_ed2[0]) / 2.0, p_ed1[1] + 35,
        "超额需求（短缺）", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    # Right-side price level annotations
    ax.text(725, 1.80, "高于均衡的价格", font_size=12.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    ax.text(725, 1.42, "均衡价格", font_size=12.5, color=S.PRIMARY_NAVY, weight="700", anchor="start")
    ax.text(725, 1.20, "低于均衡的价格", font_size=12.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    # Short horizontal leader lines from equilibrium/price points to labels
    for (x_from, y_lvl, col) in [(685, 1.80, S.ACCENT_PURPLE), (610, 1.40, S.PRIMARY_NAVY), (705, 1.20, S.ACCENT_PURPLE)]:
        p1 = ax.pt(x_from, y_lvl)
        p2 = ax.pt(720, y_lvl)
        c.add("guides", f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{col}" stroke-width="1.2" stroke-dasharray="3,3"/>')

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_003.svg")


# =============================================================================
# 4. Figure 3.5: Shifts in Demand: A Car Example (CNX_Econ3e_C03_004)
# =============================================================================

def gen_fig_3_5_car_demand_shifts() -> Path:
    c = S.EconCanvas(
        width=860,
        height=540,
        title="需求移动：汽车市场示例",
        subtitle="收入增加使需求曲线由 D₀ 右移至 D₁；收入减少使需求曲线由 D₀ 左移至 D₂",
    )
    ax = c.add_axes(
        106, 86, 696, 370,
        xlim=(10, 26.2),
        ylim=(10000, 28500),
        xlabel="数量（百万辆）",
        ylabel="价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[10, 13, 14.4, 17, 18, 20, 23, 26],
        y_ticks=[10000, 12000, 14000, 16000, 18000, 20000, 22000, 24000, 26000, 28000],
        x_fmt=lambda v: f"{v:g}",
        y_fmt=lambda v: f"${int(v):,}",
        ylabel_pos="left",
        ylabel_offset_x=-68.0,
        xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )
    ax.draw_axis_break("y", frac=0.06)
    ax.draw_axis_break("x", frac=0.05)

    # Exact Table 3.4 data
    d2 = [(12.8, 26000), (13.2, 24000), (13.6, 22000), (14.4, 20000), (16.0, 18000), (17.6, 16000)]
    d0 = [(16.0, 26000), (16.5, 24000), (17.0, 22000), (18.0, 20000), (20.0, 18000), (22.0, 16000)]
    d1 = [(18.0, 26000), (18.5, 24000), (19.0, 22000), (20.0, 20000), (22.0, 18000), (24.0, 16000)]

    # Drop lines for P=22,000 (R) and P=20,000 (T, Q, S)
    ax.drop_lines(17.0, 22000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)
    ax.drop_lines(14.4, 20000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)
    ax.drop_lines(18.0, 20000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)
    ax.drop_lines(20.0, 20000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)

    ax.plot_curve(
        [p[0] for p in d2], [p[1] for p in d2],
        color=S.ACCENT_TEAL, width=2.6,
        label="*D*_{2}", label_at="end", label_offset=(0, 18), label_anchor="middle", label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in d0], [p[1] for p in d0],
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(0, 18), label_anchor="middle", label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in d1], [p[1] for p in d1],
        color=S.DEMAND_BLUE, width=2.8,
        label="*D*_{1}", label_at="end", label_offset=(0, 18), label_anchor="middle", label_size=14.0,
    )

    for pts, col in [(d2, S.ACCENT_TEAL), (d0, S.DEMAND_BLUE_LIGHT), (d1, S.DEMAND_BLUE)]:
        for q, p in pts:
            ax.point(q, p, color=col, radius=4.2)

    # Highlighted key points T, R, Q, S
    ax.point(14.4, 20000, label="T", offset=(-12, 14), anchor="end", color=S.ACCENT_TEAL, radius=5.2, font_size=13.5)
    ax.point(17.0, 22000, label="R", offset=(10, -10), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(18.0, 20000, label="Q", offset=(-10, 15), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(20.0, 20000, label="S", offset=(11, -8), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)

    # Shift arrows
    ax.shift_arrow(15.7, 25000, 13.6, 25000, color=S.ACCENT_TEAL, arrow_key="teal", width=2.0)
    ax.shift_arrow(16.2, 23000, 14.0, 23000, color=S.ACCENT_TEAL, arrow_key="teal", width=2.0)
    ax.shift_arrow(19.5, 17500, 17.0, 17500, color=S.ACCENT_TEAL, arrow_key="teal", width=2.0)

    ax.shift_arrow(16.9, 24000, 18.1, 24000, color=S.DEMAND_BLUE, arrow_key="blue", width=2.0)
    ax.shift_arrow(21.4, 17000, 23.2, 17000, color=S.DEMAND_BLUE, arrow_key="blue", width=2.0)

    # Clean non-overlapping callouts for T, Q, S
    ax.callout(
        (14.4, 20000), (12.2, 14000),
        "点 T（需求减少）\n*P* = $20,000，*Q* = 1,440 万",
        bg=S.PALETTE["teal_pale"], border=S.ACCENT_TEAL, arrow_color_key="teal", font_size=11.0,
    )
    ax.callout(
        (18.0, 20000), (22.8, 25500),
        "点 Q（初始需求 *D*_{0}）\n*P* = $20,000，*Q* = 1,800 万",
        bg=S.PALETTE["bg_plot"], border=S.PRIMARY_NAVY, arrow_color_key="navy", font_size=11.0,
    )
    ax.callout(
        (20.0, 20000), (23.3, 22300),
        "点 S（需求增加）\n*P* = $20,000，*Q* = 2,000 万",
        bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, arrow_color_key="blue", font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_004.svg")


# =============================================================================
# 5–7. Figures 3.6, 3.7, 3.8: Step-by-Step Demand Shift (C03_019, 020, 021)
# =============================================================================

def gen_fig_3_6_demand_step1() -> Path:
    c = S.EconCanvas(
        width=680,
        height=450,
        title="需求曲线（步骤 1）",
        subtitle="在任意给定价格 P₀ 下，可通过需求曲线读出消费者的需求量 Q₀",
    )
    ax = c.add_axes(
        92, 86, 520, 290,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="需求量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    ax.plot_curve(
        [1.8, 6.2], [8.0, 2.2], color=S.DEMAND_BLUE, width=2.8,
        label="*D*", label_at="end", label_offset=(10, 4), label_size=15.0,
    )
    q0, p0 = 3.85, 5.3
    ax.drop_lines(q0, p0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.point(q0, p0, color=S.DEMAND_BLUE, radius=5.2)
    ax.shift_arrow(1.1, p0 + 0.65, 2.7, p0 + 0.65, color=S.PRIMARY_NAVY, arrow_key="navy", width=2.0)
    ax.shift_arrow(q0 + 0.55, 3.4, q0 + 0.55, 1.3, color=S.PRIMARY_NAVY, arrow_key="navy", width=2.0)
    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_019.svg")


def gen_fig_3_7_demand_step2() -> Path:
    c = S.EconCanvas(
        width=680,
        height=450,
        title="收入增加时的需求量变化（步骤 2）",
        subtitle="收入增加后，在原价格 P₀ 下消费者愿意购买更多数量（由 Q₀ 增至 Q₁）",
    )
    ax = c.add_axes(
        92, 86, 520, 290,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="需求量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    ax.plot_curve(
        [1.8, 6.2], [8.0, 2.2], color=S.DEMAND_BLUE, width=2.8,
        label="*D*", label_at="end", label_offset=(10, 4), label_size=15.0,
    )
    q0, q1, p0 = 3.85, 6.1, 5.3
    ax.drop_lines(q0, p0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.drop_lines(q1, p0, to_x=True, to_y=True, x_label="*Q*_{1}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.point(q0, p0, color=S.DEMAND_BLUE_LIGHT, radius=5.0)
    ax.point(q1, p0, color=S.DEMAND_BLUE, radius=5.4)
    ax.shift_arrow(q0 + 0.45, p0 + 0.65, q1 - 0.35, p0 + 0.65, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)
    ax.shift_arrow(q1 + 0.55, 4.65, q1 + 0.55, 3.05, color=S.PRIMARY_NAVY, arrow_key="navy", width=2.0)
    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_020.svg")


def gen_fig_3_8_demand_step3() -> Path:
    c = S.EconCanvas(
        width=680,
        height=450,
        title="需求曲线向右移动（步骤 3）",
        subtitle="在每一价格水平下需求量均增加，导致整条需求曲线由 D 右移至 D'",
    )
    ax = c.add_axes(
        92, 86, 520, 290,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="需求量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    q0, q1, p0 = 3.85, 6.1, 5.3
    dq = q1 - q0
    ax.plot_curve(
        [1.8, 6.2], [8.0, 2.2], color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*", label_at="end", label_offset=(10, 4), label_size=15.0,
    )
    ax.plot_curve(
        [1.8 + dq, 6.2 + dq], [8.0, 2.2], color=S.DEMAND_BLUE, width=2.9,
        label="*D*'", label_at="end", label_offset=(10, 4), label_size=15.0,
    )
    ax.drop_lines(q0, p0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.drop_lines(q1, p0, to_x=True, to_y=True, x_label="*Q*_{1}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.point(q0, p0, color=S.DEMAND_BLUE_LIGHT, radius=5.0)
    ax.point(q1, p0, color=S.DEMAND_BLUE, radius=5.4)
    ax.shift_arrow(2.9, 6.9, 2.9 + dq - 0.55, 6.9, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)
    ax.shift_arrow(6.2, 3.0, 6.2 + dq - 0.55, 3.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)
    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_021.svg")


# =============================================================================
# 8. Figure 3.10: Shifts in Supply: A Car Example (CNX_Econ3e_C03_007)
# =============================================================================

def gen_fig_3_10_car_supply_shifts() -> Path:
    c = S.EconCanvas(
        width=860,
        height=540,
        title="供给移动：汽车市场示例",
        subtitle="供给减少使供给曲线由 S₀ 左移至 S₁；供给增加使供给曲线由 S₀ 右移至 S₂",
    )
    ax = c.add_axes(
        106, 86, 696, 370,
        xlim=(8, 25.5),
        ylim=(10000, 28500),
        xlabel="数量（百万辆）",
        ylabel="价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[8, 13, 16.5, 18, 19.8, 23],
        y_ticks=[10000, 12000, 14000, 16000, 18000, 20000, 22000, 24000, 26000, 28000],
        x_fmt=lambda v: f"{v:g}",
        y_fmt=lambda v: f"${int(v):,}",
        ylabel_pos="left",
        ylabel_offset_x=-68.0,
        xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )
    ax.draw_axis_break("y", frac=0.06)
    ax.draw_axis_break("x", frac=0.05)

    # Exact Table 3.5 data
    s1 = [(10.5, 16000), (13.5, 18000), (16.5, 20000), (18.5, 22000), (19.5, 24000), (20.5, 26000)]
    s0 = [(12.0, 16000), (15.0, 18000), (18.0, 20000), (20.0, 22000), (21.0, 24000), (22.0, 26000)]
    s2 = [(13.2, 16000), (16.5, 18000), (19.8, 20000), (22.0, 22000), (23.1, 24000), (24.2, 26000)]

    ax.drop_lines(16.5, 20000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)
    ax.drop_lines(18.0, 20000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)
    ax.drop_lines(19.8, 20000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)

    ax.plot_curve(
        [p[0] for p in s1], [p[1] for p in s1],
        color=S.ACCENT_PURPLE, width=2.6,
        label="*S*_{1}", label_at="end", label_offset=(0, -18), label_anchor="middle", label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in s0], [p[1] for p in s0],
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*S*_{0}", label_at="end", label_offset=(0, -18), label_anchor="middle", label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in s2], [p[1] for p in s2],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{2}", label_at="end", label_offset=(0, -18), label_anchor="middle", label_size=14.0,
    )

    for pts, col in [(s1, S.ACCENT_PURPLE), (s0, S.SUPPLY_CRIMSON_LIGHT), (s2, S.SUPPLY_CRIMSON)]:
        for q, p in pts:
            ax.point(q, p, color=col, radius=4.2)

    ax.point(16.5, 20000, label="L", offset=(-2, -16), anchor="middle", color=S.ACCENT_PURPLE, radius=5.2, font_size=13.5)
    ax.point(18.0, 20000, label="J", offset=(0, -16), anchor="middle", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(19.8, 20000, label="M", offset=(10, -12), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.2, font_size=13.5)
    ax.point(20.0, 22000, label="K", offset=(-12, -12), anchor="end", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.5)

    # Shift arrows
    ax.shift_arrow(20.6, 23400, 19.4, 23400, color=S.ACCENT_PURPLE, arrow_key="purple", width=2.0)
    ax.shift_arrow(13.2, 16900, 11.9, 16900, color=S.ACCENT_PURPLE, arrow_key="purple", width=2.0)
    ax.shift_arrow(21.4, 24600, 22.8, 24600, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.0)
    ax.shift_arrow(14.0, 17300, 15.2, 17300, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.0)

    # Clean non-overlapping callouts in upper-left open area
    ax.callout(
        (19.8, 20000), (14.4, 26600),
        "点 M（供给增加）\n*P* = $20,000，*Q* = 1,980 万",
        bg=S.PALETTE["crimson_pale"], border=S.SUPPLY_CRIMSON, arrow_color_key="crimson", font_size=11.0,
    )
    ax.callout(
        (18.0, 20000), (12.6, 23700),
        "点 J（初始供给 *S*_{0}）\n*P* = $20,000，*Q* = 1,800 万",
        bg=S.PALETTE["bg_plot"], border=S.PRIMARY_NAVY, arrow_color_key="navy", font_size=11.0,
    )
    ax.callout(
        (16.5, 20000), (11.2, 20800),
        "点 L（供给减少）\n*P* = $20,000，*Q* = 1,650 万",
        bg=S.PALETTE["purple_pale"], border=S.ACCENT_PURPLE, arrow_color_key="purple", font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_007.svg")


# =============================================================================
# 9–12. Figures 3.11–3.14: Step-by-Step Supply Shift (C03_022..025)
# =============================================================================

def gen_fig_3_11_supply_step1() -> Path:
    c = S.EconCanvas(
        width=680,
        height=450,
        title="供给曲线（步骤 1）",
        subtitle="供给曲线显示企业生产给定产量 Q₀ 所愿接受的最低价格 P₀",
    )
    ax = c.add_axes(
        92, 86, 520, 290,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="供给量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    q0, p0 = 4.2, 5.2
    ax.plot_curve(
        [2.0, 6.8], [2.4, 8.2], color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(10, -8), label_size=15.0,
    )
    ax.drop_lines(q0, p0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.point(q0, p0, color=S.SUPPLY_CRIMSON, radius=5.2)
    ax.shift_arrow(q0 + 0.55, 1.5, q0 + 0.55, 3.6, color=S.PRIMARY_NAVY, arrow_key="navy", width=2.0)
    ax.shift_arrow(2.9, p0 + 0.65, 1.3, p0 + 0.65, color=S.PRIMARY_NAVY, arrow_key="navy", width=2.0)
    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_022.svg")


def gen_fig_3_12_supply_step2() -> Path:
    c = S.EconCanvas(
        width=680,
        height=450,
        title="企业定价构成（步骤 2）",
        subtitle="企业对给定产量 Q₀ 的要价 P₀ 等于生产成本加上预期利润",
    )
    ax = c.add_axes(
        92, 86, 520, 290,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="供给量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    q0, p0 = 4.2, 5.2
    ax.plot_curve(
        [2.0, 6.8], [2.4, 8.2], color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(10, -8), label_size=15.0,
    )
    ax.drop_lines(q0, p0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.point(q0, p0, color=S.SUPPLY_CRIMSON, radius=5.2)

    # Two right-hand curly braces: [0, 2.55] Cost of production, [2.65, 5.1] Desired profit
    b1 = _curly_brace_path(ax.pt(q0 + 0.35, 5.05), ax.pt(q0 + 0.35, 2.7), height=11.0, side=-1.0)
    b2 = _curly_brace_path(ax.pt(q0 + 0.35, 2.5), ax.pt(q0 + 0.35, 0.15), height=11.0, side=-1.0)
    c.add("annotations", f'<path d="{b1}" fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="2.0"/>')
    c.add("annotations", f'<path d="{b2}" fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="2.0"/>')
    ax.text(q0 + 0.95, 3.88, "预期利润", font_size=13.0, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    ax.text(q0 + 1.55, 2.60, "+", font_size=14.0, color=S.PRIMARY_NAVY, weight="700", anchor="middle")
    ax.text(q0 + 0.95, 1.32, "生产成本", font_size=13.0, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_023.svg")


def gen_fig_3_13_supply_step3() -> Path:
    c = S.EconCanvas(
        width=700,
        height=460,
        title="生产成本上升推高要价（步骤 3）",
        subtitle="成本上升至原 P₀ 水平，加上相同预期利润后，企业对产量 Q₀ 要求更高价格 P₁",
    )
    ax = c.add_axes(
        92, 86, 540, 300,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="供给量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    q0, p0, p1 = 4.6, 5.2, 8.1
    ax.plot_curve(
        [3.3, 7.6], [3.6, 8.7], color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(10, -8), label_size=15.0,
    )
    ax.drop_lines(q0, p0, to_x=False, to_y=True, y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.drop_lines(q0, p1, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.point(q0, p1, color=S.SUPPLY_CRIMSON, radius=5.4)

    # Right braces (original cost + profit)
    b_rp = _curly_brace_path(ax.pt(q0 + 0.35, 5.05), ax.pt(q0 + 0.35, 2.7), height=11.0, side=-1.0)
    b_rc = _curly_brace_path(ax.pt(q0 + 0.35, 2.5), ax.pt(q0 + 0.35, 0.15), height=11.0, side=-1.0)
    c.add("annotations", f'<path d="{b_rp}" fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="2.0"/>')
    c.add("annotations", f'<path d="{b_rc}" fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="2.0"/>')
    ax.text(q0 + 0.95, 3.88, "预期利润", font_size=12.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    ax.text(q0 + 1.55, 2.60, "+", font_size=13.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle")
    ax.text(q0 + 0.95, 1.32, "生产成本", font_size=12.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")

    # Left braces (new higher cost + same desired profit)
    b_lp = _curly_brace_path(ax.pt(q0 - 0.38, p1 - 0.18), ax.pt(q0 - 0.38, p0 + 0.18), height=11.0, side=1.0)
    b_lc = _curly_brace_path(ax.pt(q0 - 0.38, p0 - 0.18), ax.pt(q0 - 0.38, 0.15), height=11.0, side=1.0)
    c.add("annotations", f'<path d="{b_lp}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0"/>')
    c.add("annotations", f'<path d="{b_lc}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0"/>')
    ax.text(q0 - 1.05, (p0 + p1) / 2.0, "相同的\n预期利润", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="600", anchor="end")
    ax.text(q0 - 1.05, p0 / 2.0, "新的更高\n生产成本", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="600", anchor="end")
    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_024.svg")


def gen_fig_3_14_supply_step4() -> Path:
    c = S.EconCanvas(
        width=700,
        height=470,
        title="供给曲线向上（向左）移动（步骤 4）",
        subtitle="生产成本增加使供给曲线按成本增幅整体向上移动至 S'",
    )
    ax = c.add_axes(
        92, 86, 540, 310,
        xlim=(0, 10), ylim=(0, 10.6),
        xlabel="供给量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    q0, p0, p1 = 4.6, 4.9, 7.6
    dp = p1 - p0
    # S and S' shifted up by dp
    ax.plot_curve(
        [3.6, 7.6], [3.7, 7.2], color=S.SUPPLY_CRIMSON_LIGHT, width=2.5,
        label="*S*", label_at="end", label_offset=(10, -4), label_size=15.0,
    )
    ax.plot_curve(
        [3.6, 7.6], [3.7 + dp, 7.2 + dp], color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*'", label_at="end", label_offset=(10, -6), label_size=15.0,
    )
    ax.drop_lines(q0, p0, to_x=False, to_y=True, y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.drop_lines(q0, p1, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.5)
    ax.point(q0, p1, color=S.SUPPLY_CRIMSON, radius=5.4)

    # Vertical upward shift arrows between S and S'
    ax.shift_arrow(5.6, 5.7, 5.6, 7.7, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)
    ax.shift_arrow(6.8, 6.7, 6.8, 8.7, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)

    # Right braces
    b_rp = _curly_brace_path(ax.pt(q0 + 0.35, p0 - 0.15), ax.pt(q0 + 0.35, p0 / 2 + 0.12), height=11.0, side=-1.0)
    b_rc = _curly_brace_path(ax.pt(q0 + 0.35, p0 / 2 - 0.12), ax.pt(q0 + 0.35, 0.15), height=11.0, side=-1.0)
    c.add("annotations", f'<path d="{b_rp}" fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="2.0"/>')
    c.add("annotations", f'<path d="{b_rc}" fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="2.0"/>')
    ax.text(q0 + 0.95, p0 * 0.76, "预期利润", font_size=12.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    ax.text(q0 + 1.55, p0 * 0.50, "+", font_size=13.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle")
    ax.text(q0 + 0.95, p0 * 0.25, "生产成本", font_size=12.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")

    # Left braces positioned cleanly left of S' start (x=3.6)
    b_lp = _curly_brace_path(ax.pt(q0 - 0.38, p1 - 0.18), ax.pt(q0 - 0.38, p0 + 0.18), height=11.0, side=1.0)
    b_lc = _curly_brace_path(ax.pt(q0 - 0.38, p0 - 0.18), ax.pt(q0 - 0.38, 0.15), height=11.0, side=1.0)
    c.add("annotations", f'<path d="{b_lp}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0"/>')
    c.add("annotations", f'<path d="{b_lc}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0"/>')
    ax.text(2.85, (p0 + p1) / 2.0 + 0.2, "相同的\n预期利润", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="600", anchor="end")
    ax.text(2.85, p0 / 2.0, "新的更高\n生产成本", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="600", anchor="end")
    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_025.svg")


# =============================================================================
# 13. Figure 3.16: Good Weather for Salmon Fishing (CNX_Econ3e_C03_010)
# =============================================================================

def gen_fig_3_16_salmon_fishing() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="鲑鱼捕捞的好天气：四步分析法",
        subtitle="极佳天气使供给曲线由 S₀ 右移至 S₁，均衡价格下降、均衡数量增加",
    )
    ax = c.add_axes(
        104, 88, 616, 354,
        xlim=(0, 1000),
        ylim=(0.0, 4.08),
        xlabel="数量（千条鲑鱼）",
        ylabel="价格（美元/磅）",
    )
    ax.draw_axes(
        x_ticks=[0, 200, 400, 600, 800, 1000],
        y_ticks=[0.00, 0.50, 1.00, 1.50, 2.00, 2.50, 3.00, 3.50, 4.00],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${v:.2f}",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Exact Table 3.7 data
    d0 = [(200, 3.50), (250, 3.25), (350, 3.00), (450, 2.75), (550, 2.50), (680, 2.25), (840, 2.00)]
    s0 = [(80, 2.00), (120, 2.25), (160, 2.50), (200, 2.75), (230, 3.00), (250, 3.25), (270, 3.50)]
    s1 = [(400, 2.00), (480, 2.25), (550, 2.50), (600, 2.75), (640, 3.00), (670, 3.25), (700, 3.50)]

    ax.drop_lines(250, 3.25, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(550, 2.50, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)

    ax.plot_curve(
        [p[0] for p in d0], [p[1] for p in d0],
        color=S.DEMAND_BLUE, width=2.8,
        label="*D*_{0}", label_at="end", label_offset=(12, 4), label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in s0], [p[1] for p in s0],
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*S*_{0}", label_at="end", label_offset=(2, -16), label_anchor="middle", label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in s1], [p[1] for p in s1],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{1}", label_at="end", label_offset=(2, -16), label_anchor="middle", label_size=14.0,
    )

    for pts, col in [(d0, S.DEMAND_BLUE), (s0, S.SUPPLY_CRIMSON_LIGHT), (s1, S.SUPPLY_CRIMSON)]:
        for q, p in pts:
            if (q, p) not in ((250, 3.25), (550, 2.50)):
                ax.point(q, p, color=col, radius=3.8)

    ax.point(250, 3.25, color=S.PRIMARY_NAVY, radius=5.4)
    ax.point(550, 2.50, color=S.PRIMARY_NAVY, radius=5.4)

    ax.callout(
        (255, 3.27), (520, 3.78),
        "*E*_{0} (*P* = $3.25，*Q* = 250)",
        bg=S.PALETTE["bg_plot"], border=S.PRIMARY_NAVY, arrow_color_key="navy", font_size=12.0,
    )
    ax.callout(
        (556, 2.52), (835, 2.95),
        "*E*_{1} (*P* = $2.50，*Q* = 550)",
        bg=S.PALETTE["bg_plot"], border=S.PRIMARY_NAVY, arrow_color_key="navy", font_size=12.0,
    )
    ax.shift_arrow(195, 2.15, 360, 2.15, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.4, label="供给增加", label_offset=(0, -14))

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_010.svg")


# =============================================================================
# 14. Figure 3.17: The Print News Market (CNX_Econ3e_C03_011)
# =============================================================================

def gen_fig_3_17_print_news() -> Path:
    c = S.EconCanvas(
        width=700,
        height=510,
        title="纸质新闻市场：四步分析法",
        subtitle="偏好转向数字媒体使纸质新闻需求由 D₀ 左移至 D₁，均衡价格与均衡数量均下降",
    )
    ax = c.add_axes(
        104, 86, 536, 344,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-62.0, xlabel_offset_y=52.0,
    )

    # Smooth curves
    def s_fn(x: float) -> float:
        return 1.2 + 0.095 * (x ** 2)

    def d0_fn(x: float) -> float:
        return 11.2 - 1.55 * x + 0.055 * (x ** 2)

    def d1_fn(x: float) -> float:
        return d0_fn(x + 1.65)

    # Exact intersections:
    # S(x) = D0(x) => 0.04 x^2 + 1.55 x - 10.0 = 0 => x0 ~ 5.629, y0 ~ 4.21
    # S(x) = D1(x): solve numerically
    def solve_x(f1, f2, lo=0.5, hi=9.0):
        for _ in range(50):
            mid = (lo + hi) / 2.0
            if f1(mid) < f2(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2.0

    x0 = solve_x(s_fn, d0_fn)
    y0 = s_fn(x0)
    x1 = solve_x(s_fn, d1_fn)
    y1 = s_fn(x1)

    ax.drop_lines(x0, y0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.0)
    ax.drop_lines(x1, y1, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="6,4", font_size=13.0)

    ax.plot_function(s_fn, 1.3, 8.7, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*_{0}", label_at="end", label_offset=(8, -10), label_size=14.0)
    ax.plot_function(d0_fn, 2.3, 8.8, color=S.DEMAND_BLUE_LIGHT, width=2.6, label="*D*_{0}", label_at="end", label_offset=(10, 4), label_size=14.0)
    ax.plot_function(d1_fn, 0.85, 7.15, color=S.DEMAND_BLUE, width=2.8, label="*D*_{1}", label_at="end", label_offset=(10, 4), label_size=14.0)

    ax.point(x0, y0, label="*E*_{0}", offset=(0, -17), anchor="middle", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(x1, y1, label="*E*_{1}", offset=(0, -17), anchor="middle", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    # Shift arrows between D0 and D1
    ax.shift_arrow(3.3, 7.7, 1.85, 7.7, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax.shift_arrow(4.9, 4.9, 3.6, 4.9, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax.shift_arrow(7.7, 2.45, 6.25, 2.45, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    # Axis directional arrows (Price down, Quantity left)
    _draw_axis_dir_arrow(c, 58, 195, 58, 315, S.PRIMARY_NAVY, "navy")
    _draw_axis_dir_arrow(c, 425, 458, 305, 458, S.PRIMARY_NAVY, "navy")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_011.svg")


# =============================================================================
# 15. Figure 3.18: Higher Compensation for Postal Workers (CNX_Econ3e_C03_029)
# =============================================================================

def gen_fig_3_18_postal_workers() -> Path:
    c = S.EconCanvas(
        width=960,
        height=510,
        title="邮政工人薪酬提高与偏好变化：四步分析法",
        subtitle="劳动力成本上升使供给左移（价格上升、数量下降）；偏好转向电子通信使需求左移（价格与数量均下降）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=94, margin_right=36,
        margin_top=104, margin_bottom=78,
        h_gap=112,
    )

    def solve_x(f1, f2, lo=0.5, hi=9.0):
        for _ in range(50):
            mid = (lo + hi) / 2.0
            if f1(mid) < f2(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2.0

    def s0_fn(x: float) -> float:
        return 1.2 + 0.095 * (x ** 2)

    def s1_fn(x: float) -> float:
        return 3.15 + 0.115 * (x ** 2)

    def d0_fn(x: float) -> float:
        return 11.2 - 1.55 * x + 0.055 * (x ** 2)

    def d1_fn(x: float) -> float:
        return d0_fn(x + 1.65)

    # Panel (a): Shift in supply
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格",
        panel_title="(a) 供给移动（薪酬成本上升）",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-58.0, xlabel_offset_y=52.0,
    )
    x0 = solve_x(s0_fn, d0_fn)
    y0 = s0_fn(x0)
    x1 = solve_x(s1_fn, d0_fn)
    y1 = s1_fn(x1)

    ax1.drop_lines(x0, y0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)
    ax1.drop_lines(x1, y1, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)

    ax1.plot_function(d0_fn, 2.3, 8.8, color=S.DEMAND_BLUE, width=2.7, label="*D*_{0}", label_at="end", label_offset=(8, 4), label_size=13.5)
    ax1.plot_function(s0_fn, 1.3, 8.7, color=S.SUPPLY_CRIMSON_LIGHT, width=2.5, label="*S*_{0}", label_at="end", label_offset=(6, -10), label_size=13.5)
    ax1.plot_function(s1_fn, 0.9, 7.6, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*_{1}", label_at="end", label_offset=(6, -10), label_size=13.5)

    ax1.point(x0, y0, label="*E*_{0}", offset=(4, -15), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax1.point(x1, y1, label="*E*_{1}", offset=(2, -16), anchor="middle", color=S.SUPPLY_CRIMSON, radius=5.2, font_size=13.0)

    ax1.shift_arrow(7.7, 7.4, 6.2, 7.4, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax1.shift_arrow(5.0, 4.9, 3.6, 4.9, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax1.shift_arrow(3.9, 3.3, 2.3, 3.3, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    _draw_axis_dir_arrow(c, boxes[0][0] - 42, boxes[0][1] + 220, boxes[0][0] - 42, boxes[0][1] + 100, S.PRIMARY_NAVY, "navy")
    _draw_axis_dir_arrow(c, boxes[0][0] + 240, boxes[0][1] + boxes[0][3] + 34, boxes[0][0] + 135, boxes[0][1] + boxes[0][3] + 34, S.PRIMARY_NAVY, "navy")

    # Panel (b): Shift in demand
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格",
        panel_title="(b) 需求移动（偏好远离邮政）",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-58.0, xlabel_offset_y=52.0,
    )
    x2 = solve_x(s0_fn, d1_fn)
    y2 = s0_fn(x2)

    ax2.drop_lines(x0, y0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)
    ax2.drop_lines(x2, y2, to_x=True, to_y=True, x_label="*Q*_{2}", y_label="*P*_{2}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)

    ax2.plot_function(s0_fn, 1.3, 8.7, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*_{0}", label_at="end", label_offset=(6, -10), label_size=13.5)
    ax2.plot_function(d0_fn, 2.3, 8.8, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*D*_{0}", label_at="end", label_offset=(8, 4), label_size=13.5)
    ax2.plot_function(d1_fn, 0.85, 7.15, color=S.DEMAND_BLUE, width=2.8, label="*D*_{1}", label_at="end", label_offset=(8, 4), label_size=13.5)

    ax2.point(x0, y0, label="*E*_{0}", offset=(0, -16), anchor="middle", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax2.point(x2, y2, label="*E*_{2}", offset=(0, -16), anchor="middle", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)

    ax2.shift_arrow(3.3, 7.8, 1.85, 7.8, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax2.shift_arrow(4.9, 4.9, 3.6, 4.9, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax2.shift_arrow(7.7, 2.45, 6.25, 2.45, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    _draw_axis_dir_arrow(c, boxes[1][0] - 42, boxes[1][1] + 100, boxes[1][0] - 42, boxes[1][1] + 220, S.PRIMARY_NAVY, "navy")
    _draw_axis_dir_arrow(c, boxes[1][0] + 240, boxes[1][1] + boxes[1][3] + 34, boxes[1][0] + 135, boxes[1][1] + boxes[1][3] + 34, S.PRIMARY_NAVY, "navy")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_029.svg")


# =============================================================================
# 16. Figure 3.19: Combined Effect of Decreased Demand & Supply (C03_030)
# =============================================================================

def gen_fig_3_19_combined_shifts() -> Path:
    c = S.EconCanvas(
        width=740,
        height=520,
        title="需求减少与供给减少的综合效应",
        subtitle="两条曲线同时左移必然导致均衡数量下降（Q₀ → Q₃），而均衡价格变动方向不确定",
    )
    ax = c.add_axes(
        112, 86, 560, 348,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-72.0, xlabel_offset_y=54.0,
    )

    def solve_x(f1, f2, lo=0.5, hi=9.2):
        for _ in range(50):
            mid = (lo + hi) / 2.0
            if f1(mid) < f2(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2.0

    # Carefully chosen curves so Q3 < Q2 < Q1 < Q0 are all nicely separated (each gap >= 0.9 units)!
    def s0_fn(x: float) -> float:
        return 1.2 + 0.085 * (x ** 2)

    def s1_fn(x: float) -> float:
        return 2.75 + 0.088 * (x ** 2)

    def d0_fn(x: float) -> float:
        return 12.0 - 1.32 * x + 0.028 * (x ** 2)

    def d1_fn(x: float) -> float:
        return d0_fn(x + 2.65)

    x0 = solve_x(s0_fn, d0_fn)  # E0 (~6.40)
    y0 = s0_fn(x0)
    x1 = solve_x(s1_fn, d0_fn)  # E1 (~5.50)
    y1 = s1_fn(x1)
    x2 = solve_x(s0_fn, d1_fn)  # E2 (~4.45)
    y2 = s0_fn(x2)
    x3 = solve_x(s1_fn, d1_fn)  # E3 (~3.45)
    y3 = s1_fn(x3)

    ax.drop_lines(x0, y0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)
    ax.drop_lines(x1, y1, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)
    ax.drop_lines(x2, y2, to_x=True, to_y=True, x_label="*Q*_{2}", y_label="*P*_{2}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)
    ax.drop_lines(x3, y3, to_x=True, to_y=False, x_label="*Q*_{3}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)

    ax.plot_function(d0_fn, 2.1, 9.0, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*D*_{0}", label_at="end", label_offset=(8, 4), label_size=13.5)
    ax.plot_function(d1_fn, 0.65, 6.55, color=S.DEMAND_BLUE, width=2.8, label="*D*_{1}", label_at="end", label_offset=(10, 6), label_size=13.5)
    ax.plot_function(s0_fn, 1.4, 8.9, color=S.SUPPLY_CRIMSON_LIGHT, width=2.5, label="*S*_{0}", label_at="end", label_offset=(6, -10), label_size=13.5)
    ax.plot_function(s1_fn, 0.9, 8.0, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*_{1}", label_at="end", label_offset=(6, -10), label_size=13.5)

    ax.point(x0, y0, label="*E*_{0}", offset=(8, -14), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax.point(x1, y1, label="*E*_{1}", offset=(2, -16), anchor="middle", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=13.0)
    ax.point(x2, y2, label="*E*_{2}", offset=(0, -16), anchor="middle", color=S.DEMAND_BLUE, radius=5.0, font_size=13.0)
    ax.point(x3, y3, label="*E*_{3}", offset=(-2, -16), anchor="middle", color=S.HIGHLIGHT_AMBER, radius=5.6, font_size=13.5)

    # Shift arrows
    ax.shift_arrow(3.3, 8.2, 1.35, 8.2, color=S.DEMAND_BLUE, arrow_key="blue", width=2.0)
    ax.shift_arrow(7.8, 2.4, 5.8, 2.4, color=S.DEMAND_BLUE, arrow_key="blue", width=2.0)
    ax.shift_arrow(8.2, 7.6, 6.7, 7.6, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.0)
    ax.shift_arrow(3.3, 3.6, 1.8, 3.6, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.0)

    # Double opposing arrows next to Price (ambiguous) and leftward arrow below Quantity
    _draw_axis_dir_arrow(c, 58, 295, 58, 175, S.SUPPLY_CRIMSON, "crimson")
    _draw_axis_dir_arrow(c, 68, 175, 68, 295, S.DEMAND_BLUE, "blue")
    _draw_axis_dir_arrow(c, 455, 466, 330, 466, S.PRIMARY_NAVY, "navy")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_030.svg")


# =============================================================================
# 17. Figure 3.20: Shifts vs. Movements along a Curve (CNX_Econ3e_C03_018)
# =============================================================================

def gen_fig_3_20_shifts_vs_movements() -> Path:
    c = S.EconCanvas(
        width=720,
        height=500,
        title="曲线移动与沿曲线移动的区别",
        subtitle="一条曲线的移动绝不会引起另一条曲线的移动，而是引起沿另一条曲线的点位移动",
    )
    ax = c.add_axes(
        92, 86, 560, 344,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=36.0,
    )

    def d0_fn(x: float) -> float:
        return 10.2 - 1.12 * x + 0.025 * (x ** 2)

    def d1_fn(x: float) -> float:
        return 8.0 - 1.12 * x + 0.025 * (x ** 2)

    def s1_fn(x: float) -> float:
        return 1.3 + 1.65 * (x - 1.0)

    def s2_fn(x: float) -> float:
        return 1.3 + 1.65 * (x - 2.35)

    def s0_fn(x: float) -> float:
        return 1.3 + 1.65 * (x - 3.65)

    def solve_x(f1, f2, lo=0.5, hi=9.0):
        for _ in range(50):
            mid = (lo + hi) / 2.0
            if f1(mid) < f2(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2.0

    ax.plot_function(d0_fn, 1.3, 8.8, color=S.DEMAND_BLUE, width=2.7, label="*D*_{0}", label_at="end", label_offset=(10, 4), label_size=14.0)
    ax.plot_function(d1_fn, 0.9, 8.2, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*D*_{1}", label_at="end", label_offset=(10, 4), label_size=14.0)
    ax.plot_function(s1_fn, 1.5, 5.7, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*_{1}", label_at="end", label_offset=(6, -10), label_size=14.0)
    ax.plot_function(s2_fn, 2.3, 6.5, color=S.ACCENT_TEAL, width=2.7, label="*S*_{2}", label_at="end", label_offset=(6, -10), label_size=14.0)
    ax.plot_function(s0_fn, 3.1, 7.2, color=S.SUPPLY_CRIMSON_LIGHT, width=2.5, label="*S*_{0}", label_at="end", label_offset=(6, -10), label_size=14.0)

    e1x = solve_x(s1_fn, d0_fn); e1y = s1_fn(e1x)
    e2x = solve_x(s2_fn, d0_fn); e2y = s2_fn(e2x)
    e0x = solve_x(s0_fn, d0_fn); e0y = s0_fn(e0x)
    p3x = solve_x(s2_fn, d1_fn); p3y = s2_fn(p3x)

    ax.point(e1x, e1y, label="*E*_{1}", offset=(-4, -17), anchor="middle", color=S.SUPPLY_CRIMSON, radius=5.2, font_size=13.5)
    ax.point(e2x, e2y, label="*E*_{2}", offset=(-2, -17), anchor="middle", color=S.ACCENT_TEAL, radius=5.2, font_size=13.5)
    ax.point(e0x, e0y, label="*E*_{0}", offset=(14, -4), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(p3x, p3y, color=S.DEMAND_BLUE, radius=5.0)

    # Three shift arrows matching original Shift 1, Shift 2, Shift 3
    ax.shift_arrow(6.8, 7.45, 4.3, 7.45, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.2, label="移动 1", label_offset=(0, -14))
    ax.shift_arrow(2.9, 5.4, 4.3, 5.4, color=S.ACCENT_TEAL, arrow_key="teal", width=2.2, label="移动 2", label_offset=(0, -14))
    ax.shift_arrow(7.4, 3.1, 4.9, 3.1, color=S.DEMAND_BLUE, arrow_key="blue", width=2.2, label="移动 3", label_offset=(0, -14))

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_018.svg")


# =============================================================================
# 18. Figure 3.21: A Price Ceiling Example—Rent Control (CNX_Econ3e_C03_012)
# =============================================================================

def gen_fig_3_21_rent_control() -> Path:
    c = S.EconCanvas(
        width=820,
        height=510,
        title="价格上限示例：租金管制",
        subtitle="需求由 D₀ 增至 D₁ 后，若 $500 价格上限阻止租金上涨，供给量停留在 15,000 而需求量增至 19,000，产生短缺",
    )
    ax = c.add_axes(
        104, 88, 658, 344,
        xlim=(8, 24.4),
        ylim=(0, 920),
        xlabel="数量（千套出租房）",
        ylabel="价格（美元/月租金）",
    )
    ax.draw_axes(
        x_ticks=[10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24],
        y_ticks=[0, 100, 200, 300, 400, 500, 600, 700, 800, 900],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v)}" if v > 0 else "0",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )
    ax.draw_axis_break("x", frac=0.06)

    # Exact Table 3.10 data
    s0 = [(12, 400), (15, 500), (17, 600), (19, 700), (20, 800)]
    d0 = [(10, 800), (11, 700), (13, 600), (15, 500), (18, 400)]
    d1 = [(14, 800), (15, 700), (17, 600), (19, 500), (23, 400)]

    # Price ceiling line at $500
    ax.plot_hline(500, color=S.HIGHLIGHT_AMBER, width=2.4)
    ax.text(21.4, 578, "价格上限\n设在此处", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle")

    # Vertical dashed drop lines at 15 and 19
    ax.drop_lines(15, 500, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(19, 500, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    ax.plot_curve([p[0] for p in s0], [p[1] for p in s0], color=S.SUPPLY_CRIMSON, width=2.8, smooth=True, label="*S*_{0}", label_at="end", label_offset=(10, -4), label_size=14.0)
    ax.plot_curve([p[0] for p in d0], [p[1] for p in d0], color=S.DEMAND_BLUE_LIGHT, width=2.6, smooth=True, label="*D*_{0}", label_at="start", label_offset=(8, -14), label_size=14.0)
    ax.plot_curve([p[0] for p in d1], [p[1] for p in d1], color=S.DEMAND_BLUE, width=2.8, smooth=True, label="*D*_{1}", label_at="start", label_offset=(8, -14), label_size=14.0)

    for pts, col in [(s0, S.SUPPLY_CRIMSON), (d0, S.DEMAND_BLUE_LIGHT), (d1, S.DEMAND_BLUE)]:
        for q, p in pts:
            if (q, p) not in ((15, 500), (17, 600), (19, 500)):
                ax.point(q, p, color=col, radius=4.0)

    ax.point(15, 500, label="*E*_{0}", offset=(0, -18), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(17, 600, label="*E*_{1}", offset=(0, -18), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(19, 500, color=S.HIGHLIGHT_AMBER, radius=5.2)

    # Curly brace below [15, 19] at $500
    pb1 = ax.pt(15.1, 478)
    pb2 = ax.pt(18.9, 478)
    c.add("annotations", f'<path d="{_curly_brace_path(pb1, pb2, height=13.0, side=1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>')
    c.add_text(
        (pb1[0] + pb2[0]) / 2.0, pb1[1] + 54,
        "价格上限导致的\n超额需求（短缺）",
        font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_012.svg")


# =============================================================================
# 19. Figure 3.22: European Wheat Prices: A Price Floor (CNX_Econ3e_C03_013)
# =============================================================================

def gen_fig_3_22_price_floor() -> Path:
    c = S.EconCanvas(
        width=720,
        height=510,
        title="欧洲小麦价格：价格下限示例",
        subtitle="价格下限 *P*_{f} 高于均衡价格 *P*_{0}，导致供给量 *Q*_{s} 超过需求量 *Q*_{d}，产生超额供给（过剩）",
    )
    ax = c.add_axes(
        92, 86, 566, 350,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=40.0,
    )

    def d_fn(x: float) -> float:
        return 11.2 - 1.48 * x + 0.05 * (x ** 2)

    def s_fn(x: float) -> float:
        return 1.3 + 0.45 * x + 0.075 * (x ** 2)

    def solve_x(f1, f2, lo=0.5, hi=9.2):
        for _ in range(50):
            mid = (lo + hi) / 2.0
            if f1(mid) < f2(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2.0

    q0 = solve_x(s_fn, d_fn)
    p0 = s_fn(q0)
    pf = 6.55
    qd = solve_x(lambda x: pf, d_fn)
    qs = solve_x(s_fn, lambda x: pf)

    # Price floor line
    ax.plot_hline(pf, color=S.HIGHLIGHT_AMBER, width=2.4)
    ax.text(6.6, pf - 0.55, "价格下限设在此处", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="start")

    ax.drop_lines(q0, p0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax.drop_lines(qd, pf, to_x=True, to_y=False, x_label="*Q*_{d}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax.drop_lines(qs, pf, to_x=True, to_y=False, x_label="*Q*_{s}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    # P_f tick label on Y-axis
    c.add_text(ax.x0 - 10, ax.ty(pf), "*P*_{f}", font_size=13.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")

    ax.plot_function(d_fn, 1.9, 8.9, color=S.DEMAND_BLUE, width=2.8, label="*D*", label_at="start", label_offset=(-4, -14), label_anchor="middle", label_size=14.5)
    ax.plot_function(s_fn, 1.2, 7.1, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*", label_at="end", label_offset=(6, -12), label_size=14.5)

    ax.point(q0, p0, label="*E*_{0}", offset=(0, -17), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(qd, pf, color=S.DEMAND_BLUE, radius=5.0)
    ax.point(qs, pf, color=S.SUPPLY_CRIMSON, radius=5.0)

    # Curly brace above [qd, qs]
    pb1 = ax.pt(qd + 0.08, pf + 0.30)
    pb2 = ax.pt(qs - 0.08, pf + 0.30)
    c.add("annotations", f'<path d="{_curly_brace_path(pb1, pb2, height=13.0, side=-1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>')
    c.add_text(
        (pb1[0] + pb2[0]) / 2.0, pb1[1] - 36,
        "超额供给（过剩）",
        font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_013.svg")


# =============================================================================
# 20. Figure 3.23: Consumer and Producer Surplus (CNX_Econ3e_C03_015)
# =============================================================================

def gen_fig_3_23_surplus() -> Path:
    c = S.EconCanvas(
        width=740,
        height=540,
        title="消费者剩余与生产者剩余",
        subtitle="市场均衡点 E（2,800 万，$80）上方的区域 F 为消费者剩余，下方的区域 G 为生产者剩余",
    )
    ax = c.add_axes(
        96, 86, 578, 378,
        xlim=(0, 44),
        ylim=(0, 162),
        xlabel="数量（百万）",
        ylabel="价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[10, 14, 20, 28, 30],
        y_ticks=[20, 40, 60, 80, 90, 100, 120],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v)}",
        ylabel_pos="left",
        ylabel_offset_x=-56.0,
        xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )

    # Strictly decreasing smooth convex demand curve passing exactly through J(20, 90) and E(28, 80)
    # Using y = A + B * exp(-0.045 * q):
    # exp(-0.9) = 0.40656966, exp(-1.26) = 0.28365403 -> B = 10 / 0.12291563 = 81.3566, A = 56.9229
    def d_fn(q: float) -> float:
        return 56.9229 + 81.3566 * math.exp(-0.045 * q)

    # Fit S(q) through (0, 30), (14, 45), (28, 80):
    def s_fn(q: float) -> float:
        return 30.0 + 0.3571 * q + 0.05102 * (q ** 2)

    # Shaded CS (F) and PS (G)
    qs_fill = [28.0 * i / 80 for i in range(81)]
    ax.shade_between(qs_fill, [d_fn(q) for q in qs_fill], [80.0] * len(qs_fill), color=S.DEMAND_BLUE, opacity=0.16)
    ax.shade_between(qs_fill, [80.0] * len(qs_fill), [s_fn(q) for q in qs_fill], color=S.SUPPLY_CRIMSON, opacity=0.15)

    ax.drop_lines(28, 80, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    ax.plot_function(d_fn, 0.0, 38.0, color=S.DEMAND_BLUE, width=2.8, label="*D*", label_at="end", label_offset=(10, 4), label_size=14.5)
    ax.plot_function(s_fn, 0.0, 40.5, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*", label_at="end", label_offset=(6, -12), label_size=14.5)

    ax.point(28, 80, label="*E*", offset=(14, -10), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)
    ax.point(20, 90, label="J", offset=(6, -15), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=13.5)
    ax.point(14, 45, label="K", offset=(10, 14), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=13.5)

    # Region labels F / Consumer surplus and G / Producer surplus
    ax.text(6.2, 108, "F", font_size=16.0, color=S.DEMAND_BLUE, weight="700")
    ax.text(11.0, 88, "消费者剩余", font_size=13.5, color=S.DEMAND_BLUE, weight="700")
    ax.text(11.0, 71, "生产者剩余", font_size=13.5, color=S.SUPPLY_CRIMSON, weight="700")
    ax.text(6.2, 54, "G", font_size=16.0, color=S.SUPPLY_CRIMSON, weight="700")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_015.svg")


# =============================================================================
# 21. Figure 3.24: Efficiency and Price Floors/Ceilings (CNX_Econ3e_C03_028)
# =============================================================================

def gen_fig_3_24_surplus_controls() -> Path:
    c = S.EconCanvas(
        width=980,
        height=510,
        title="价格上限与价格下限对市场效率的影响",
        subtitle="价格管制减少交易量，不仅在买卖双方间转移部分剩余，还造成社会总剩余的净减少（无谓损失）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=88, margin_right=32,
        margin_top=104, margin_bottom=68,
        h_gap=100,
    )

    # Panel (a): Price ceiling
    ax1 = c.add_axes(
        *boxes[0], xlim=(6000, 31000), ylim=(100, 1150),
        xlabel="*Q*", ylabel="*P*",
        panel_title="(a) 价格上限减少社会总剩余",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-62.0, xlabel_offset_y=40.0,
    )

    def d_a(q: float) -> float:
        u = (q - 6000.0) / 10000.0  # q=6k->0, q=15k->0.9, q=20k->1.4
        return 1040.0 - 385.0 * u + 50.5 * (u ** 2)  # d(6k)=1040, d(15k)=734.4, d(20k)=600.0

    def s_a(q: float) -> float:
        u = (q - 6000.0) / 10000.0  # s(6k)=240, s(15k)=400, s(20k)=600
        return 240.0 + 34.92 * u + 158.73 * (u ** 2)

    q_left = [6000 + (15000 - 6000) * i / 40 for i in range(41)]
    q_mid = [15000 + (20000 - 15000) * i / 30 for i in range(31)]

    # Shaded regions: T (CS top), V (CS gained from PS), X (remaining PS), U+W (DWL hatched amber)
    ax1.shade_between(q_left, [d_a(q) for q in q_left], [600.0] * len(q_left), color=S.DEMAND_BLUE, opacity=0.16)
    ax1.shade_between(q_left, [600.0] * len(q_left), [400.0] * len(q_left), color=S.ACCENT_TEAL, opacity=0.15)
    ax1.shade_between(q_left, [400.0] * len(q_left), [s_a(q) for q in q_left], color=S.SUPPLY_CRIMSON, opacity=0.15)
    ax1.shade_between(q_mid, [d_a(q) for q in q_mid], [600.0] * len(q_mid), color=S.HIGHLIGHT_AMBER, hatch_id="hatch-amber")
    ax1.shade_between(q_mid, [600.0] * len(q_mid), [s_a(q) for q in q_mid], color=S.HIGHLIGHT_AMBER, hatch_id="hatch-amber")

    ax1.plot_hline(400, color=S.HIGHLIGHT_AMBER, width=2.3)
    ax1.drop_lines(20000, 600, to_x=True, to_y=True, x_label="20,000", y_label="$600", color=S.ACCENT_PURPLE, dash="5,4", font_size=11.5)
    ax1.drop_lines(15000, d_a(15000), to_x=True, to_y=False, x_label="15,000", color=S.ACCENT_PURPLE, dash="5,4", font_size=11.5)
    c.add_text(ax1.x0 - 10, ax1.ty(400), "$400", font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")

    ax1.plot_function(d_a, 6000, 29500, color=S.DEMAND_BLUE, width=2.7, label="*D*", label_at="end", label_offset=(6, 14), label_size=14.0)
    ax1.plot_function(s_a, 6000, 25500, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*", label_at="end", label_offset=(6, -10), label_size=14.0)

    ax1.text(10500, 740, "T", font_size=14.5, color=S.DEMAND_BLUE, weight="700")
    ax1.text(16700, 650, "U", font_size=13.5, color=S.HIGHLIGHT_AMBER, weight="700")
    ax1.text(10500, 500, "V", font_size=14.5, color=S.ACCENT_TEAL, weight="700")
    ax1.text(16700, 520, "W", font_size=13.5, color=S.HIGHLIGHT_AMBER, weight="700")
    ax1.text(9800, 345, "X", font_size=14.5, color=S.SUPPLY_CRIMSON, weight="700")
    ax1.text(27500, 485, "价格上限", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle")

    # Panel (b): Price floor at $12 (Equilibrium: Q=1,800, P=$8; Floor Q=1,400)
    ax2 = c.add_axes(
        *boxes[1], xlim=(700, 2650), ylim=(0, 20.5),
        xlabel="*Q*", ylabel="*P*",
        panel_title="(b) 价格下限减少社会总剩余",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-50.0, xlabel_offset_y=40.0,
    )

    def d_b(q: float) -> float:
        u = (q - 700.0) / 1000.0  # q=700->0, q=1400->0.7, q=1800->1.1
        # d(0)=18.0, d(0.7)=12.0, d(1.1)=8.0?
        # 0.7b+0.49a = -6 => b+0.7a = -8.571; 1.1b+1.21a = -10 => b+1.1a = -9.091 => a=-1.3? Want convex (+a)!
        # Set d(0)=19.8: 0.7b+0.49a = -7.8 (b+0.7a=-11.143); 1.1b+1.21a=-11.8 (b+1.1a=-10.727) => 0.4a=0.416 => a=1.04, b=-11.87
        return 19.8 - 11.871 * u + 1.04 * (u ** 2)

    def s_b(q: float) -> float:
        u = (q - 700.0) / 1000.0  # s(0)=2.2, s(1.1)=8.0, s(1.8)=16.0
        return 2.2 + 3.0 * u + 2.066 * (u ** 2)  # s(0)=2.2, s(1.1)=8.0, s(0.7)=5.31

    qb_left = [700 + (1400 - 700) * i / 40 for i in range(41)]
    qb_mid = [1400 + (1800 - 1400) * i / 30 for i in range(31)]

    ax2.shade_between(qb_left, [d_b(q) for q in qb_left], [12.0] * len(qb_left), color=S.DEMAND_BLUE, opacity=0.16)
    ax2.shade_between(qb_left, [12.0] * len(qb_left), [8.0] * len(qb_left), color=S.ACCENT_TEAL, opacity=0.15)
    ax2.shade_between(qb_left, [8.0] * len(qb_left), [s_b(q) for q in qb_left], color=S.SUPPLY_CRIMSON, opacity=0.15)
    ax2.shade_between(qb_mid, [d_b(q) for q in qb_mid], [8.0] * len(qb_mid), color=S.HIGHLIGHT_AMBER, hatch_id="hatch-amber")
    ax2.shade_between(qb_mid, [8.0] * len(qb_mid), [s_b(q) for q in qb_mid], color=S.HIGHLIGHT_AMBER, hatch_id="hatch-amber")

    ax2.plot_hline(12.0, color=S.HIGHLIGHT_AMBER, width=2.3)
    ax2.drop_lines(1800, 8.0, to_x=True, to_y=True, x_label="1,800", y_label="$8", color=S.ACCENT_PURPLE, dash="5,4", font_size=11.5)
    ax2.drop_lines(1400, 12.0, to_x=True, to_y=False, x_label="1,400", color=S.ACCENT_PURPLE, dash="5,4", font_size=11.5)
    c.add_text(ax2.x0 - 10, ax2.ty(12.0), "$12", font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")

    ax2.plot_function(d_b, 700, 2500, color=S.DEMAND_BLUE, width=2.7, label="*D*", label_at="end", label_offset=(6, 6), label_size=14.0)
    ax2.plot_function(s_b, 700, 2500, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*", label_at="end", label_offset=(6, -10), label_size=14.0)

    ax2.text(980, 14.3, "G", font_size=14.5, color=S.DEMAND_BLUE, weight="700")
    ax2.text(1050, 10.0, "H", font_size=14.5, color=S.ACCENT_TEAL, weight="700")
    ax2.text(1535, 9.5, "J", font_size=13.5, color=S.HIGHLIGHT_AMBER, weight="700")
    ax2.text(1050, 6.2, "I", font_size=14.5, color=S.SUPPLY_CRIMSON, weight="700")
    ax2.text(1535, 6.8, "K", font_size=13.5, color=S.HIGHLIGHT_AMBER, weight="700")
    ax2.text(2380, 10.6, "价格下限", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C03_028.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_3_2_gas_demand(),
        gen_fig_3_3_gas_supply(),
        gen_fig_3_4_gas_equilibrium(),
        gen_fig_3_5_car_demand_shifts(),
        gen_fig_3_6_demand_step1(),
        gen_fig_3_7_demand_step2(),
        gen_fig_3_8_demand_step3(),
        gen_fig_3_10_car_supply_shifts(),
        gen_fig_3_11_supply_step1(),
        gen_fig_3_12_supply_step2(),
        gen_fig_3_13_supply_step3(),
        gen_fig_3_14_supply_step4(),
        gen_fig_3_16_salmon_fishing(),
        gen_fig_3_17_print_news(),
        gen_fig_3_18_postal_workers(),
        gen_fig_3_19_combined_shifts(),
        gen_fig_3_20_shifts_vs_movements(),
        gen_fig_3_21_rent_control(),
        gen_fig_3_22_price_floor(),
        gen_fig_3_23_surplus(),
        gen_fig_3_24_surplus_controls(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
