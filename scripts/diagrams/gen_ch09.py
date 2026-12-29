# -*- coding: utf-8 -*-
"""
Chapter 09 (Monopoly) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 7 Chapter 09 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C09_001.svg  (Figure 9.2: Economies of Scale and Natural Monopoly)
  2. CNX_Econ3e_C09_008.svg  (Figure 9.3: Perceived Demand — Perfect Competitor vs. Monopolist)
  3. CNX_Econ3e_C09_004.svg  (Figure 9.4: Total Revenue and Total Cost for HealthPill)
  4. CNX_Econ3e_C09_005.svg  (Figure 9.5: Marginal Revenue and Marginal Cost for HealthPill)
  5. CNX_Econ3e_C09_006.svg  (Figure 9.6: Illustrating Profits at HealthPill)
  6. CNX_Econ3e_C09_007.svg  (Figure 9.7: How a Profit-Maximizing Monopoly Decides Price)
  7. CNX_Econ3e_C09_009.svg  (Figure 9.8: Monopolist's Marginal Revenue vs. Demand Curve)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import List

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
MEDIA_ZH = PROJECT_ROOT / "media_zh"
sys.path.insert(0, str(SCRIPT_DIR))

import style as S


# =============================================================================
# 1. Figure 9.2: Economies of Scale and Natural Monopoly (CNX_Econ3e_C09_001)
# =============================================================================

def gen_fig_9_2_natural_monopoly() -> Path:
    c = S.EconCanvas(
        width=780,
        height=510,
        title="规模经济与自然垄断",
        subtitle="当市场需求曲线与长期平均成本（LRAC）曲线相交于其向右下方倾斜的区间时，市场形成自然垄断",
    )
    ax = c.add_axes(
        96, 86, 622, 348,
        xlim=(0, 24800),
        ylim=(0, 10.5),
        xlabel="产量",
        ylabel="成本或价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[4000, 6000, 8000, 12000, 16000, 20000],
        y_ticks=None,
        x_fmt=lambda v: f"{int(v):,}",
        grid=False,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=40.0,
        origin_label=None,
        tick_font_size=11.0,
    )

    p0 = 4.6
    def lrac_fn(q: float) -> float:
        if q < 8000.0:
            u = (8000.0 - q) / 3000.0
            return p0 + 0.78 * (u ** 2.1)
        if q > 20000.0:
            u = (q - 20000.0) / 3500.0
            return p0 + 0.85 * (u ** 2.1)
        return p0

    q_int = 5000.0
    p1 = lrac_fn(q_int)  # 4.6 + 0.78 = 5.38

    # Smooth convex demand curve intersecting LRAC at (5000, p1)
    def d_fn(q: float) -> float:
        return 1.35 + (p1 - 1.35) * ((5000.0 / q) ** 1.25)

    ax.drop_lines(q_int, p1, to_x=True, to_y=True, y_label="*p*_{1}", color=S.ACCENT_PURPLE, dash="5,4", width=1.35, font_size=12.5)
    ax.drop_lines(8000, p0, to_x=True, to_y=True, y_label="*p*_{0}", color=S.ACCENT_PURPLE, dash="5,4", width=1.35, font_size=12.5)
    ax.drop_lines(20000, p0, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)

    ax.plot_function(lrac_fn, 4100, 23800, n=180, color=S.SUPPLY_CRIMSON, width=2.8, label="LRAC", label_at="end", label_offset=(0, -16), label_anchor="middle", label_size=13.5)
    ax.plot_function(d_fn, 3250, 15500, n=140, color=S.DEMAND_BLUE, width=2.8, label="需求（*D*）", label_at="end", label_offset=(8, -6), label_size=13.5)

    ax.point(q_int, p1, color=S.PRIMARY_NAVY, radius=5.2)
    ax.point(8000, p0, color=S.SUPPLY_CRIMSON, radius=5.0)
    ax.point(20000, p0, color=S.SUPPLY_CRIMSON, radius=5.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C09_001.svg")


# =============================================================================
# 2. Figure 9.3: Perceived Demand Curve (CNX_Econ3e_C09_008)
# =============================================================================

def gen_fig_9_3_perceived_demand() -> Path:
    c = S.EconCanvas(
        width=960,
        height=490,
        title="完全竞争企业与垄断企业面临的需求曲线",
        subtitle="完全竞争企业面对水平需求曲线（价格接受者）；垄断企业面对向下倾斜的市场需求曲线（需权衡价量）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=36,
        margin_top=104, margin_bottom=72,
        h_gap=96,
    )

    # Panel (a): Perfect competitor (horizontal perceived demand)
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 10.5), ylim=(0, 10.2),
        xlabel="数量", ylabel="价格（美元）",
        panel_title="(a) 完全竞争企业面临的需求曲线",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=42.0,
    )
    ax1.plot_hline(5.2, x_min=0.0, x_max=7.6, color=S.DEMAND_BLUE, width=2.8)
    c.add_text(ax1.x0 - 10, ax1.ty(5.2), "*P*", font_size=13.5, color=S.PRIMARY_NAVY, weight="700", anchor="end")
    ax1.drop_lines(2.8, 5.2, to_x=True, to_y=False, x_label="*Q*_{l}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax1.drop_lines(6.2, 5.2, to_x=True, to_y=False, x_label="*Q*_{h}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax1.point(2.8, 5.2, color=S.DEMAND_BLUE, radius=5.0)
    ax1.point(6.2, 5.2, color=S.DEMAND_BLUE, radius=5.0)
    ax1.text(7.9, 5.2, "企业面临\n的需求", font_size=12.0, color=S.DEMAND_BLUE, weight="700", anchor="start")

    # Panel (b): Monopolist (downward-sloping perceived demand)
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 10.5), ylim=(0, 10.2),
        xlabel="数量", ylabel="价格（美元）",
        panel_title="(b) 垄断企业面临的需求曲线",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=42.0,
    )

    def d_mon(x: float) -> float:
        return 9.2 - 1.15 * x + 0.038 * (x ** 2)

    ql, qh = 2.6, 5.6
    ph, pl = d_mon(ql), d_mon(qh)

    ax2.drop_lines(ql, ph, to_x=True, to_y=True, x_label="*Q*_{l}", y_label="*P*_{h}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax2.drop_lines(qh, pl, to_x=True, to_y=True, x_label="*Q*_{h}", y_label="*P*_{l}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax2.plot_function(d_mon, 1.3, 7.2, color=S.DEMAND_BLUE, width=2.8)
    ax2.point(ql, ph, label="S", offset=(10, -12), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)
    ax2.point(qh, pl, label="R", offset=(10, -12), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)
    ax2.text(7.4, d_mon(7.2) - 0.1, "企业面临\n的需求", font_size=12.0, color=S.DEMAND_BLUE, weight="700", anchor="start")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C09_008.svg")


# =============================================================================
# 3. Figure 9.4: Total Revenue & Total Cost for HealthPill (CNX_Econ3e_C09_004)
# =============================================================================

def gen_fig_9_4_healthpill_tr_tc() -> Path:
    c = S.EconCanvas(
        width=800,
        height=490,
        title="HealthPill 垄断企业的总收益与总成本",
        subtitle="垄断企业总收益（TR）先升后降；利润最大化产量位于 TR 高于 TC 垂直距离最大处（Q = 5）",
    )
    ax = c.add_axes(
        98, 86, 636, 326,
        xlim=(0, 9.6),
        ylim=(0, 7200),
        xlabel="数量（*Q*）",
        ylabel="总成本 / 总收益（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        y_ticks=[0, 1000, 2000, 3000, 4000, 5000, 6000, 7000],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v):,}" if v > 0 else "0",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Exact Table 9.2 / 9.3 data
    qs = [1, 2, 3, 4, 5, 6, 7, 8]
    trs = [1200, 2200, 3000, 3600, 4000, 4200, 4200, 4000]
    tcs = [500, 775, 1000, 1250, 1650, 2500, 4000, 6400]

    ax.plot_curve(qs, trs, color=S.DEMAND_BLUE, width=2.8, smooth=True, label="总收益（*TR*）", label_at="end", label_offset=(10, 6), label_size=13.0)
    ax.plot_curve(qs, tcs, color=S.SUPPLY_CRIMSON, width=2.8, smooth=True, label="总成本（*TC*）", label_at="end", label_offset=(-8, -18), label_anchor="middle", label_size=13.0)

    for q, tr, tc in zip(qs, trs, tcs):
        ax.point(q, tr, color=S.DEMAND_BLUE, radius=4.6)
        ax.point(q, tc, color=S.SUPPLY_CRIMSON, radius=4.6)

    # Subtle vertical highlight at Q=5 showing max profit ($2,350)
    ax.double_arrow(5.0, 1750, 5.0, 3900, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.8, label="最大利润 $2,350", label_offset=(-10, 0), anchor="end", font_size=11.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C09_004.svg")


# =============================================================================
# 4. Figure 9.5: Marginal Revenue & Marginal Cost for HealthPill (C09_005)
# =============================================================================

def gen_fig_9_5_healthpill_mr_mc() -> Path:
    c = S.EconCanvas(
        width=800,
        height=500,
        title="HealthPill 垄断企业的边际收益与边际成本",
        subtitle="垄断企业按 MR = MC 原则确定利润最大化产量（Q = 5，MR = MC = $400）",
    )
    ax = c.add_axes(
        98, 86, 636, 336,
        xlim=(0, 9.6),
        ylim=(-500, 3050),
        xlabel="数量（*Q*）",
        ylabel="边际成本 / 边际收益（美元）",
    )
    ax.draw_axes(
        x_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
        y_ticks=[-500, 0, 500, 1000, 1500, 2000, 2500, 3000],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v):,}" if v >= 0 else f"−${abs(int(v)):,}",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Zero horizontal axis line
    ax.plot_hline(0.0, color=S.PRIMARY_NAVY, width=1.4)

    # Exact Table 9.3 data
    qs = [1, 2, 3, 4, 5, 6, 7, 8]
    mrs = [1200, 1000, 800, 600, 400, 200, 0, -200]
    mcs = [500, 275, 225, 250, 400, 850, 1500, 2400]

    ax.plot_curve(qs, mrs, color=S.DEMAND_BLUE, width=2.8, label="边际收益（*MR*）", label_at="start", label_offset=(0, -20), label_anchor="start", label_size=13.0)
    ax.plot_curve(qs, mcs, color=S.ACCENT_TEAL, width=2.8, smooth=True, label="边际成本（*MC*）", label_at="end", label_offset=(-10, -18), label_anchor="middle", label_size=13.0)

    for q, mr, mc in zip(qs, mrs, mcs):
        if q != 5:
            ax.point(q, mr, color=S.DEMAND_BLUE, radius=4.5)
            ax.point(q, mc, color=S.ACCENT_TEAL, radius=4.5)

    ax.drop_lines(5, 400, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax.point(5, 400, color=S.HIGHLIGHT_AMBER, radius=5.8)

    ax.callout(
        (5.0, 480), (4.7, 1650),
        "最大可能利润点\n*Q* = 5，*MR* = *MC* = $400",
        bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, arrow_color_key="amber", font_size=12.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C09_005.svg")


# =============================================================================
# 5. Figure 9.6: Illustrating Profits at HealthPill (CNX_Econ3e_C09_006)
# =============================================================================

def gen_fig_9_6_healthpill_profits() -> Path:
    c = S.EconCanvas(
        width=820,
        height=510,
        title="HealthPill 垄断企业的利润图示",
        subtitle="由 MR = MC 确定产量 Q = 5，按需求曲线定价 P = $800；总收益矩形减去总成本矩形即为总利润（$2,350）",
    )
    ax = c.add_axes(
        98, 86, 622, 346,
        xlim=(0, 9.6),
        ylim=(-500, 3050),
        xlabel="数量（*Q*）",
        ylabel="边际成本 / 边际收益 / 价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
        y_ticks=[-500, 0, 500, 1000, 1500, 2000, 2500, 3000],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v):,}" if v >= 0 else f"−${abs(int(v)):,}",
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    ax.plot_hline(0.0, color=S.PRIMARY_NAVY, width=1.4)

    # Exact Table 9.5 data
    qs = [1, 2, 3, 4, 5, 6, 7, 8]
    ds = [1200, 1100, 1000, 900, 800, 700, 600, 500]
    mrs = [1200, 1000, 800, 600, 400, 200, 0, -200]
    mcs = [500, 275, 225, 250, 400, 850, 1500, 2400]
    acs = [500, 388, 333, 313, 330, 417, 571, 800]

    # Shaded rectangles at Q = 5: Total Cost [0,5]x[0,330], Total Profit [0,5]x[330,800]
    ax.shade_polygon([(0, 0), (5, 0), (5, 330), (0, 330)], color=S.SUPPLY_CRIMSON, opacity=0.14)
    ax.shade_polygon([(0, 330), (5, 330), (5, 800), (0, 800)], color=S.DEMAND_BLUE, opacity=0.22)

    ax.drop_lines(5, 800, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    ax.plot_curve(qs, ds, color=S.DEMAND_BLUE, width=2.7, label="需求（*D*）", label_at="end", label_offset=(8, 4), label_size=12.5)
    ax.plot_curve(qs, mrs, color=S.DEMAND_BLUE_LIGHT, width=2.4, label="边际收益（*MR*）", label_at="end", label_offset=(6, 12), label_anchor="middle", label_size=12.0)
    ax.plot_curve(qs, mcs, color=S.ACCENT_TEAL, width=2.7, smooth=True, label="边际成本（*MC*）", label_at="end", label_offset=(-8, -16), label_anchor="middle", label_size=12.5)
    ax.plot_curve(qs, acs, color=S.SUPPLY_CRIMSON, width=2.6, smooth=True, label="平均成本（*AC*）", label_at="end", label_offset=(8, -6), label_size=12.5)

    ax.point(5, 800, color=S.PRIMARY_NAVY, radius=5.4)
    ax.point(5, 400, color=S.ACCENT_TEAL, radius=4.6)
    ax.point(5, 330, color=S.SUPPLY_CRIMSON, radius=4.6)

    ax.callout(
        (4.85, 760), (5.5, 1780),
        "总利润 = ($800 − $330) × 5 = $2,350",
        bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, arrow_color_key="blue", font_size=11.5,
    )

    c.add_legend(
        118, 104,
        items=[
            {"label": "总利润（$2,350）", "kind": "box", "color": S.DEMAND_BLUE, "opacity": "0.28"},
            {"label": "总成本（$1,650）", "kind": "box", "color": S.SUPPLY_CRIMSON, "opacity": "0.20"},
        ],
        anchor="left",
        font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C09_006.svg")


# =============================================================================
# 6. Figure 9.7: How a Profit-Maximizing Monopoly Decides Price (C09_007)
# =============================================================================

def gen_fig_9_7_monopoly_3steps() -> Path:
    c = S.EconCanvas(
        width=840,
        height=540,
        title="利润最大化的垄断企业如何决定产量与价格",
        subtitle="三步法：① 找 MR = MC 确定产量 Q₁；② 在需求曲线上找对应价格 P₁；③ 比较 P₁ 与平均成本 P₂ 得出利润",
    )
    ax = c.add_axes(
        196, 92, 578, 368,
        xlim=(0, 10.6),
        ylim=(0, 10.5),
        xlabel="数量",
        ylabel="价格（美元）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=40.0,
    )

    # Exact linear Demand D(q) = 9.8 - 1.0*q and MR(q) = 9.8 - 2.0*q
    def d_fn(q: float) -> float:
        return 9.8 - 1.0 * q

    def mr_fn(q: float) -> float:
        return 9.8 - 2.0 * q

    # Smooth AC (min at q=5.0, y=3.0) and MC passing through (3.85, 2.1) = MR(3.85) and (5.0, 3.0)
    q1 = 3.85
    p1 = d_fn(q1)        # 5.95
    mr_mc_y = mr_fn(q1)  # 2.10

    def ac_fn(q: float) -> float:
        return 3.0 + 0.175 * ((q - 5.0) ** 2)

    p2 = ac_fn(q1)       # 3.0 + 0.175 * 1.3225 = 3.23

    mc_pts = [(1.2, 2.0), (2.2, 1.45), (3.1, 1.65), (q1, mr_mc_y), (5.0, 3.0), (6.4, 4.9), (7.8, 7.2)]

    # Shaded profit rectangle [0, q1] x [p2, p1]
    ax.shade_polygon([(0, p2), (q1, p2), (q1, p1), (0, p1)], color=S.ACCENT_TEAL, opacity=0.20)

    ax.drop_lines(q1, p1, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)
    ax.drop_lines(q1, p2, to_x=False, to_y=True, y_label="*P*_{2}", color=S.ACCENT_PURPLE, dash="5,4", font_size=13.0)

    ax.plot_function(d_fn, 0.0, 6.8, color=S.DEMAND_BLUE, width=2.8, label="需求（*D*）", label_at="end", label_offset=(10, -4), label_size=13.0)
    ax.plot_function(mr_fn, 0.0, 4.9, color=S.DEMAND_BLUE_LIGHT, width=2.5, label="边际收益（*MR*）", label_at="end", label_offset=(8, -10), label_size=12.5)
    ax.plot_function(ac_fn, 0.9, 9.1, color=S.SUPPLY_CRIMSON, width=2.6, label="平均成本\n（*AC*）", label_at="end", label_offset=(8, -4), label_size=12.5)
    ax.plot_curve([p[0] for p in mc_pts], [p[1] for p in mc_pts], color=S.ACCENT_TEAL, width=2.7, smooth=True, label="边际成本\n（*MC*）", label_at="end", label_offset=(6, -16), label_anchor="middle", label_size=12.5)

    ax.point(q1, p1, label="R", offset=(0, -16), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(q1, p2, label="S", offset=(12, -10), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.2, font_size=13.5)
    ax.point(q1, mr_mc_y, color=S.HIGHLIGHT_AMBER, radius=5.4)

    # Step 1, Step 2, Step 3 clean callouts
    ax.callout(
        (q1 + 0.12, mr_mc_y), (8.45, 1.35),
        "步骤 1：找 *MR* = *MC*\n确定利润最大化产量 *Q*_{1}",
        bg=S.PALETTE["amber_pale"], border=S.HIGHLIGHT_AMBER, arrow_color_key="amber", font_size=11.5,
    )
    ax.callout(
        (q1 + 0.15, p1 + 0.15), (6.5, 9.25),
        "步骤 2：在需求曲线上确定\n产量 *Q*_{1} 对应的售价 *P*_{1}",
        bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, arrow_color_key="blue", font_size=11.5,
    )
    # Step 3 callout on left outside Y-axis pointing into shaded profit box
    p_box_tgt = ax.pt(1.15, (p1 + p2) / 2.0)
    c.add_callout(
        96, ax.ty(2.15),
        "步骤 3：确定总利润\n(*P*_{1} − *P*_{2}) × *Q*_{1}",
        target=p_box_tgt,
        bg=S.PALETTE["teal_pale"], border=S.ACCENT_TEAL, arrow_color_key="teal", font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C09_007.svg")


# =============================================================================
# 7. Figure 9.8: Monopolist's MR Curve vs. Demand Curve (CNX_Econ3e_C09_009)
# =============================================================================

def gen_fig_9_8_mr_vs_demand() -> Path:
    c = S.EconCanvas(
        width=700,
        height=490,
        title="垄断企业的边际收益（MR）曲线与需求曲线",
        subtitle="对于线性向下倾斜的需求曲线，垄断企业的边际收益曲线斜率为需求曲线的两倍，始终位于需求曲线下方",
    )
    ax = c.add_axes(
        92, 92, 540, 290,
        xlim=(0, 10.2),
        ylim=(0, 10.2),
        xlabel="*Q*",
        ylabel="*P*",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        xlabel_pos="right", ylabel_pos="top",
    )

    # Linear demand from (0, 8.2) to (8.2, 0.0); MR from (0, 8.2) through (4.1, 0.0) to (4.8, -1.4)
    ax.plot_curve([0.0, 8.2], [8.2, 0.0], color=S.DEMAND_BLUE, width=2.9, label="需求（*D*）", label_at="end", label_offset=(10, -16), label_size=14.0)
    ax.plot_curve([0.0, 4.85], [8.2, -1.5], color=S.ACCENT_TEAL, width=2.8, clip=False, label="边际收益（*MR*）", label_at="end", label_offset=(12, 4), label_size=14.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C09_009.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_9_2_natural_monopoly(),
        gen_fig_9_3_perceived_demand(),
        gen_fig_9_4_healthpill_tr_tc(),
        gen_fig_9_5_healthpill_mr_mc(),
        gen_fig_9_6_healthpill_profits(),
        gen_fig_9_7_monopoly_3steps(),
        gen_fig_9_8_mr_vs_demand(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
