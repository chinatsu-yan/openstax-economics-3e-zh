# -*- coding: utf-8 -*-
"""
Chapter 07 (Production, Costs, and Industry Structure) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 5 Chapter 07 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C07_002.svg  (Figure 7.7: How Output Affects Total Costs)
  2. CNX_Econ3e_C07_003.svg  (Figure 7.8: Cost Curves at the Clip Joint)
  3. CNX_Econ3e_C07_004.svg  (Figure 7.9: Economies of Scale)
  4. CNX_Econ3e_C07_005.svg  (Figure 7.10: From SRAC Curves to LRAC Curve)
  5. CNX_Econ3e_C07_008.svg  (Figure 7.11: LRAC Curve and Firm Size)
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
    height: float = 10.0,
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


# =============================================================================
# 1. Figure 7.7: How Output Affects Total Costs (CNX_Econ3e_C07_002)
# =============================================================================

def gen_fig_7_7_total_costs() -> Path:
    c = S.EconCanvas(
        width=760,
        height=490,
        title="产量如何影响总成本",
        subtitle="零产量时仍存在 $160 固定成本；随产量增加，可变成本不断叠加形成总成本曲线",
    )
    ax = c.add_axes(
        96, 86, 602, 326,
        xlim=(0, 92),
        ylim=(0, 720),
        xlabel="产量",
        ylabel="总成本（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90],
        y_ticks=[0, 100, 200, 300, 400, 500, 600, 700],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v)}",
        ylabel_pos="left",
        ylabel_offset_x=-56.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Exact Table 7.9 points: (0,160), (16,240), (40,320), (60,400), (72,480), (80,560), (84,640)
    pts = [(0, 160), (16, 240), (40, 320), (60, 400), (72, 480), (80, 560), (84, 640)]
    ax.plot_curve(
        [p[0] for p in pts], [p[1] for p in pts],
        color=S.DEMAND_BLUE, width=2.9, smooth=True,
        label="总成本 (*TC*)", label_at="end", label_offset=(-18, -18), label_anchor="end", label_size=13.0,
    )
    for q, tc in pts[1:]:
        ax.point(q, tc, color=S.DEMAND_BLUE, radius=4.8)

    # Curly brace for Fixed Cost ($160)
    pb1 = ax.pt(2.6, 156)
    pb2 = ax.pt(2.6, 8)
    c.add("annotations", f'<path d="{_curly_brace_path(pb1, pb2, height=10.0, side=-1.0)}" fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.1"/>')
    ax.text(7.5, 82, "固定成本\n($160)", font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="start")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C07_002.svg")


# =============================================================================
# 2. Figure 7.8: Cost Curves at the Clip Joint (CNX_Econ3e_C07_003)
# =============================================================================

def gen_fig_7_8_unit_cost_curves() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="理发店的单位成本曲线（MC、ATC 与 AVC）",
        subtitle="边际成本（MC）曲线依次穿过平均可变成本（AVC）和平均总成本（ATC）曲线的最低点",
    )
    ax = c.add_axes(
        92, 86, 608, 348,
        xlim=(0, 102),
        ylim=(0, 21.8),
        xlabel="产量",
        ylabel="成本（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
        y_ticks=[0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v)}",
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Exact Table 7.10 data points with smooth interpolation hitting exact intersections:
    # AVC min at (60, 4.00); ATC min at (72, 6.67) where MC intersects both!
    mc_pts = [(16, 15.0), (24, 7.6), (34, 3.9), (44, 3.2), (60, 4.00), (72, 6.67), (78, 9.2), (82, 13.8), (85, 20.5)]
    atc_pts = [(16, 15.0), (26, 11.1), (40, 8.0), (54, 7.0), (66, 6.69), (72, 6.67), (78, 6.88), (84, 7.62), (88, 8.8)]
    avc_pts = [(16, 5.0), (30, 4.45), (46, 4.08), (60, 4.00), (72, 4.44), (80, 5.00), (86, 5.95), (91, 7.4)]

    # Dashed guides at AVC min (60, 4.00) and ATC min (72, 6.67)
    ax.drop_lines(60, 4.00, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax.drop_lines(72, 6.67, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    ax.plot_curve([p[0] for p in mc_pts], [p[1] for p in mc_pts], color=S.ACCENT_TEAL, width=2.8, smooth=True, label="*MC*", label_at="end", label_offset=(-14, -6), label_anchor="end", label_size=14.0)
    ax.plot_curve([p[0] for p in atc_pts], [p[1] for p in atc_pts], color=S.DEMAND_BLUE, width=2.8, smooth=True, label="*ATC*", label_at="end", label_offset=(6, -12), label_anchor="start", label_size=14.0)
    ax.plot_curve([p[0] for p in avc_pts], [p[1] for p in avc_pts], color=S.SUPPLY_CRIMSON, width=2.8, smooth=True, label="*AVC*", label_at="end", label_offset=(6, -10), label_anchor="start", label_size=14.0)

    ax.point(60, 4.00, color=S.PRIMARY_NAVY, radius=5.2)
    ax.point(72, 6.67, color=S.PRIMARY_NAVY, radius=5.2)

    c.add_legend(
        118, 106,
        items=[
            {"label": "边际成本（*MC*）", "kind": "line", "color": S.ACCENT_TEAL},
            {"label": "平均总成本（*ATC*）", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "平均可变成本（*AVC*）", "kind": "line", "color": S.SUPPLY_CRIMSON},
        ],
        anchor="left",
        font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C07_003.svg")


# =============================================================================
# 3. Figure 7.9: Economies of Scale (CNX_Econ3e_C07_004)
# =============================================================================

def gen_fig_7_9_economies_of_scale() -> Path:
    c = S.EconCanvas(
        width=780,
        height=490,
        title="规模经济",
        subtitle="随着工厂生产规模由小型（S）扩大到中型（M）与大型（L），单位闹钟的平均生产成本持续下降",
    )
    ax = c.add_axes(
        96, 86, 622, 326,
        xlim=(0, 5800),
        ylim=(0, 14.6),
        xlabel="产量（台）",
        ylabel="平均生产成本（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 1000, 2000, 3000, 4000, 5000],
        y_ticks=[0, 2, 4, 6, 8, 10, 12, 14],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v)}" if v > 0 else "0",
        ylabel_pos="left",
        ylabel_offset_x=-54.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Smooth convex decreasing curve passing exactly through (1000,12), (2000,8), (5000,4)
    # Using y = a + b / (q + c): solve exact!
    # Try c = 1000: at q=1000, 1/2000=0.0005; q=2000, 1/3000=0.0003333; q=5000, 1/6000=0.0001667!
    # WAIT A SECOND!! Look at those reciprocals: 3/6000, 2/6000, 1/6000 -> EXACT arithmetic progression!!
    # So y = 0 + 24000 / (q + 1000) gives:
    # q=1000 -> 24000/2000 = 12.0!
    # q=2000 -> 24000/3000 = 8.0!
    # q=5000 -> 24000/6000 = 4.0!
    # EXACT ANALYTICAL FORMULA!!
    def ac_fn(q: float) -> float:
        return 24000.0 / (q + 1000.0)

    ax.drop_lines(1000, 12.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax.drop_lines(2000, 8.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax.drop_lines(5000, 4.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    ax.plot_function(ac_fn, 720, 5600, color=S.DEMAND_BLUE, width=2.9)

    ax.point(1000, 12.0, label="S (1,000，$12)", offset=(14, -10), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=12.5)
    ax.point(2000, 8.0, label="M (2,000，$8)", offset=(14, -12), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=12.5)
    ax.point(5000, 4.0, label="L (5,000，$4)", offset=(-6, -18), anchor="middle", color=S.DEMAND_BLUE, radius=5.4, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C07_004.svg")


# =============================================================================
# 4. Figure 7.10: From SRAC Curves to LRAC Curve (CNX_Econ3e_C07_005)
# =============================================================================

def gen_fig_7_10_srac_to_lrac() -> Path:
    c = S.EconCanvas(
        width=840,
        height=560,
        title="从短期平均成本（SRAC）曲线到长期平均成本（LRAC）曲线",
        subtitle="LRAC 曲线是所有 SRAC 曲线的下包络线，依次呈现规模经济、规模报酬不变与规模不经济三个阶段",
    )
    ax = c.add_axes(
        86, 86, 696, 316,
        xlim=(0, 10.4),
        ylim=(0, 10.0),
        xlabel="",
        ylabel="成本（美元）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0,
    )

    # Mathematically exact lower envelope LRAC(x)
    def lrac_fn(x: float) -> float:
        if x < 3.8:
            return 3.0 + 0.38 * ((3.8 - x) ** 2)
        if x > 6.4:
            return 3.0 + 0.38 * ((x - 6.4) ** 2)
        return 3.0

    def lrac_deriv(x: float) -> float:
        if x < 3.8:
            return -0.76 * (3.8 - x)
        if x > 6.4:
            return 0.76 * (x - 6.4)
        return 0.0

    # Tangent points Q1..Q5
    q_pts = [1.3, 3.0, 5.1, 7.2, 8.9]
    k_srac = 1.45  # strictly > 0.38 so SRAC_i is tangent from above everywhere!

    # Draw LRAC curve first (lower envelope)
    ax.plot_function(lrac_fn, 0.7, 9.5, n=180, color=S.DEMAND_BLUE, width=3.1)

    # Draw 5 tangent SRAC_i curves
    for idx, qi in enumerate(q_pts, 1):
        yi = lrac_fn(qi)
        mi = lrac_deriv(qi)

        def srac_i(x: float, q0=qi, y0=yi, m0=mi) -> float:
            return y0 + m0 * (x - q0) + k_srac * ((x - q0) ** 2)

        # Find x range where srac_i(x) <= 8.6
        # Solve k*(dx)^2 + m*dx + (y0 - 8.6) = 0
        disc = mi * mi - 4.0 * k_srac * (yi - 8.5)
        sq = math.sqrt(max(0.0, disc))
        x_lo = max(0.35, qi + (-mi - sq) / (2.0 * k_srac))
        x_hi = min(9.85, qi + (-mi + sq) / (2.0 * k_srac))

        ax.plot_function(srac_i, x_lo, x_hi, n=80, color=S.ACCENT_PURPLE, width=2.2)
        ax.drop_lines(qi, yi, to_x=True, to_y=False, x_label=f"*Q*_{{{idx}}}", color=S.ACCENT_PURPLE, dash="5,4", width=1.35, font_size=12.5)
        ax.point(qi, yi, color=S.DEMAND_BLUE, radius=4.8)

        # Label SRAC_i centered inside the U-bowl just above minimum!
        x_min_srac = qi - mi / (2.0 * k_srac)
        y_min_srac = srac_i(x_min_srac)
        ax.text(x_min_srac, y_min_srac + 1.85, f"SRAC_{{{idx}}}", font_size=12.0, color=S.ACCENT_PURPLE, weight="700")

    # Leader annotation for LRAC on right
    p_l_tgt = ax.pt(9.25, lrac_fn(9.25))
    c.add(
        "annotations",
        f'<path d="M {p_l_tgt[0] + 28:.1f},{p_l_tgt[1] + 54:.1f} L {p_l_tgt[0] + 28:.1f},{p_l_tgt[1] + 26:.1f} L {p_l_tgt[0] + 4:.1f},{p_l_tgt[1] + 4:.1f}" '
        f'fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="1.6" marker-end="url(#arrow-sm-blue)"/>',
    )
    c.add_text(p_l_tgt[0] + 30, p_l_tgt[1] + 68, "LRAC", font_size=13.5, color=S.DEMAND_BLUE, weight="700", anchor="middle")

    # X-axis title "产量"
    c.add_text(ax.tx(5.1), ax.y0 + ax.h + 44, "产量", font_size=13.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle")

    # Three upward zone arrows & labels at bottom (matching original)
    zones = [
        (2.15, lrac_fn(2.15) - 0.25, "规模经济"),
        (4.15, lrac_fn(4.15) - 0.25, "规模报酬不变"),
        (8.05, lrac_fn(8.05) - 0.25, "规模不经济"),
    ]
    y_lbl = 508.0
    for zx, zy, zlbl in zones:
        px = ax.tx(zx)
        py_top = ax.ty(zy)
        c.add(
            "annotations",
            f'<line x1="{px:.1f}" y1="{y_lbl - 22:.1f}" x2="{px:.1f}" y2="{py_top + 6:.1f}" '
            f'stroke="{S.PRIMARY_NAVY}" stroke-width="1.7" marker-end="url(#arrow-sm-navy)"/>',
        )
        c.add_text(px, y_lbl, zlbl, font_size=13.0, color=S.PRIMARY_NAVY, weight="700", anchor="middle")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C07_005.svg")


# =============================================================================
# 5. Figure 7.11: LRAC Curve and Size/Number of Firms (CNX_Econ3e_C07_008)
# =============================================================================

def gen_fig_7_11_lrac_firm_size() -> Path:
    c = S.EconCanvas(
        width=960,
        height=490,
        title="长期平均成本（LRAC）曲线与企业规模及数量",
        subtitle="具有明确最低点时低成本企业集中在规模 R；存在平底区间时 R 至 S 之间不同规模的企业均可有效竞争",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=32,
        margin_top=104, margin_bottom=72,
        h_gap=96,
    )

    # Panel (a): Clear minimum at R(10000, 500)
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 22500), ylim=(0, 1250),
        xlabel="产量", ylabel="成本（美元）",
        panel_title="(a) 具有明确最低点的 LRAC 曲线",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[5000, 10000, 15000, 20000],
        y_ticks=[500],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v)}",
        grid=False,
        ylabel_pos="left", ylabel_offset_x=-54.0, xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )

    def lrac_a(q: float) -> float:
        u = (q - 10000.0) / 5000.0
        return 500.0 + 135.0 * (u ** 2)

    ax1.drop_lines(10000, 500, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax1.plot_function(lrac_a, 1400, 21000, color=S.DEMAND_BLUE, width=2.8)
    ax1.point(5000, lrac_a(5000), color=S.DEMAND_BLUE, radius=4.6)
    ax1.point(10000, 500, label="R", offset=(0, -18), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)
    ax1.point(20000, lrac_a(20000), color=S.DEMAND_BLUE, radius=4.6)

    # Panel (b): Flat-bottomed LRAC from R(5000, 500) to S(20000, 500)
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 26000), ylim=(0, 1250),
        xlabel="产量", ylabel="成本（美元）",
        panel_title="(b) 平底型 LRAC 曲线",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[5000, 10000, 15000, 20000],
        y_ticks=[500],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v)}",
        grid=False,
        ylabel_pos="left", ylabel_offset_x=-54.0, xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )

    def lrac_b(q: float) -> float:
        if q < 5000.0:
            u = (5000.0 - q) / 3000.0
            return 500.0 + 420.0 * (u ** 2.3)
        if q > 20000.0:
            u = (q - 20000.0) / 4000.0
            return 500.0 + 380.0 * (u ** 2.3)
        return 500.0

    ax2.drop_lines(5000, 500, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax2.drop_lines(20000, 500, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax2.plot_function(lrac_b, 1400, 24800, n=180, color=S.DEMAND_BLUE, width=2.8)
    ax2.point(5000, 500, label="R", offset=(0, -18), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)
    ax2.point(20000, 500, label="S", offset=(0, -18), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C07_008.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_7_7_total_costs(),
        gen_fig_7_8_unit_cost_curves(),
        gen_fig_7_9_economies_of_scale(),
        gen_fig_7_10_srac_to_lrac(),
        gen_fig_7_11_lrac_firm_size(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
