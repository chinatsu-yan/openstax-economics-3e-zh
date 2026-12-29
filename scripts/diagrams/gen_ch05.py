# -*- coding: utf-8 -*-
"""
Chapter 05 (Elasticity) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 10 Chapter 05 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C05_003.svg  (Figure 5.2: Calculating the Price Elasticity of Demand)
  2. CNX_Econ3e_C05_023.svg  (Figure 5.3: Price Elasticity of Supply)
  3. CNX_Econ3e_C05_006.svg  (Figure 5.4: Infinite Elasticity)
  4. CNX_Econ3e_C05_008.svg  (Figure 5.5: Zero Elasticity)
  5. CNX_Econ_C05_016.svg    (Figure 5.6: A Constant Unitary Elasticity Demand Curve)
  6. CNX_Econ3e_C05_017.svg  (Figure 5.7: A Constant Unitary Elasticity Supply Curve)
  7. CNX_Econ3e_C05_019.svg  (Figure 5.8: Passing along Cost Savings to Consumers)
  8. CNX_Econ3e_C05_020.svg  (Figure 5.9: Passing along Higher Costs to Consumers)
  9. CNX_Econ3e_C05_025.svg  (Figure 5.10: Elasticity and Tax Incidence)
 10. CNX_Econ3e_C05_021.svg  (Figure 5.11: How a Shift in Supply Can Affect Price or Quantity)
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
    height: float = 12.0,
    side: float = 1.0,
) -> str:
    """
    Generate a clean curly brace SVG path spanning from p1 to p2,
    bulging perpendicular to the segment by `height * side` px.
    """
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return ""
    ux, uy = dx / L, dy / L
    # Unit normal (rotated 90 deg)
    nx, ny = -uy * side, ux * side

    def pt(t: float, n: float) -> Tuple[float, float]:
        return (x1 + dx * t + nx * n, y1 + dy * t + ny * n)

    a0 = pt(0.0, 0.0)
    a1 = pt(0.04, height * 0.45)
    a2 = pt(0.18, height * 0.45)
    m1 = pt(0.42, height * 0.48)
    tip = pt(0.50, height)
    m2 = pt(0.58, height * 0.48)
    b2 = pt(0.82, height * 0.45)
    b1 = pt(0.96, height * 0.45)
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


# =============================================================================
# Figure 5.2: Calculating the Price Elasticity of Demand (CNX_Econ3e_C05_003)
# =============================================================================

def gen_fig_5_2_demand_elasticity() -> Path:
    c = S.EconCanvas(
        width=780,
        height=510,
        title="计算需求价格弹性",
        subtitle="沿线性需求曲线不同点位之间的价格（P）与需求量（Q）组合",
    )
    ax = c.add_axes(
        92, 95, 620, 345,
        xlim=(1500, 3120),
        ylim=(40, 152),
        xlabel="数量（*Q*）",
        ylabel="价格（*P*）",
    )
    ax.draw_axes(
        x_ticks=[1500, 2000, 2500, 3000],
        y_ticks=[40, 60, 90, 120, 150],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v)}",
        origin_label=None,
    )

    # Exact linear demand points: P = 210 - 0.05 Q
    points = [
        ("H", 1600, 130, (8, -14), "start"),
        ("G", 1800, 120, (8, -14), "start"),
        ("F", 2000, 110, (10, -13), "start"),
        ("E", 2200, 100, (10, -13), "start"),
        ("D", 2400, 90, (-10, 16), "end"),
        ("C", 2600, 80, (-10, 16), "end"),
        ("B", 2800, 70, (-10, 16), "end"),
        ("A", 3000, 60, (-12, 16), "end"),
    ]
    xs = [p[1] for p in points]
    ys = [p[2] for p in points]
    ax.plot_curve(
        xs, ys, color=S.DEMAND_BLUE, width=2.8,
        label="需求曲线 *D*", label_at="end", label_offset=(12, -16), label_anchor="start",
    )

    # Curly braces highlighting intervals H-G (below-left) and B-A (above-right)
    # matching original Fig 5.2
    pH = ax.pt(1600, 130)
    pG = ax.pt(1800, 120)
    # Shift perpendicular slightly away from the line
    brace_hg = _curly_brace_path((pH[0] - 8, pH[1] + 22), (pG[0] - 8, pG[1] + 22), height=14.0, side=1.0)
    c.add("annotations", f'<path d="{brace_hg}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2" stroke-linecap="round"/>')
    c.add_text(
        (pH[0] + pG[0]) / 2.0 - 18, (pH[1] + pG[1]) / 2.0 + 48,
        "高价区间（G 至 H）", font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="600", anchor="middle", halo=True,
    )

    pB = ax.pt(2800, 70)
    pA = ax.pt(3000, 60)
    brace_ba = _curly_brace_path((pB[0] + 6, pB[1] - 20), (pA[0] + 6, pA[1] - 20), height=14.0, side=-1.0)
    c.add("annotations", f'<path d="{brace_ba}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2" stroke-linecap="round"/>')
    c.add_text(
        (pB[0] + pA[0]) / 2.0 + 14, (pB[1] + pA[1]) / 2.0 - 44,
        "低价区间（B 至 A）", font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="600", anchor="middle", halo=True,
    )

    # Plot all 8 points and coordinates cleanly
    for name, q, p, off, anc in points:
        lbl = f"{name} ({q:,}, ${p})"
        ax.point(q, p, label=lbl, offset=off, anchor=anc, color=S.DEMAND_BLUE, radius=4.6, font_size=11.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_003.svg")


# =============================================================================
# Figure 5.3: Price Elasticity of Supply (CNX_Econ3e_C05_023)
# =============================================================================

def gen_fig_5_3_supply_elasticity() -> Path:
    c = S.EconCanvas(
        width=680,
        height=520,
        title="供给价格弹性",
        subtitle="出租公寓市场月租金（P）与供给量（Q）的变动关系",
    )
    ax = c.add_axes(
        104, 98, 505, 345,
        xlim=(0, 26),
        ylim=(0, 1020),
        xlabel="数量 *Q*（千套出租公寓）",
        ylabel="价格 *P*（美元/月）",
    )
    ax.draw_axes(
        x_ticks=[5, 10, 15, 20],
        y_ticks=[100, 200, 300, 400, 500, 600, 700, 800, 900],
        y_fmt=lambda v: f"${int(v)}",
        origin_label="0",
        ylabel_pos="top-left",
    )

    # Smooth convex upward supply curve passing EXACTLY through A(10, 650) and B(13, 700)
    # Quadratic fit: P(Q) = 550 + 2.5*Q + 0.75*Q^2 ? Let's solve exact quadratic through (4, 575), (10, 650), (13, 700):
    # Using Lagrange interpolation on (4, 575), (10, 650), (13, 700):
    def supply_fn(q: float) -> float:
        pts = [(4.0, 575.0), (10.0, 650.0), (13.0, 700.0)]
        val = 0.0
        for i, (xi, yi) in enumerate(pts):
            term = yi
            for j, (xj, _) in enumerate(pts):
                if i != j:
                    term *= (q - xj) / (xi - xj)
            val += term
        return val

    # Check supply_fn(22) -> 575*(12*9)/(-6*-9) + 650*(18*9)/(6*-3) + 700*(18*12)/(9*3) = 1150 - 5850 + 5600 = 900 -> ~990 at Q=24!
    ax.plot_function(
        supply_fn, 3.5, 23.8, n=120,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="供给曲线 *S*", label_at="end", label_offset=(8, 4), label_anchor="start",
    )

    # Drop lines for A(10, 650) and B(13, 700)
    ax.drop_lines(10, 650, to_x=True, to_y=True, x_label=None, y_label="$650",
                  color=S.ACCENT_PURPLE, label_color=S.ACCENT_PURPLE, pill_bg=True, font_size=11.0)
    ax.drop_lines(13, 700, to_x=True, to_y=True, x_label="13", y_label=None,
                  color=S.ACCENT_PURPLE, label_color=S.ACCENT_PURPLE, pill_bg=True,
                  x_label_offset=(0, 17), font_size=11.0)

    # Points A and B with crisp callout arrows matching original
    ax.point(10, 650, color=S.SUPPLY_CRIMSON, radius=5.0)
    ax.point(13, 700, color=S.SUPPLY_CRIMSON, radius=5.0)

    c.add_callout(
        *ax.pt(6.2, 470),
        text="A (10, $650)",
        target=ax.pt(9.7, 636),
        bg=S.PALETTE["crimson_pale"],
        border=S.SUPPLY_CRIMSON,
        text_color=S.SUPPLY_CRIMSON,
        arrow_color_key="crimson",
        font_size=12.0,
        pad_x=9.0, pad_y=5.0,
    )
    c.add_callout(
        *ax.pt(18.6, 700),
        text="B (13, $700)",
        target=ax.pt(13.5, 700),
        bg=S.PALETTE["crimson_pale"],
        border=S.SUPPLY_CRIMSON,
        text_color=S.SUPPLY_CRIMSON,
        arrow_color_key="crimson",
        font_size=12.0,
        pad_x=9.0, pad_y=5.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_023.svg")


# =============================================================================
# Figure 5.4: Infinite Elasticity (CNX_Econ3e_C05_006)
# =============================================================================

def gen_fig_5_4_infinite_elasticity() -> Path:
    c = S.EconCanvas(
        width=820,
        height=410,
        title="无穷弹性（完全弹性）",
        subtitle="在特定价格水平下，需求量或供给量趋于无穷大",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=74, margin_right=42, margin_top=116, margin_bottom=64, h_gap=96,
    )

    # (a) Perfectly elastic demand curve
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(a) 完全富有弹性需求曲线",
    )
    ax1.draw_axes(grid=False, origin_label="0", xlabel_offset_y=28.0)
    ax1.plot_hline(
        52, x_min=0, x_max=92,
        color=S.DEMAND_BLUE, width=3.0,
        label="*D*", label_at="end", label_offset=(8, 0), label_anchor="start",
    )
    ax1.drop_lines(0, 52, to_x=False, to_y=True, y_label="*P*", label_color=S.DEMAND_BLUE, font_size=13.0)
    ax1.badge(50, 76, "需求价格弹性 |*E*_d| = ∞", bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, color=S.DEMAND_BLUE, font_size=12.0)

    # (b) Perfectly elastic supply curve
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(b) 完全富有弹性供给曲线",
    )
    ax2.draw_axes(grid=False, origin_label="0", xlabel_offset_y=28.0)
    ax2.plot_hline(
        52, x_min=0, x_max=92,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="*S*", label_at="end", label_offset=(8, 0), label_anchor="start",
    )
    ax2.drop_lines(0, 52, to_x=False, to_y=True, y_label="*P*", label_color=S.SUPPLY_CRIMSON, font_size=13.0)
    ax2.badge(50, 76, "供给价格弹性 *E*_s = ∞", bg=S.PALETTE["crimson_pale"], border=S.SUPPLY_CRIMSON, color=S.SUPPLY_CRIMSON, font_size=12.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_006.svg")


# =============================================================================
# Figure 5.5: Zero Elasticity (CNX_Econ3e_C05_008)
# =============================================================================

def gen_fig_5_5_zero_elasticity() -> Path:
    c = S.EconCanvas(
        width=820,
        height=410,
        title="零弹性（完全无弹性）",
        subtitle="无论价格如何变动，需求量或供给量的变动百分比均为零",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=74, margin_right=42, margin_top=116, margin_bottom=64, h_gap=96,
    )

    # (a) Perfectly inelastic demand curve
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(a) 完全无弹性需求曲线",
    )
    ax1.draw_axes(grid=False, origin_label="0", xlabel_offset_y=36.0)
    ax1.plot_vline(
        46, y_min=0, y_max=92,
        color=S.DEMAND_BLUE, width=3.0,
        label="*D*", label_at="end", label_offset=(10, 4), label_anchor="start",
    )
    ax1.drop_lines(46, 0, to_x=True, to_y=False, x_label="*Q*", label_color=S.DEMAND_BLUE, font_size=13.0)
    ax1.badge(72, 54, "|*E*_d| = 0", bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, color=S.DEMAND_BLUE, font_size=12.5)

    # (b) Perfectly inelastic supply curve
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(b) 完全无弹性供给曲线",
    )
    ax2.draw_axes(grid=False, origin_label="0", xlabel_offset_y=36.0)
    ax2.plot_vline(
        46, y_min=0, y_max=92,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="*S*", label_at="end", label_offset=(10, 4), label_anchor="start",
    )
    ax2.drop_lines(46, 0, to_x=True, to_y=False, x_label="*Q*", label_color=S.SUPPLY_CRIMSON, font_size=13.0)
    ax2.badge(72, 54, "*E*_s = 0", bg=S.PALETTE["crimson_pale"], border=S.SUPPLY_CRIMSON, color=S.SUPPLY_CRIMSON, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_008.svg")


# =============================================================================
# Figure 5.6: Constant Unitary Elasticity Demand Curve (CNX_Econ_C05_016)
# =============================================================================

def gen_fig_5_6_unitary_demand() -> Path:
    c = S.EconCanvas(
        width=760,
        height=600,
        title="恒定单位弹性需求曲线",
        subtitle="曲线上任意相邻两点间，价格变动百分比与需求量变动百分比均为 66.7%（|*E*_d| = 1）",
    )
    ax = c.add_axes(
        96, 98, 600, 428,
        xlim=(0, 205),
        ylim=(0.0, 18.2),
        xlabel="数量（*Q*）",
        ylabel="价格（*P*）",
    )
    ax.draw_axes(
        x_ticks=[0, 50, 100, 150, 200],
        y_ticks=list(range(1, 18)),
        y_fmt=lambda v: f"${int(v)}",
        origin_label="0",
        tick_font_size=11.0,
    )

    # Exact rectangular hyperbola P = 320 / Q passing through A(20,16), B(40,8), C(80,4), D(160,2)
    ax.plot_function(
        lambda q: 320.0 / q,
        x_min=18.2, x_max=180.0, n=160,
        color=S.DEMAND_BLUE, width=2.8,
        label="需求曲线 *D*", label_at="end", label_offset=(6, 0), label_anchor="start",
    )

    # Dashed step guides & directional arrows between A->B, B->C, C->D
    # Carefully positioned labels with zero overlap!
    steps = [
        # ((q1, p1), (q2, p2), v_lbl_offset_y, h_lbl_offset_x)
        ((20, 16), (40, 8), 0.0, 0.0),
        ((40, 8), (80, 4), 0.0, -14.0),
        ((80, 4), (160, 2), 4.0, 0.0),
    ]
    for idx, ((q1, p1), (q2, p2), v_dy, h_dx) in enumerate(steps):
        p_start = ax.pt(q1, p1)
        p_corner = ax.pt(q1, p2)
        p_end = ax.pt(q2, p2)
        c.add(
            "guides",
            f'<path d="M {p_start[0]:.1f},{p_start[1]:.1f} L {p_corner[0]:.1f},{p_corner[1]:.1f} '
            f'L {p_end[0]:.1f},{p_end[1]:.1f}" fill="none" stroke="{S.ACCENT_PURPLE}" '
            f'stroke-width="1.3" stroke-dasharray="4,3.5"/>',
        )
        # Vertical downward arrow (offset 7px left of dashed line)
        ax_x = p_start[0] - 7.0
        c.add(
            "annotations",
            f'<line x1="{ax_x:.1f}" y1="{p_start[1] + 2:.1f}" x2="{ax_x:.1f}" y2="{p_corner[1] + 6:.1f}" '
            f'stroke="{S.TEXT_DARK}" stroke-width="1.5" marker-end="url(#arrow-sm-dark)"/>',
        )
        v_y = (p_start[1] + p_corner[1]) / 2.0 + v_dy
        c.add_text(
            ax_x - 6.0, v_y,
            "−66.7%", font_size=10.8, color=S.PRIMARY_NAVY, weight="600", anchor="end", halo=True,
        )
        # Horizontal rightward arrow (offset 7px below dashed line, stopping 10px before next vertical arrow)
        ay_y = p_corner[1] + 7.0
        end_trim = 10.0 if idx < 2 else 3.0
        c.add(
            "annotations",
            f'<line x1="{ax_x + 2:.1f}" y1="{ay_y:.1f}" x2="{p_end[0] - end_trim:.1f}" y2="{ay_y:.1f}" '
            f'stroke="{S.TEXT_DARK}" stroke-width="1.5" marker-end="url(#arrow-sm-dark)"/>',
        )
        c.add_text(
            (ax_x + p_end[0]) / 2.0 + h_dx, ay_y + 14.5,
            "+66.7%", font_size=10.8, color=S.PRIMARY_NAVY, weight="600", anchor="middle", halo=True,
        )

    # Points A, B, C, D with crisp non-overlapping labels
    ax.point(20, 16, label="A (20, $16)", offset=(10, 0), anchor="start", color=S.DEMAND_BLUE, radius=4.8)
    ax.point(40, 8, label="B (40, $8)", offset=(10, -8), anchor="start", color=S.DEMAND_BLUE, radius=4.8)
    ax.point(80, 4, label="C (80, $4)", offset=(8, -16), anchor="start", color=S.DEMAND_BLUE, radius=4.8)
    ax.point(160, 2, label="D (160, $2)", offset=(0, -24), anchor="middle", color=S.DEMAND_BLUE, radius=4.8)
    d_px = ax.pt(160, 2)
    c.add("guides", f'<line x1="{d_px[0]:.1f}" y1="{d_px[1] - 5:.1f}" x2="{d_px[0]:.1f}" y2="{d_px[1] - 15:.1f}" stroke="{S.DEMAND_BLUE}" stroke-width="1.0" opacity="0.7"/>')

    # Formula badge in upper-right empty space
    ax.badge(
        142, 14.6,
        "恒定单位弹性：*P* × *Q* = 320\n每步中点法变动幅度均为 66.7%",
        bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, color=S.PRIMARY_NAVY,
        font_size=12.0, pad_x=12.0, pad_y=7.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ_C05_016.svg")


# =============================================================================
# Figure 5.7: Constant Unitary Elasticity Supply Curve (CNX_Econ3e_C05_017)
# =============================================================================

def gen_fig_5_7_unitary_supply() -> Path:
    c = S.EconCanvas(
        width=790,
        height=510,
        title="恒定单位弹性供给曲线",
        subtitle="过原点的直线供给曲线上，任意两点间供给量与价格的变动百分比均相等（*E*_s = 1）",
    )
    ax = c.add_axes(
        92, 96, 625, 342,
        xlim=(0, 206),
        ylim=(0, 10.6),
        xlabel="数量（*Q*）",
        ylabel="价格（*P*）",
    )
    ax.draw_axes(
        x_ticks=[0, 50, 100, 150, 200],
        y_ticks=list(range(0, 11)),
        y_fmt=lambda v: f"${int(v)}",
        origin_label=None,
        tick_font_size=11.0,
    )

    # Straight line through origin: P = 0.05 Q
    ax.plot_curve(
        [0, 200], [0, 10],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="供给曲线 *S*", label_at="end", label_offset=(-4, -18), label_anchor="end",
    )

    # Exact step intervals matching OpenStax Ch 5.2 text (28.6%, 22.2%, 18.2%)
    steps = [
        # ((q1, p1), (q2, p2), pct, v_p_frac, h_below)
        ((90, 4.5), (120, 6.0), "28.6%", 0.50, True),
        ((120, 6.0), (150, 7.5), "22.2%", 0.62, True),
        ((150, 7.5), (180, 9.0), "18.2%", 0.62, False),
    ]
    for idx, ((q1, p1), (q2, p2), pct, v_frac, h_below) in enumerate(steps):
        p_start = ax.pt(q1, p1)
        p_corner = ax.pt(q1, p2)
        p_end = ax.pt(q2, p2)
        c.add(
            "guides",
            f'<path d="M {p_start[0]:.1f},{p_start[1]:.1f} L {p_corner[0]:.1f},{p_corner[1]:.1f} '
            f'L {p_end[0]:.1f},{p_end[1]:.1f}" fill="none" stroke="{S.ACCENT_PURPLE}" '
            f'stroke-width="1.3" stroke-dasharray="4,3.5"/>',
        )
        # Upward arrow offset 7px left of dashed line
        ax_x = p_start[0] - 7.0
        c.add(
            "annotations",
            f'<line x1="{ax_x:.1f}" y1="{p_start[1] - 2:.1f}" x2="{ax_x:.1f}" y2="{p_corner[1] - 6:.1f}" '
            f'stroke="{S.TEXT_DARK}" stroke-width="1.5" marker-end="url(#arrow-sm-dark)"/>',
        )
        v_y = p_start[1] + (p_corner[1] - p_start[1]) * v_frac
        c.add_text(
            ax_x - 6.0, v_y,
            f"+{pct}", font_size=10.8, color=S.PRIMARY_NAVY, weight="600", anchor="end", halo=True,
        )
        # Rightward arrow offset 7px above dashed line (trimmed slightly before next riser)
        ay_y = p_corner[1] - 7.0
        end_trim = 10.0 if idx < 2 else 3.0
        c.add(
            "annotations",
            f'<line x1="{ax_x + 2:.1f}" y1="{ay_y:.1f}" x2="{p_end[0] - end_trim:.1f}" y2="{ay_y:.1f}" '
            f'stroke="{S.TEXT_DARK}" stroke-width="1.5" marker-end="url(#arrow-sm-dark)"/>',
        )
        if h_below:
            hx = p_corner[0] + (p_end[0] - p_corner[0]) * 0.36
            hy = p_corner[1] + 13.0
            c.add_text(
                hx, hy, f"+{pct}",
                font_size=10.8, color=S.PRIMARY_NAVY, weight="600", anchor="middle", halo=True,
            )
        else:
            c.add_text(
                (ax_x + p_end[0]) / 2.0, ay_y - 12.0, f"+{pct}",
                font_size=10.8, color=S.PRIMARY_NAVY, weight="600", anchor="middle", halo=True,
            )

    # Points D, E, F, G cleanly below the supply curve
    ax.point(90, 4.5, label="D (90, $4.50)", offset=(8, 18), anchor="start", color=S.SUPPLY_CRIMSON, radius=4.8, font_size=11.5)
    ax.point(120, 6.0, label="E (120, $6.00)", offset=(8, 18), anchor="start", color=S.SUPPLY_CRIMSON, radius=4.8, font_size=11.5)
    ax.point(150, 7.5, label="F (150, $7.50)", offset=(8, 18), anchor="start", color=S.SUPPLY_CRIMSON, radius=4.8, font_size=11.5)
    ax.point(180, 9.0, label="G (180, $9.00)", offset=(-4, 24), anchor="middle", color=S.SUPPLY_CRIMSON, radius=4.8, font_size=11.5)

    g_px = ax.pt(180, 9.0)
    c.add("guides", f'<line x1="{g_px[0]:.1f}" y1="{g_px[1] + 5:.1f}" x2="{g_px[0]:.1f}" y2="{g_px[1] + 15:.1f}" stroke="{S.SUPPLY_CRIMSON}" stroke-width="1.0" opacity="0.7"/>')

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_017.svg")


# =============================================================================
# Figure 5.8: Passing along Cost Savings to Consumers (CNX_Econ3e_C05_019)
# =============================================================================

def gen_fig_5_8_cost_savings() -> Path:
    c = S.EconCanvas(
        width=860,
        height=465,
        title="将成本节约传导给消费者",
        subtitle="技术进步使供给曲线右移（*S*_0 → *S*_1）：需求弹性决定价格降幅与销量增幅",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=78, margin_right=38, margin_top=116, margin_bottom=68, h_gap=96,
    )

    # Identical supply shift in both panels:
    # S0: P = 1.15 * Q - 5  (passes through (48, 50.2))
    # S1: P = 1.15 * (Q - 20) - 5 = 1.15 * Q - 28  (shifted right by dQ = 20)
    def S0(q): return 1.15 * q - 5.0
    def S1(q): return 1.15 * (q - 20.0) - 5.0

    # --- Panel (a): Inelastic demand ---
    # Steep demand D passing through E0 = (48, 50.2) with slope -6.5:
    # P = 50.2 - 6.5 * (Q - 48)
    # Intersection with S1: 50.2 - 6.5*(Q - 48) = 1.15*Q - 28 -> 362.2 - 6.5Q = 1.15Q - 28 -> 7.65Q = 390.2 -> Q1 = 51.01, P1 = 30.66
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(a) 需求缺乏弹性时的成本节约",
    )
    ax1.draw_axes(grid=False, origin_label="0", xlabel_offset_y=40.0)

    ax1.plot_curve([14, 80], [S0(14), S0(80)], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, label="*S*_0", label_offset=(6, -6))
    ax1.plot_curve([34, 94], [S1(34), S1(94)], color=S.SUPPLY_CRIMSON, width=2.9, label="*S*_1", label_offset=(6, -6))
    ax1.plot_curve([41.5, 55.0], [92.45, 4.7], color=S.DEMAND_BLUE, width=2.9, label="*D*", label_at="end", label_offset=(8, -2))

    q0a, p0a = 48.0, S0(48.0)
    q1a, p1a = 51.01, S1(51.01)

    ax1.drop_lines(q0a, p0a, x_label="*Q*_0", y_label="*P*_0", x_label_offset=(-7, 17), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax1.drop_lines(q1a, p1a, x_label="*Q*_1", y_label="*P*_1", x_label_offset=(9, 17), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax1.point(q0a, p0a, label="*E*_0", offset=(10, -2), color=S.PRIMARY_NAVY)
    ax1.point(q1a, p1a, label="*E*_1", offset=(10, 4), color=S.PRIMARY_NAVY)
    ax1.shift_arrow(65, 70, 81, 70, label="供给增加", label_offset=(0, -13), font_size=11.0)
    ax1.badge(23, 78, "价格大幅下降\n销量小幅增加", bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, color=S.TEXT_DARK, font_size=11.0)

    # --- Panel (b): Elastic demand ---
    # Flat demand D passing through E0 = (48, 50.2) with slope -0.18:
    # P = 50.2 - 0.18 * (Q - 48)
    # Intersection with S1: 50.2 - 0.18*(Q - 48) = 1.15*Q - 28 -> 58.84 - 0.18Q = 1.15Q - 28 -> 1.33Q = 86.84 -> Q1 = 65.29, P1 = 47.09
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(b) 需求富有弹性时的成本节约",
    )
    ax2.draw_axes(grid=False, origin_label="0", xlabel_offset_y=40.0)

    ax2.plot_curve([14, 80], [S0(14), S0(80)], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, label="*S*_0", label_offset=(6, -6))
    ax2.plot_curve([34, 94], [S1(34), S1(94)], color=S.SUPPLY_CRIMSON, width=2.9, label="*S*_1", label_offset=(6, -6))
    ax2.plot_curve([6, 94], [50.2 - 0.18 * (6 - 48), 50.2 - 0.18 * (94 - 48)], color=S.DEMAND_BLUE, width=2.9, label="*D*", label_at="end", label_offset=(6, 0))

    q0b, p0b = 48.0, S0(48.0)
    q1b, p1b = 65.29, S1(65.29)

    ax2.drop_lines(q0b, p0b, x_label="*Q*_0", y_label="*P*_0", y_label_offset=(-10, -6), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax2.drop_lines(q1b, p1b, x_label="*Q*_1", y_label="*P*_1", y_label_offset=(-10, 7), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax2.point(q0b, p0b, label="*E*_0", offset=(-10, -14), anchor="end", color=S.PRIMARY_NAVY)
    ax2.point(q1b, p1b, label="*E*_1", offset=(8, -14), anchor="start", color=S.PRIMARY_NAVY)
    ax2.shift_arrow(66, 72, 82, 72, label="供给增加", label_offset=(0, -13), font_size=11.0)
    ax2.badge(24, 78, "价格小幅下降\n销量大幅增加", bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, color=S.TEXT_DARK, font_size=11.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_019.svg")


# =============================================================================
# Figure 5.9: Passing along Higher Costs to Consumers (CNX_Econ3e_C05_020)
# =============================================================================

def gen_fig_5_9_higher_costs() -> Path:
    c = S.EconCanvas(
        width=860,
        height=465,
        title="将更高成本转嫁给消费者",
        subtitle="生产成本或税收上升使供给曲线左移（*S*_0 → *S*_1）：需求弹性决定提价幅度与销量降幅",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=78, margin_right=38, margin_top=116, margin_bottom=68, h_gap=96,
    )

    # Identical leftward supply shift in both panels:
    # S0: P = 1.15 * (Q - 20) - 5 = 1.15*Q - 28  (original)
    # S1: P = 1.15 * Q - 5                        (shifted left by dQ = 20)
    def S0(q): return 1.15 * (q - 20.0) - 5.0
    def S1(q): return 1.15 * q - 5.0

    # --- Panel (a): Inelastic demand ---
    # Steep D passing through E0 = (51.01, 30.66) and E1 = (48.0, 50.2)
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(a) 需求缺乏弹性时的成本上升",
    )
    ax1.draw_axes(grid=False, origin_label="0", xlabel_offset_y=40.0)

    ax1.plot_curve([34, 94], [S0(34), S0(94)], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, label="*S*_0", label_offset=(6, -6))
    ax1.plot_curve([14, 80], [S1(14), S1(80)], color=S.SUPPLY_CRIMSON, width=2.9, label="*S*_1", label_offset=(6, -6))
    ax1.plot_curve([41.5, 55.0], [92.45, 4.7], color=S.DEMAND_BLUE, width=2.9, label="*D*", label_at="end", label_offset=(8, -2))

    q0a, p0a = 51.01, S0(51.01)
    q1a, p1a = 48.0, S1(48.0)

    ax1.drop_lines(q0a, p0a, x_label="*Q*_0", y_label="*P*_0", x_label_offset=(9, 17), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax1.drop_lines(q1a, p1a, x_label="*Q*_1", y_label="*P*_1", x_label_offset=(-7, 17), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax1.point(q0a, p0a, label="*E*_0", offset=(10, 4), color=S.PRIMARY_NAVY)
    ax1.point(q1a, p1a, label="*E*_1", offset=(-10, -10), anchor="end", color=S.PRIMARY_NAVY)
    ax1.shift_arrow(82, 72, 66, 72, label="供给减少", label_offset=(0, -13), font_size=11.0)
    ax1.badge(23, 78, "成本主要转嫁为\n消费者更高价格", bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, color=S.TEXT_DARK, font_size=11.0)

    # --- Panel (b): Elastic demand ---
    # Flat D passing through E0 = (65.29, 47.09) and E1 = (48.0, 50.2)
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(b) 需求富有弹性时的成本上升",
    )
    ax2.draw_axes(grid=False, origin_label="0", xlabel_offset_y=40.0)

    ax2.plot_curve([34, 94], [S0(34), S0(94)], color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, label="*S*_0", label_offset=(6, -6))
    ax2.plot_curve([14, 80], [S1(14), S1(80)], color=S.SUPPLY_CRIMSON, width=2.9, label="*S*_1", label_offset=(6, -6))
    ax2.plot_curve([6, 94], [50.2 - 0.18 * (6 - 48), 50.2 - 0.18 * (94 - 48)], color=S.DEMAND_BLUE, width=2.9, label="*D*", label_at="end", label_offset=(6, 0))

    q0b, p0b = 65.29, S0(65.29)
    q1b, p1b = 48.0, S1(48.0)

    ax2.drop_lines(q0b, p0b, x_label="*Q*_0", y_label="*P*_0", y_label_offset=(-10, 7), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax2.drop_lines(q1b, p1b, x_label="*Q*_1", y_label="*P*_1", y_label_offset=(-10, -6), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax2.point(q0b, p0b, label="*E*_0", offset=(8, -14), anchor="start", color=S.PRIMARY_NAVY)
    ax2.point(q1b, p1b, label="*E*_1", offset=(-10, -14), anchor="end", color=S.PRIMARY_NAVY)
    ax2.shift_arrow(82, 72, 66, 72, label="供给减少", label_offset=(0, -13), font_size=11.0)
    ax2.badge(24, 78, "价格小幅上涨\n销量大幅减少", bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, color=S.TEXT_DARK, font_size=11.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_020.svg")


# =============================================================================
# Figure 5.10: Elasticity and Tax Incidence (CNX_Econ3e_C05_025)
# =============================================================================

def gen_fig_5_10_tax_incidence() -> Path:
    c = S.EconCanvas(
        width=900,
        height=515,
        title="弹性与税收归宿",
        subtitle="消费税在消费者支付价（*P*_c）与生产者实得价（*P*_p）之间形成税收楔子，弹性较小的一方承担更大税负",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=116, margin_right=36, margin_top=116, margin_bottom=106, h_gap=118,
    )

    # --- Panel (a): Elastic demand & Inelastic supply ---
    # Equilibrium E at (56, 52)
    # Demand D (flat): P = 52 - 0.35 * (Q - 56)
    # Supply S (steep): P = 52 + 1.65 * (Q - 56)
    # At Qt = 40 (dQ = -16):
    #   Pc = 52 + 0.35*16 = 57.6
    #   Pp = 52 - 1.65*16 = 25.6
    #   Tax wedge = 32.0; Consumer share = 5.6 (small!), Producer share = 26.4 (large!)
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(a) 需求富有弹性且供给缺乏弹性",
    )
    ax1.draw_axes(grid=False, origin_label="0", xlabel_offset_y=36.0)

    qe, pe = 56.0, 52.0
    qt_a = 40.0
    pc_a = 52.0 + 0.35 * (qe - qt_a)  # 57.6
    pp_a = 52.0 - 1.65 * (qe - qt_a)  # 25.6

    # Shade consumer tax burden (top, blue hatch) and producer tax burden (bottom, crimson hatch)
    ax1.shade_polygon(
        [(0, pe), (qt_a, pe), (qt_a, pc_a), (0, pc_a)],
        color=S.DEMAND_BLUE, hatch_id="hatch-blue", stroke=S.DEMAND_BLUE, stroke_width=1.0,
    )
    ax1.shade_polygon(
        [(0, pp_a), (qt_a, pp_a), (qt_a, pe), (0, pe)],
        color=S.SUPPLY_CRIMSON, hatch_id="hatch-crimson", stroke=S.SUPPLY_CRIMSON, stroke_width=1.0,
        label="生产者税负", label_pos=(20, (pp_a + pe) / 2.0), label_color=S.SUPPLY_CRIMSON, label_size=11.5,
    )
    # Crisp outer border for total tax revenue rectangle
    p_tl = ax1.pt(0, pc_a)
    p_br = ax1.pt(qt_a, pp_a)
    c.add(
        "curves",
        f'<rect x="{p_tl[0]:.1f}" y="{p_tl[1]:.1f}" width="{p_br[0] - p_tl[0]:.1f}" '
        f'height="{p_br[1] - p_tl[1]:.1f}" fill="none" stroke="{S.PRIMARY_NAVY}" stroke-width="1.6"/>',
    )

    # Demand and Supply curves
    ax1.plot_curve([10, 94], [52 - 0.35 * (10 - 56), 52 - 0.35 * (94 - 56)], color=S.DEMAND_BLUE, width=2.8, label="*D*", label_offset=(6, 2))
    ax1.plot_curve([33, 82], [52 + 1.65 * (33 - 56), 52 + 1.65 * (82 - 56)], color=S.SUPPLY_CRIMSON, width=2.8, label="*S*", label_offset=(6, -4))

    # Drop lines & equilibrium line
    ax1.drop_lines(qe, pe, to_x=True, to_y=True, x_label="*Q*_e", y_label="*P*_e",
                   y_label_offset=(-10, 4), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax1.drop_lines(qt_a, pp_a, to_x=True, to_y=False, x_label="*Q*_t", color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax1.drop_lines(0, pc_a, to_x=False, to_y=True, y_label="*P*_c", y_label_offset=(-10, -5), label_color=S.DEMAND_BLUE)
    ax1.drop_lines(0, pp_a, to_x=False, to_y=True, y_label="*P*_p", label_color=S.SUPPLY_CRIMSON)

    ax1.point(qe, pe, label="*E*", offset=(10, -6), color=S.PRIMARY_NAVY)
    ax1.point(qt_a, pc_a, color=S.DEMAND_BLUE, radius=3.8)
    ax1.point(qt_a, pp_a, color=S.SUPPLY_CRIMSON, radius=3.8)

    # Curly bracket on left of Y axis for Excise Tax (Pc - Pp)
    bp1 = ax1.pt(0, pc_a)
    bp2 = ax1.pt(0, pp_a)
    brace_a = _curly_brace_path((bp1[0] - 32, bp1[1]), (bp2[0] - 32, bp2[1]), height=11.0, side=-1.0)
    c.add("annotations", f'<path d="{brace_a}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0"/>')
    c.add_text(bp1[0] - 48, (bp1[1] + bp2[1]) / 2.0, "消\n费\n税", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")

    # Pointer for small consumer tax burden & total tax revenue (positioned fully inside plot box)
    c.add_callout(
        *ax1.pt(28, 82),
        text="消费者税负（较小）",
        target=ax1.pt(22, (pe + pc_a) / 2.0),
        bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, text_color=S.DEMAND_BLUE,
        arrow_color_key="blue", font_size=11.0, pad_x=8.0, pad_y=4.5,
    )
    c.add_callout(
        *ax1.pt(20, 10),
        text="总税收收入",
        target=ax1.pt(20, pp_a + 1.5),
        bg="#FFFFFF", border=S.PRIMARY_NAVY, text_color=S.PRIMARY_NAVY,
        arrow_color_key="navy", font_size=11.0, pad_x=8.0, pad_y=4.0,
    )

    # --- Panel (b): Elastic supply & Inelastic demand ---
    # Equilibrium E at (56, 52)
    # Demand D (steep): P = 52 - 1.65 * (Q - 56)
    # Supply S (flat): P = 52 + 0.35 * (Q - 56)
    # At Qt = 40 (dQ = -16):
    #   Pc = 52 + 1.65*16 = 78.4
    #   Pp = 52 - 0.35*16 = 46.4
    #   Tax wedge = 32.0 (identical!); Consumer share = 26.4 (large!), Producer share = 5.6 (small!)
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 100), ylim=(0, 100),
        xlabel="数量（*Q*）", ylabel="价格（*P*）",
        panel_title="(b) 供给富有弹性且需求缺乏弹性",
    )
    ax2.draw_axes(grid=False, origin_label="0", xlabel_offset_y=36.0)

    qt_b = 40.0
    pc_b = 52.0 + 1.65 * (qe - qt_b)  # 78.4
    pp_b = 52.0 - 0.35 * (qe - qt_b)  # 46.4

    ax2.shade_polygon(
        [(0, pe), (qt_b, pe), (qt_b, pc_b), (0, pc_b)],
        color=S.DEMAND_BLUE, hatch_id="hatch-blue", stroke=S.DEMAND_BLUE, stroke_width=1.0,
        label="消费者税负", label_pos=(20, (pe + pc_b) / 2.0), label_color=S.DEMAND_BLUE, label_size=11.5,
    )
    ax2.shade_polygon(
        [(0, pp_b), (qt_b, pp_b), (qt_b, pe), (0, pe)],
        color=S.SUPPLY_CRIMSON, hatch_id="hatch-crimson", stroke=S.SUPPLY_CRIMSON, stroke_width=1.0,
    )
    p_tl2 = ax2.pt(0, pc_b)
    p_br2 = ax2.pt(qt_b, pp_b)
    c.add(
        "curves",
        f'<rect x="{p_tl2[0]:.1f}" y="{p_tl2[1]:.1f}" width="{p_br2[0] - p_tl2[0]:.1f}" '
        f'height="{p_br2[1] - p_tl2[1]:.1f}" fill="none" stroke="{S.PRIMARY_NAVY}" stroke-width="1.6"/>',
    )

    ax2.plot_curve([32, 82], [52 - 1.65 * (32 - 56), 52 - 1.65 * (82 - 56)], color=S.DEMAND_BLUE, width=2.8, label="*D*", label_offset=(6, 4))
    ax2.plot_curve([24, 94], [52 + 0.35 * (24 - 56), 52 + 0.35 * (94 - 56)], color=S.SUPPLY_CRIMSON, width=2.8, label="*S*", label_offset=(6, -4))

    ax2.drop_lines(qe, pe, to_x=True, to_y=True, x_label="*Q*_e", y_label="*P*_e",
                   y_label_offset=(-10, -4), color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax2.drop_lines(qt_b, pp_b, to_x=True, to_y=False, x_label="*Q*_t", color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY)
    ax2.drop_lines(0, pc_b, to_x=False, to_y=True, y_label="*P*_c", label_color=S.DEMAND_BLUE)
    ax2.drop_lines(0, pp_b, to_x=False, to_y=True, y_label="*P*_p", y_label_offset=(-10, 5), label_color=S.SUPPLY_CRIMSON)

    ax2.point(qe, pe, label="*E*", offset=(10, 8), color=S.PRIMARY_NAVY)
    ax2.point(qt_b, pc_b, color=S.DEMAND_BLUE, radius=3.8)
    ax2.point(qt_b, pp_b, color=S.SUPPLY_CRIMSON, radius=3.8)

    bp3 = ax2.pt(0, pc_b)
    bp4 = ax2.pt(0, pp_b)
    brace_b = _curly_brace_path((bp3[0] - 32, bp3[1]), (bp4[0] - 32, bp4[1]), height=11.0, side=-1.0)
    c.add("annotations", f'<path d="{brace_b}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.0"/>')
    c.add_text(bp3[0] - 48, (bp3[1] + bp4[1]) / 2.0, "消\n费\n税", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")

    c.add_callout(
        *ax2.pt(39, 25),
        text="生产者税负（较小）",
        target=ax2.pt(23, (pp_b + pe) / 2.0),
        bg=S.PALETTE["crimson_pale"], border=S.SUPPLY_CRIMSON, text_color=S.SUPPLY_CRIMSON,
        arrow_color_key="crimson", font_size=11.0, pad_x=8.0, pad_y=4.5,
    )
    c.add_callout(
        *ax2.pt(14, 11),
        text="总税收收入",
        target=ax2.pt(10, pp_b - 0.5),
        bg="#FFFFFF", border=S.PRIMARY_NAVY, text_color=S.PRIMARY_NAVY,
        arrow_color_key="navy", font_size=11.0, pad_x=8.0, pad_y=4.0,
    )

    # Shared crisp legend at bottom
    c.add_legend(
        450, 464,
        [
            {"label": "消费者税负（*P*_c − *P*_e）", "kind": "hatch", "color": S.DEMAND_BLUE, "hatch_id": "hatch-blue"},
            {"label": "生产者税负（*P*_e − *P*_p）", "kind": "hatch", "color": S.SUPPLY_CRIMSON, "hatch_id": "hatch-crimson"},
            {"label": "总税收收入 = (*P*_c − *P*_p) × *Q*_t", "kind": "box", "color": S.PRIMARY_NAVY, "opacity": "0.10"},
        ],
        anchor="center", cols=3, font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_025.svg")


# =============================================================================
# Figure 5.11: How a Shift in Supply Can Affect Price or Quantity (CNX_Econ3e_C05_021)
# =============================================================================

def gen_fig_5_11_supply_shift_oil() -> Path:
    c = S.EconCanvas(
        width=900,
        height=525,
        title="供给曲线移动如何影响价格与数量（以石油市场为例）",
        subtitle="相同的初始均衡 *E*_0 (17, 12) 与供给左移（*S*_0 → *S*_1）：需求弹性决定冲击主要表现为涨价还是减产",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=88, margin_right=36, margin_top=144, margin_bottom=68, h_gap=104,
    )

    # Exact mathematically IDENTICAL S1 and S0 in BOTH panels!
    # Fit quadratic Q_S1(P) through (5, 9.2), (14, 13.0), (25, 16.0):
    def q_s1(p: float) -> float:
        pts = [(5.0, 9.2), (14.0, 13.0), (25.0, 16.0)]
        val = 0.0
        for i, (pi, qi) in enumerate(pts):
            term = qi
            for j, (pj, _) in enumerate(pts):
                if i != j:
                    term *= (p - pj) / (pi - pj)
            val += term
        return val

    # Shift S0 horizontally right so Q_S0(12) = 17.0 exactly!
    shift_dq = 17.0 - q_s1(12.0)

    def q_s0(p: float) -> float:
        return q_s1(p) + shift_dq

    p_grid = [3.0 + i * (26.5 / 80.0) for i in range(81)]
    qs1_vals = [q_s1(p) for p in p_grid]
    qs0_vals = [q_s0(p) for p in p_grid]

    # --- Panel (a): Inelastic demand ---
    # Strictly monotonic convex demand curve Q(P) = 15.0769 + 23.0769 / P
    # Passes EXACTLY through E1(16, 25) and E0(17, 12), strictly downward-sloping everywhere!
    def q_da(p: float) -> float:
        return (16.0 - 300.0 / (13.0 * 25.0)) + (300.0 / 13.0) / p

    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 24.5), ylim=(0, 32.5),
        xlabel="数量 *Q*（百万桶/日）",
        ylabel="价格 *P*（美元/桶）",
        panel_title="(a) 需求缺乏弹性（主要推高价格）",
        panel_title_offset_y=-48.0,
    )
    ax1.draw_axes(
        x_ticks=[0, 5, 10, 15, 20],
        y_ticks=[0, 5, 10, 15, 20, 25, 30],
        y_fmt=lambda v: f"${int(v)}",
        origin_label=None,
        ylabel_pos="top-left",
    )

    ax1.plot_curve(qs0_vals, p_grid, color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, label="*S*_0", label_offset=(6, 2))
    ax1.plot_curve(qs1_vals, p_grid, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*_1", label_offset=(6, 2))
    p_da = [4.0 + i * (25.0 / 90.0) for i in range(91)]
    ax1.plot_curve([q_da(p) for p in p_da], p_da, color=S.DEMAND_BLUE, width=2.9, label="*D*", label_at="start", label_offset=(7, -2))

    ax1.drop_lines(17.0, 12.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE)
    ax1.drop_lines(16.0, 25.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE)
    ax1.point(17.0, 12.0, label="*E*_0 (17, 12)", offset=(9, 2), anchor="start", color=S.PRIMARY_NAVY, font_size=11.5)
    ax1.point(16.0, 25.0, label="*E*_1 (16, 25)", offset=(-10, -8), anchor="end", color=S.PRIMARY_NAVY, font_size=11.5)
    ax1.shift_arrow(14.5, 6.5, 10.6, 6.5, label="供给左移", label_offset=(0, -13), font_size=10.5)

    # --- Panel (b): Elastic demand ---
    # Strictly monotonic convex demand curve P(Q) = 5.5 + 110.5 / Q
    # Passes EXACTLY through E1(13, 14) and E0(17, 12), strictly downward-sloping everywhere!
    def p_db(q: float) -> float:
        return 5.5 + 110.5 / q

    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 24.5), ylim=(0, 32.5),
        xlabel="数量 *Q*（百万桶/日）",
        ylabel="价格 *P*（美元/桶）",
        panel_title="(b) 需求富有弹性（主要减少数量）",
        panel_title_offset_y=-48.0,
    )
    ax2.draw_axes(
        x_ticks=[0, 5, 10, 15, 20],
        y_ticks=[0, 5, 10, 15, 20, 25, 30],
        y_fmt=lambda v: f"${int(v)}",
        origin_label=None,
        ylabel_pos="top-left",
    )

    ax2.plot_curve(qs0_vals, p_grid, color=S.SUPPLY_CRIMSON_LIGHT, width=2.4, label="*S*_0", label_offset=(6, 2))
    ax2.plot_curve(qs1_vals, p_grid, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*_1", label_offset=(6, 2))
    ax2.plot_function(p_db, 5.2, 23.0, n=100, color=S.DEMAND_BLUE, width=2.9, label="*D*", label_at="end", label_offset=(-2, 14), label_anchor="end")

    ax2.drop_lines(17.0, 12.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE)
    ax2.drop_lines(13.0, 14.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE)
    ax2.point(17.0, 12.0, label="*E*_0 (17, 12)", offset=(10, -14), anchor="start", color=S.PRIMARY_NAVY, font_size=11.5)
    ax2.point(13.0, 14.0, color=S.PRIMARY_NAVY, radius=4.8)
    c.add_callout(
        *ax2.pt(9.8, 27.2),
        text="*E*_1 (13, 14)",
        target=ax2.pt(12.8, 14.9),
        bg="#FFFFFF", border=S.PRIMARY_NAVY, text_color=S.PRIMARY_NAVY,
        arrow_color_key="navy", font_size=11.5, pad_x=8.0, pad_y=4.5,
    )
    ax2.shift_arrow(20.0, 22.5, 16.2, 22.5, label="供给左移", label_offset=(0, -13), font_size=10.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C05_021.svg")


def generate_all() -> List[Path]:
    generators = [
        gen_fig_5_2_demand_elasticity,
        gen_fig_5_3_supply_elasticity,
        gen_fig_5_4_infinite_elasticity,
        gen_fig_5_5_zero_elasticity,
        gen_fig_5_6_unitary_demand,
        gen_fig_5_7_unitary_supply,
        gen_fig_5_8_cost_savings,
        gen_fig_5_9_higher_costs,
        gen_fig_5_10_tax_incidence,
        gen_fig_5_11_supply_shift_oil,
    ]
    paths: List[Path] = []
    for fn in generators:
        p = fn()
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
        paths.append(p)
    return paths


if __name__ == "__main__":
    generate_all()
