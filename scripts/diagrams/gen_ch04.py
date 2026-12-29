# -*- coding: utf-8 -*-
"""
Chapter 04 (Labor and Financial Markets) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 8 Chapter 04 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C04_001.svg  (Figure 4.2: Labor Market for Nurses)
  2. CNX_Econ3e_C04_009.svg  (Figure 4.3: Technology and Wages)
  3. CNX_Econ3e_C04_004.svg  (Figure 4.4: Living Wage Price Floor)
  4. CNX_Econ3e_C04_005.svg  (Figure 4.5: Credit Card Borrowing & Lending)
  5. CNX_Econ3e_C04_014.svg  (Figure 4.6: U.S. Global Borrower Before Uncertainty)
  6. CNX_Econ3e_C04_006.svg  (Figure 4.7: U.S. Global Borrower After Uncertainty)
  7. CNX_Econ3e_C04_007.svg  (Figure 4.8: Credit Card Interest Rate Price Ceiling)
  8. CNX_Econ3e_C04_008.svg  (Figure 4.9: Generic Demand and Supply Curves)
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


def _solve_x(f1, f2, lo: float = 0.5, hi: float = 9.2) -> float:
    for _ in range(50):
        mid = (lo + hi) / 2.0
        if f1(mid) < f2(mid):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


# =============================================================================
# 1. Figure 4.2: Labor Market for Nurses (CNX_Econ3e_C04_001)
# =============================================================================

def gen_fig_4_2_nurses_labor() -> Path:
    c = S.EconCanvas(
        width=840,
        height=520,
        title="劳动力市场示例：明尼阿波利斯—圣保罗—布卢明顿的护士供求",
        subtitle="均衡年薪为 $85,000、均衡就业量为 41,000 名护士；偏离均衡薪金将导致过剩或短缺",
    )
    ax = c.add_axes(
        110, 88, 672, 354,
        xlim=(0, 68000),
        ylim=(0, 108000),
        xlabel="护士数量（人）",
        ylabel="年薪（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 10000, 20000, 30000, 40000, 50000],
        y_ticks=[0, 10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000, 100000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v):,}",
        ylabel_pos="left",
        ylabel_offset_x=-72.0,
        xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=10.5,
    )

    # Exact Table 4.1 data
    d_pts = [(52000, 70000), (47000, 75000), (44000, 80000), (41000, 85000), (40000, 90000), (39000, 95000)]
    s_pts = [(27000, 70000), (34000, 75000), (38000, 80000), (41000, 85000), (45000, 90000), (48000, 95000)]

    # Guides for $90,000, $85,000 (equilibrium), and $75,000
    ax.drop_lines(45000, 90000, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(41000, 85000, to_x=True, to_y=True, color=S.PRIMARY_NAVY, dash="5,4", width=1.45)
    ax.drop_lines(47000, 75000, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)

    ax.plot_curve(
        [p[0] for p in d_pts], [p[1] for p in d_pts],
        color=S.DEMAND_BLUE, width=2.8,
        label="*D*", label_at="start", label_offset=(10, 4), label_size=14.0,
    )
    ax.plot_curve(
        [p[0] for p in s_pts], [p[1] for p in s_pts],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(10, -4), label_size=14.0,
    )

    for q, p in d_pts:
        if (q, p) != (41000, 85000):
            ax.point(q, p, color=S.DEMAND_BLUE, radius=4.2)
    for q, p in s_pts:
        if (q, p) != (41000, 85000):
            ax.point(q, p, color=S.SUPPLY_CRIMSON, radius=4.2)

    ax.point(41000, 85000, label="*E*", offset=(14, -2), anchor="start", color=S.PRIMARY_NAVY, radius=5.5, font_size=14.0)

    # Braces for excess supply ($90k–$95k) and excess demand ($75k)
    p_es1 = ax.pt(39000, 97500)
    p_es2 = ax.pt(48000, 97500)
    c.add("annotations", f'<path d="{_curly_brace_path(p_es1, p_es2, height=11.0, side=-1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.1"/>')
    c.add_text(
        (p_es1[0] + p_es2[0]) / 2.0, p_es1[1] - 24,
        "劳动力超额供给（过剩）", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    p_ed1 = ax.pt(34000, 72200)
    p_ed2 = ax.pt(47000, 72200)
    c.add("annotations", f'<path d="{_curly_brace_path(p_ed1, p_ed2, height=11.0, side=1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.1"/>')
    c.add_text(
        (p_ed1[0] + p_ed2[0]) / 2.0, p_ed1[1] + 34,
        "劳动力超额需求（短缺）", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    # Right-side annotations matching original
    ax.text(53500, 92000, "高于均衡的薪金（$90,000）", font_size=11.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    ax.text(53500, 85000, "均衡薪金（$85,000）", font_size=11.5, color=S.PRIMARY_NAVY, weight="700", anchor="start")
    ax.text(53500, 75000, "低于均衡的薪金（$75,000）", font_size=11.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    for x0, y0, y1 in [(45800, 90000, 92000), (43800, 85000, 85000), (47800, 75000, 75000)]:
        p1 = ax.pt(x0, y0)
        p2 = ax.pt(53000, y1)
        c.add("guides", f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{S.GUIDE_COLOR}" stroke-width="1.2" stroke-dasharray="3,3"/>')

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_001.svg")


# =============================================================================
# 2. Figure 4.3: Technology and Wages (CNX_Econ3e_C04_009)
# =============================================================================

def gen_fig_4_3_technology_wages() -> Path:
    c = S.EconCanvas(
        width=960,
        height=500,
        title="技术变革与工资：供求模型的应用",
        subtitle="技术替代使低技能劳动力需求左移（工资与就业均下降），同时使高技能劳动力需求右移（工资与就业均上升）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=36,
        margin_top=104, margin_bottom=72,
        h_gap=104,
    )

    def s0_fn(x: float) -> float:
        return 1.3 + 0.11 * (x ** 2)

    def d_right(x: float) -> float:
        return 11.4 - 1.48 * x + 0.045 * (x ** 2)

    def d_left(x: float) -> float:
        return d_right(x + 1.85)

    # Panel (a): Low-skill labor (D0 -> D1 left)
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 10), ylim=(0, 10),
        xlabel="低技能劳动力数量", ylabel="工资",
        panel_title="(a) 技术变革与低技能劳动力",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    x0a = _solve_x(s0_fn, d_right); y0a = s0_fn(x0a)
    x1a = _solve_x(s0_fn, d_left);  y1a = s0_fn(x1a)

    ax1.drop_lines(x0a, y0a, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*W*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)
    ax1.drop_lines(x1a, y1a, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*W*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)

    ax1.plot_function(s0_fn, 1.3, 8.5, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*_{0}", label_at="end", label_offset=(6, -10), label_size=13.5)
    ax1.plot_function(d_right, 2.2, 8.8, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*D*_{0}", label_at="end", label_offset=(8, 4), label_size=13.5)
    ax1.plot_function(d_left, 0.7, 7.0, color=S.DEMAND_BLUE, width=2.8, label="*D*_{1}", label_at="end", label_offset=(8, 4), label_size=13.5)

    ax1.point(x0a, y0a, label="*E*_{0}", offset=(0, -16), anchor="middle", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax1.point(x1a, y1a, label="*E*_{1}", offset=(0, -16), anchor="middle", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)

    ax1.shift_arrow(3.0, 8.0, 1.45, 8.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax1.shift_arrow(4.8, 5.1, 3.3, 5.1, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax1.shift_arrow(7.8, 2.5, 6.2, 2.5, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    # Panel (b): High-skill labor (D0 -> D1 right)
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 10), ylim=(0, 10),
        xlabel="高技能劳动力数量", ylabel="工资",
        panel_title="(b) 技术变革与高技能劳动力",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )
    x0b, y0b = x1a, y1a
    x1b, y1b = x0a, y0a

    ax2.drop_lines(x0b, y0b, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*W*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)
    ax2.drop_lines(x1b, y1b, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*W*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.5)

    ax2.plot_function(s0_fn, 1.3, 8.5, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*_{0}", label_at="end", label_offset=(6, -10), label_size=13.5)
    ax2.plot_function(d_left, 0.7, 7.0, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="*D*_{0}", label_at="end", label_offset=(8, 4), label_size=13.5)
    ax2.plot_function(d_right, 2.2, 8.8, color=S.DEMAND_BLUE, width=2.8, label="*D*_{1}", label_at="end", label_offset=(8, 4), label_size=13.5)

    ax2.point(x0b, y0b, label="*E*_{0}", offset=(0, -16), anchor="middle", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax2.point(x1b, y1b, label="*E*_{1}", offset=(0, -16), anchor="middle", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)

    ax2.shift_arrow(1.45, 8.0, 3.0, 8.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax2.shift_arrow(3.3, 5.1, 4.8, 5.1, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax2.shift_arrow(6.2, 2.5, 7.8, 2.5, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_009.svg")


# =============================================================================
# 3. Figure 4.4: Living Wage: Example of a Price Floor (CNX_Econ3e_C04_004)
# =============================================================================

def gen_fig_4_4_living_wage() -> Path:
    c = S.EconCanvas(
        width=740,
        height=510,
        title="生活工资：价格下限示例",
        subtitle="将最低工资设在 $12/小时（高于均衡工资 $10），使劳动力供给量（1,600）超过需求量（700）",
    )
    ax = c.add_axes(
        96, 88, 584, 344,
        xlim=(250, 2150),
        ylim=(6.2, 14.8),
        xlabel="劳动力数量（工人数）",
        ylabel="工资（美元/小时）",
    )
    ax.draw_axes(
        x_ticks=[700, 1200, 1600],
        y_ticks=[8, 9, 10, 11, 12, 13, 14],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v)}",
        ylabel_pos="left",
        ylabel_offset_x=-56.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )
    ax.draw_axis_break("y", frac=0.07)
    ax.draw_axis_break("x", frac=0.06)

    # Exact Table 4.4 data
    d_pts = [(400, 14), (500, 13), (700, 12), (900, 11), (1200, 10), (1500, 9), (1900, 8)]
    s_pts = [(500, 8), (900, 9), (1200, 10), (1400, 11), (1600, 12), (1800, 13), (1900, 14)]

    # Guides at $12 (price floor) and $10 (equilibrium)
    ax.drop_lines(1200, 10, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax.drop_lines(700, 12, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax.drop_lines(1600, 12, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    ax.plot_curve([p[0] for p in d_pts], [p[1] for p in d_pts], color=S.DEMAND_BLUE, width=2.8, smooth=True, label="*D*", label_at="end", label_offset=(12, 4), label_size=14.5)
    ax.plot_curve([p[0] for p in s_pts], [p[1] for p in s_pts], color=S.SUPPLY_CRIMSON, width=2.8, smooth=True, label="*S*", label_at="end", label_offset=(10, -8), label_size=14.5)

    ax.point(1200, 10, label="*E* (1,200，$10)", offset=(16, 0), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.0)
    ax.point(700, 12, color=S.DEMAND_BLUE, radius=4.8)
    ax.point(1600, 12, color=S.SUPPLY_CRIMSON, radius=4.8)

    # Curly brace above [700, 1600] at $12
    pb1 = ax.pt(715, 12.25)
    pb2 = ax.pt(1585, 12.25)
    c.add("annotations", f'<path d="{_curly_brace_path(pb1, pb2, height=13.0, side=-1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>')
    c.add_text(
        (pb1[0] + pb2[0]) / 2.0, pb1[1] - 34,
        "超额供给（过剩）", font_size=13.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_004.svg")


# =============================================================================
# 4. Figure 4.5: Credit Card Borrowing & Lending (CNX_Econ3e_C04_005)
# =============================================================================

def gen_fig_4_5_credit_cards() -> Path:
    c = S.EconCanvas(
        width=840,
        height=520,
        title="信用卡借贷市场的金融资本需求与供给",
        subtitle="均衡利率为 15%、均衡借贷规模为 6,000 亿美元（对应横轴 $600）；偏离均衡将出现过剩或短缺",
    )
    ax = c.add_axes(
        98, 88, 682, 354,
        xlim=(0, 1140),
        ylim=(0, 26.2),
        xlabel="金融资本数量（十亿美元）",
        ylabel="利率（%）",
    )
    ax.draw_axes(
        x_ticks=[0, 200, 400, 600, 800, 1000],
        y_ticks=[0, 5, 10, 13, 15, 21, 25],
        x_fmt=lambda v: f"${int(v):,}",
        y_fmt=lambda v: f"{int(v)}%",
        ylabel_pos="left",
        ylabel_offset_x=-56.0,
        xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )

    # Exact Table 4.5 data
    d_pts = [(800, 11), (700, 13), (600, 15), (550, 17), (500, 19), (480, 21)]
    s_pts = [(420, 11), (510, 13), (600, 15), (660, 17), (720, 19), (750, 21)]

    ax.drop_lines(750, 21, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.drop_lines(600, 15, to_x=True, to_y=True, color=S.PRIMARY_NAVY, dash="5,4", width=1.45)
    ax.drop_lines(700, 13, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)

    ax.plot_curve([p[0] for p in d_pts], [p[1] for p in d_pts], color=S.DEMAND_BLUE, width=2.8, label="*D*", label_at="start", label_offset=(12, 8), label_size=14.5)
    ax.plot_curve([p[0] for p in s_pts], [p[1] for p in s_pts], color=S.SUPPLY_CRIMSON, width=2.8, label="*S*", label_at="end", label_offset=(10, -10), label_size=14.5)

    for q, r in d_pts:
        if (q, r) != (600, 15):
            ax.point(q, r, color=S.DEMAND_BLUE, radius=4.2)
    for q, r in s_pts:
        if (q, r) != (600, 15):
            ax.point(q, r, color=S.SUPPLY_CRIMSON, radius=4.2)

    ax.point(600, 15, label="*E*", offset=(14, -2), anchor="start", color=S.PRIMARY_NAVY, radius=5.5, font_size=14.0)

    # Braces for excess supply (21%) and excess demand (13%)
    p_es1 = ax.pt(480, 21.7)
    p_es2 = ax.pt(750, 21.7)
    c.add("annotations", f'<path d="{_curly_brace_path(p_es1, p_es2, height=11.0, side=-1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.1"/>')
    c.add_text(
        (p_es1[0] + p_es2[0]) / 2.0, p_es1[1] - 26,
        "超额供给（过剩）", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    p_ed1 = ax.pt(510, 12.2)
    p_ed2 = ax.pt(700, 12.2)
    c.add("annotations", f'<path d="{_curly_brace_path(p_ed1, p_ed2, height=11.0, side=1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.1"/>')
    c.add_text(
        (p_ed1[0] + p_ed2[0]) / 2.0, p_ed1[1] + 34,
        "超额需求（短缺）", font_size=12.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    # Right-side rate labels
    ax.text(835, 21.0, "高于均衡的利率（21%）", font_size=11.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    ax.text(835, 15.6, "均衡利率（15%）", font_size=11.5, color=S.PRIMARY_NAVY, weight="700", anchor="start")
    ax.text(835, 13.0, "低于均衡的利率（13%）", font_size=11.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    for x0, y0, y1 in [(762, 21.0, 21.0), (636, 15.0, 15.6), (712, 13.0, 13.0)]:
        p1 = ax.pt(x0, y0)
        p2 = ax.pt(826, y1)
        c.add("guides", f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{S.GUIDE_COLOR}" stroke-width="1.2" stroke-dasharray="3,3"/>')

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_005.svg")


# =============================================================================
# 5 & 6. Figures 4.6 & 4.7: U.S. Global Borrower Before / After Debt Uncertainty
# =============================================================================

def gen_fig_4_6_global_borrower_before() -> Path:
    c = S.EconCanvas(
        width=700,
        height=500,
        title="作为全球借款国的美国：美债不确定性出现之前",
        subtitle="包含外国部门在内的美国金融资本市场处于初始均衡点 E₀（Q₀，R₀）",
    )
    ax = c.add_axes(
        92, 86, 548, 344,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="金融资本数量", ylabel="回报率",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=40.0,
    )

    def d0_fn(x: float) -> float:
        return 11.2 - 1.55 * x + 0.062 * (x ** 2)

    def s0_fn(x: float) -> float:
        return 1.2 + 0.115 * (x ** 2)

    q0 = _solve_x(s0_fn, d0_fn)
    r0 = s0_fn(q0)

    ax.drop_lines(q0, r0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*R*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.5)
    ax.plot_function(d0_fn, 1.3, 8.7, color=S.DEMAND_BLUE, width=2.8, label="*D*_{0}", label_at="end", label_offset=(10, 4), label_size=14.5)
    ax.plot_function(s0_fn, 1.4, 8.5, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*_{0}", label_at="end", label_offset=(8, -10), label_size=14.5)
    ax.point(q0, r0, label="*E*_{0}", offset=(0, -18), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_014.svg")


def gen_fig_4_7_global_borrower_after() -> Path:
    c = S.EconCanvas(
        width=700,
        height=500,
        title="作为全球借款国的美国：美债不确定性出现之后",
        subtitle="外国投资者担忧美债风险使金融资本供给由 S₀ 左移至 S₁，均衡数量下降、回报率上升",
    )
    ax = c.add_axes(
        92, 86, 548, 344,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="金融资本数量", ylabel="回报率",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=40.0,
    )

    def d0_fn(x: float) -> float:
        return 11.2 - 1.55 * x + 0.062 * (x ** 2)

    def s0_fn(x: float) -> float:
        return 1.2 + 0.115 * (x ** 2)

    def s1_fn(x: float) -> float:
        return 2.75 + 0.132 * (x ** 2)

    q0 = _solve_x(s0_fn, d0_fn); r0 = s0_fn(q0)
    q1 = _solve_x(s1_fn, d0_fn); r1 = s1_fn(q1)

    ax.drop_lines(q0, r0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*R*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax.drop_lines(q1, r1, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*R*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)

    ax.plot_function(d0_fn, 1.3, 8.7, color=S.DEMAND_BLUE, width=2.8, label="*D*_{0}", label_at="end", label_offset=(10, 4), label_size=14.5)
    ax.plot_function(s0_fn, 1.4, 8.5, color=S.SUPPLY_CRIMSON_LIGHT, width=2.5, label="*S*_{0}", label_at="end", label_offset=(8, -10), label_size=14.0)
    ax.plot_function(s1_fn, 0.7, 7.2, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*_{1}", label_at="end", label_offset=(8, -10), label_size=14.5)

    ax.point(q0, r0, label="*E*_{0}", offset=(4, -17), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.5)
    ax.point(q1, r1, label="*E*_{1}", offset=(2, -17), anchor="middle", color=S.SUPPLY_CRIMSON, radius=5.4, font_size=13.5)

    ax.shift_arrow(7.8, 7.9, 6.4, 7.9, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1)
    ax.shift_arrow(6.4, 5.7, 5.0, 5.7, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1)
    ax.shift_arrow(3.5, 2.9, 1.9, 2.9, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_006.svg")


# =============================================================================
# 7. Figure 4.8: Credit Card Interest Rate Price Ceiling (CNX_Econ3e_C04_007)
# =============================================================================

def gen_fig_4_8_interest_ceiling() -> Path:
    c = S.EconCanvas(
        width=720,
        height=510,
        title="信用卡利率上限：价格上限的另一示例",
        subtitle="将利率上限 *R*_{c} 设在均衡利率 *R*_{0} 以下，导致借贷需求量 *Q*_{d} 超过供给量 *Q*_{s}，形成信贷短缺",
    )
    ax = c.add_axes(
        92, 86, 568, 350,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="数量（信用卡借贷规模）", ylabel="利率",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-46.0, xlabel_offset_y=40.0,
    )

    def d_fn(x: float) -> float:
        return 11.4 - 1.45 * x + 0.045 * (x ** 2)

    def s_fn(x: float) -> float:
        return 1.2 + 0.55 * x + 0.08 * (x ** 2)

    q0 = _solve_x(s_fn, d_fn); r0 = s_fn(q0)
    rc = 2.85
    qs = _solve_x(s_fn, lambda x: rc)
    qd = _solve_x(lambda x: rc, d_fn)

    ax.plot_hline(rc, x_min=0.0, x_max=9.4, color=S.HIGHLIGHT_AMBER, width=2.3, dash="7,4")
    c.add_text(ax.x0 - 10, ax.ty(rc), "*R*_{c}", font_size=13.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")
    ax.text(8.45, rc + 0.95, "价格上限\n设在此处", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle")

    ax.drop_lines(q0, r0, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*R*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax.drop_lines(qs, rc, to_x=True, to_y=False, x_label="*Q*_{s}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax.drop_lines(qd, rc, to_x=True, to_y=False, x_label="*Q*_{d}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)

    ax.plot_function(d_fn, 1.9, 9.1, color=S.DEMAND_BLUE, width=2.8, label="*D*", label_at="start", label_offset=(-4, -14), label_anchor="middle", label_size=14.5)
    ax.plot_function(s_fn, 1.2, 7.2, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*", label_at="end", label_offset=(8, -10), label_size=14.5)

    ax.point(q0, r0, label="*E*_{0}", offset=(0, -18), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(qs, rc, color=S.SUPPLY_CRIMSON, radius=5.0)
    ax.point(qd, rc, color=S.DEMAND_BLUE, radius=5.0)

    pb1 = ax.pt(qs + 0.08, rc - 0.30)
    pb2 = ax.pt(qd - 0.08, rc - 0.30)
    c.add("annotations", f'<path d="{_curly_brace_path(pb1, pb2, height=13.0, side=1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>')
    c.add_text(
        (pb1[0] + pb2[0]) / 2.0, pb1[1] + 36,
        "超额需求（短缺）", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_007.svg")


# =============================================================================
# 8. Figure 4.9: Generic Demand and Supply Curves (CNX_Econ3e_C04_008)
# =============================================================================

def gen_fig_4_9_generic_ds() -> Path:
    c = S.EconCanvas(
        width=700,
        height=540,
        title="通用需求与供给模型",
        subtitle="同一供求分析框架同时适用于商品与服务市场、劳动力市场和金融资本市场",
    )
    ax = c.add_axes(
        118, 86, 518, 344,
        xlim=(0, 10), ylim=(0, 10),
        xlabel="商品与服务数量\n劳动力数量\n金融资本数量",
        ylabel="价格 / 工资 / 回报率",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-62.0, xlabel_offset_y=64.0,
    )

    def d_fn(x: float) -> float:
        return 11.2 - 1.48 * x + 0.055 * (x ** 2)

    def s_fn(x: float) -> float:
        return 1.6 + 0.55 * x + 0.055 * (x ** 2)

    q0 = _solve_x(s_fn, d_fn); p0 = s_fn(q0)
    ax.drop_lines(q0, p0, to_x=True, to_y=True, x_label="*Q*", y_label="*P*", color=S.ACCENT_PURPLE, dash="5,4", font_size=14.0)
    ax.plot_function(d_fn, 1.2, 8.9, color=S.DEMAND_BLUE, width=2.8, label="*D*", label_at="end", label_offset=(10, 4), label_size=15.0)
    ax.plot_function(s_fn, 1.0, 8.2, color=S.SUPPLY_CRIMSON, width=2.8, label="*S*", label_at="end", label_offset=(8, -10), label_size=15.0)
    ax.point(q0, p0, label="*E*", offset=(14, -2), anchor="start", color=S.PRIMARY_NAVY, radius=5.6, font_size=14.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C04_008.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_4_2_nurses_labor(),
        gen_fig_4_3_technology_wages(),
        gen_fig_4_4_living_wage(),
        gen_fig_4_5_credit_cards(),
        gen_fig_4_6_global_borrower_before(),
        gen_fig_4_7_global_borrower_after(),
        gen_fig_4_8_interest_ceiling(),
        gen_fig_4_9_generic_ds(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
