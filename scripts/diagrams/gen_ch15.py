# -*- coding: utf-8 -*-
"""
Chapter 15 (Poverty and Economic Inequality)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 4 Chapter 15 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C14_002.svg  (Figure 15.3: The Poverty Trap in Action)
  2. CNX_Econ3e_C14_003.svg  (Figure 15.4: Loosening the Poverty Trap)
  3. CNX_Econ3e_C14_006.svg  (Figure 15.9: Why Would Wages Rise for High-Skilled Labor?)
  4. CNX_Econ3e_C14_009.svg  (Figure 15.10: The Tradeoff between Incentives and Economic Equality)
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


def _solve_x(f1, f2, lo: float = 0.2, hi: float = 9.8) -> float:
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if f1(mid) < f2(mid):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def _draw_leisure_labor_axis_arrows(c: S.EconCanvas, ax: S.Axes) -> None:
    """Draw the signature dual-direction Leisure (→) / Labor (←) arrows below the X-axis."""
    y1 = ax.y0 + ax.h + 44.0
    y2 = ax.y0 + ax.h + 68.0
    x_left = ax.x0 + 8.0
    x_right = ax.x0 + ax.w - 10.0

    # Row 1: Leisure (hours) -> pointing right
    arrow1_end = ax.x0 + ax.w * 0.62
    c.add(
        "ui",
        f'<line x1="{x_left:.1f}" y1="{y1:.1f}" x2="{arrow1_end:.1f}" y2="{y1:.1f}" '
        f'stroke="{S.PRIMARY_NAVY}" stroke-width="1.8" marker-end="url(#arrow-sm-navy)"/>',
    )
    c.add_text(
        arrow1_end + 10.0, y1,
        "闲暇（小时）",
        font_size=12.5, color=S.PRIMARY_NAVY, weight="700", anchor="start", layer="ui",
    )

    # Row 2: Labor (hours) <- pointing left
    arrow2_end = ax.x0 + ax.w * 0.34
    c.add_text(
        arrow2_end - 10.0, y2,
        "劳动（小时）",
        font_size=12.5, color=S.PRIMARY_NAVY, weight="700", anchor="end", layer="ui",
    )
    c.add(
        "ui",
        f'<line x1="{x_right:.1f}" y1="{y2:.1f}" x2="{arrow2_end:.1f}" y2="{y2:.1f}" '
        f'stroke="{S.PRIMARY_NAVY}" stroke-width="1.8" marker-end="url(#arrow-sm-navy)"/>',
    )


# =============================================================================
# 1. Figure 15.3: The Poverty Trap in Action (CNX_Econ3e_C14_002)
# =============================================================================

def gen_fig_15_3_poverty_trap() -> Path:
    c = S.EconCanvas(
        width=820,
        height=570,
        title="运作中的贫困陷阱",
        subtitle="初始选择 *A* 点为 500 小时闲暇（2,000 小时工作）与 $16,000 收入；$18,000 保障收入线使工作 0 至 2,250 小时总收入完全持平",
    )
    ax = c.add_axes(
        118, 86, 646, 380,
        xlim=(0, 2780),
        ylim=(0, 26000),
        xlabel="",
        ylabel="收入（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 500, 1000, 1500, 2000, 2500],
        y_ticks=[0, 5000, 10000, 15000, 20000, 25000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v):,}",
        y_tick_labels={
            0: "$0",
            5000: "$5,000",
            10000: "$10,000",
            15000: "",   # Drawn below with slight nudge so $15,000 and $16,000 never crowd
            20000: "$20,000",
            25000: "$25,000",
        },
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-76.0,
        tick_font_size=11.0,
    )
    _draw_leisure_labor_axis_arrows(c, ax)

    # Custom cleanly spaced ticks for $15,000, $16,000, $18,000
    c.add_text(ax.x0 - 10.0, ax.ty(15000) + 4.5, "$15,000", font_size=10.8, color=S.TEXT_MUTED, weight="500", anchor="end", layer="ui")
    c.add_text(ax.x0 - 10.0, ax.ty(16000) - 2.5, "$16,000", font_size=11.0, color=S.ACCENT_PURPLE, weight="700", anchor="end", layer="ui")
    c.add_text(ax.x0 - 10.0, ax.ty(18000), "$18,000", font_size=11.0, color=S.SUPPLY_CRIMSON, weight="700", anchor="end", layer="ui")
    for yv in (16000, 18000):
        py = ax.ty(yv)
        c.add("grid", f'<line x1="{ax.x0 - 5:.1f}" y1="{py:.1f}" x2="{ax.x0:.1f}" y2="{py:.1f}" stroke="{S.PRIMARY_NAVY}" stroke-width="1.2"/>')

    # Dashed guides for point A (500, $16,000) and (0..250, $18,000)
    ax.drop_lines(500, 16000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(250, 18000, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    # Original budget line without assistance: (0, $20,000) -> (2500, $0)
    ax.plot_curve(
        [0, 2500], [20000, 0],
        color=S.DEMAND_BLUE, width=2.7,
    )

    # New kinked budget line with $18,000 guaranteed income (100% phase-out):
    # (0, $20,000) -> (250, $18,000) -> (2720, $18,000)
    ax.plot_curve(
        [0, 250, 2720], [20000, 18000, 18000],
        color=S.SUPPLY_CRIMSON, width=3.1,
    )

    # Point A
    ax.point(500, 16000, label="*A*", offset=(14, -10), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)

    # Clear callout label on flat poverty-trap segment
    ax.text(
        1750, 19250,
        "保障收入线（$18,000）",
        font_size=12.0, color=S.SUPPLY_CRIMSON, weight="700", anchor="middle",
    )

    # Compact legend in top-right open area
    c.add_legend(
        486, 96,
        items=[
            {"label": "原预算约束线（无政府补助）", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "含保障收入的新预算线（贫困陷阱）", "kind": "line", "color": S.SUPPLY_CRIMSON},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_002.svg")


# =============================================================================
# 2. Figure 15.4: Loosening the Poverty Trap (CNX_Econ3e_C14_003)
# =============================================================================

def gen_fig_15_4_loosening_trap() -> Path:
    c = S.EconCanvas(
        width=820,
        height=575,
        title="缓解贫困陷阱：每赚取 $1 仅扣减 50 美分政府援助",
        subtitle="放缓补助退坡后预算线上移至 ($0, $28,000)—(2,500, $18,000)；受助者可选工作时长相同的 *R* 点，或闲暇更多的 *S* 点",
    )
    ax = c.add_axes(
        118, 86, 646, 384,
        xlim=(0, 2780),
        ylim=(0, 31200),
        xlabel="",
        ylabel="收入（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 500, 1000, 1500, 2000, 2500],
        y_ticks=[0, 5000, 10000, 15000, 20000, 25000, 30000],
        x_fmt=lambda v: f"{int(v):,}",
        y_tick_labels={
            0: "$0",
            5000: "$5,000",
            10000: "$10,000",
            15000: "",   # Drawn with gentle downward offset to avoid $16,000 collision
            20000: "$20,000",
            25000: "$25,000",
            30000: "$30,000",
        },
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-76.0,
        tick_font_size=11.0,
    )
    _draw_leisure_labor_axis_arrows(c, ax)

    # Cleanly spaced custom labels for $15,000, $16,000, $18,000, $28,000
    c.add_text(ax.x0 - 10.0, ax.ty(15000) + 5.5, "$15,000", font_size=10.5, color=S.TEXT_MUTED, weight="500", anchor="end", layer="ui")
    c.add_text(ax.x0 - 10.0, ax.ty(16000) - 2.5, "$16,000", font_size=10.8, color=S.ACCENT_PURPLE, weight="700", anchor="end", layer="ui")
    c.add_text(ax.x0 - 10.0, ax.ty(18000), "$18,000", font_size=10.8, color=S.ACCENT_PURPLE, weight="700", anchor="end", layer="ui")
    c.add_text(ax.x0 - 10.0, ax.ty(28000), "$28,000", font_size=10.8, color=S.DEMAND_BLUE, weight="700", anchor="end", layer="ui")
    for yv in (16000, 18000, 28000):
        py = ax.ty(yv)
        c.add("grid", f'<line x1="{ax.x0 - 5:.1f}" y1="{py:.1f}" x2="{ax.x0:.1f}" y2="{py:.1f}" stroke="{S.PRIMARY_NAVY}" stroke-width="1.2"/>')

    # Dashed purple box for $18,000 guaranteed floor at 2,500 hrs leisure
    ax.drop_lines(2500, 18000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="6,4", width=1.65)
    # Dashed drop lines for original preferred choice P (500, $16,000)
    ax.drop_lines(500, 16000, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    # Original lower budget constraint: (0, $20,000) -> (2500, $0)
    ax.plot_curve(
        [0, 2500], [20000, 0],
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
    )
    # New higher budget constraint (50% benefit reduction): (0, $28,000) -> (2500, $18,000)
    ax.plot_curve(
        [0, 2500], [28000, 18000],
        color=S.DEMAND_BLUE, width=3.0,
    )

    # Exact Table 15.4 points P (500, 16000), R (500, 26000), S (1000, 24000)
    ax.point(500, 16000, label="*P*", offset=(13, -10), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=14.0)
    ax.point(500, 26000, label="*R*", offset=(11, -13), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=14.0)
    ax.point(1000, 24000, label="*S*", offset=(11, -13), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=14.0)

    # Legend in upper-right open area
    c.add_legend(
        482, 96,
        items=[
            {"label": "原预算约束线（无政府补助）", "kind": "line", "color": S.DEMAND_BLUE_LIGHT},
            {"label": "新预算约束线（每赚 $1 扣减 $0.50）", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "$18,000 基本保障收入基准", "kind": "dashed", "color": S.ACCENT_PURPLE},
        ],
        font_size=10.6,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_003.svg")


# =============================================================================
# 3. Figure 15.9: Why Would Wages Rise for High-Skilled Labor?
# (CNX_Econ3e_C14_006)
# =============================================================================

def gen_fig_15_9_high_skilled_wages() -> Path:
    c = S.EconCanvas(
        width=800,
        height=520,
        title="为什么高技能劳动力的工资会上升？",
        subtitle="尽管大学毕业生增加使供给右移（*S*_{0} → *S*_{1}），但需求右移幅度更大（*D*_{0} → *D*_{1}），推动就业与工资同步上升",
    )
    ax = c.add_axes(
        96, 86, 646, 358,
        xlim=(0, 10.6),
        ylim=(0, 10.6),
        xlabel="高技能劳动力数量",
        ylabel="工资",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-48.0, xlabel_offset_y=42.0,
    )

    # Smooth convex curves matching original geometry:
    # Supply shifts right S0 -> S1; Demand shifts right even more D0 -> D1 so W1 > W0 and Q1 > Q0
    def s0_fn(x: float) -> float:
        return 2.4 + 0.20 * x + 0.095 * (x ** 2)

    def s1_fn(x: float) -> float:
        return s0_fn(max(0.0, x - 1.15))

    def d0_fn(x: float) -> float:
        return 1.6 + 14.5 * math.exp(-0.42 * x)

    def d1_fn(x: float) -> float:
        return 2.5 + 14.5 * math.exp(-0.42 * (x - 1.85))

    q0 = _solve_x(s0_fn, d0_fn, lo=1.5, hi=7.5)
    w0 = s0_fn(q0)
    q1 = _solve_x(s1_fn, d1_fn, lo=3.0, hi=9.0)
    w1 = s1_fn(q1)

    # Dashed guides for E0 and E1
    ax.drop_lines(
        q0, w0, to_x=True, to_y=True,
        x_label="*Q*_{0}", y_label="*W*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )
    ax.drop_lines(
        q1, w1, to_x=True, to_y=True,
        x_label="*Q*_{1}", y_label="*W*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )

    # Plot curves
    ax.plot_function(
        s0_fn, 0.7, 6.7,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*S*_{0}", label_at="end", label_offset=(6, -12), label_size=14.0,
    )
    ax.plot_function(
        s1_fn, 1.5, 7.6,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*_{1}", label_at="end", label_offset=(6, -12), label_size=14.0,
    )
    ax.plot_function(
        d0_fn, 1.9, 8.2,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(8, 2), label_size=14.0,
    )
    ax.plot_function(
        d1_fn, 3.6, 9.6,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(8, 2), label_size=14.0,
    )

    # Shift arrows cleanly between curves (S0 -> S1 and D0 -> D1)
    ax.shift_arrow(2.15, 3.25, 3.05, 3.25, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.0)
    ax.shift_arrow(2.55, 7.65, 4.18, 7.65, color=S.DEMAND_BLUE, arrow_key="blue", width=2.2)

    # Equilibria E0 and E1
    ax.point(q0, w0, label="*E*_{0}", offset=(14, 2), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(q1, w1, label="*E*_{1}", offset=(12, -14), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_006.svg")


# =============================================================================
# 4. Figure 15.10: Tradeoff between Incentives and Economic Equality
# (CNX_Econ3e_C14_009)
# =============================================================================

def gen_fig_15_10_equality_tradeoff() -> Path:
    c = S.EconCanvas(
        width=960,
        height=500,
        title="激励与经济平等之间的权衡取舍",
        subtitle="社会可能面临纯粹的平等—产出权衡（a），也可能在初期同步提高平等与产出、随后才面临权衡（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=36,
        margin_top=106, margin_bottom=72,
        h_gap=96,
    )

    # Panel (a): Always downward-sloping concave tradeoff
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 10.0), ylim=(0, 10.0),
        xlabel="平等程度", ylabel="经济产出",
        panel_title="(a) 提高平等程度总是会减少产出",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=36.0,
    )

    def curve_a(x: float) -> float:
        r = max(0.0, 1.0 - (x / 7.8) ** 2.1)
        return 7.6 * (r ** (1.0 / 2.1))

    xs_a = [7.8 * (i / 120.0) for i in range(121)]
    ys_a = [curve_a(x) for x in xs_a]
    ax1.plot_curve(xs_a, ys_a, color=S.DEMAND_BLUE, width=2.9)

    xa, xb = 2.45, 7.05
    ax1.point(xa, curve_a(xa), label="*A*", offset=(8, -14), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=14.0)
    ax1.point(xb, curve_a(xb), label="*B*", offset=(14, -4), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=14.0)

    # Panel (b): Rising then flat plateau then steep downward tradeoff
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 10.0), ylim=(0, 10.0),
        xlabel="平等程度", ylabel="经济产出",
        panel_title="(b) 平等与产出先同步上升，随后才面临权衡",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=36.0,
    )

    # Smooth arch peaking at x_peak = 3.15, y_peak = 8.15, hitting y=0 at x=8.75
    def curve_b(x: float) -> float:
        if x <= 3.15:
            return 8.15 - 0.175 * ((3.15 - x) ** 2)
        return max(0.0, 8.15 * (1.0 - ((x - 3.15) / 5.60) ** 2.15))

    xs_b = [8.75 * (i / 140.0) for i in range(141)]
    ys_b = [curve_b(x) for x in xs_b]
    ax2.plot_curve(xs_b, ys_b, color=S.DEMAND_BLUE, width=2.9)

    xc, xd, xe, xf = 0.85, 2.25, 4.35, 7.80
    ax2.point(xc, curve_b(xc), label="*C*", offset=(-6, -15), anchor="middle", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax2.point(xd, curve_b(xd), label="*D*", offset=(-4, -16), anchor="middle", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax2.point(xe, curve_b(xe), label="*E*", offset=(4, -16), anchor="middle", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax2.point(xf, curve_b(xf), label="*F*", offset=(14, -4), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_009.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_15_3_poverty_trap(),
        gen_fig_15_4_loosening_trap(),
        gen_fig_15_9_high_skilled_wages(),
        gen_fig_15_10_equality_tradeoff(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
