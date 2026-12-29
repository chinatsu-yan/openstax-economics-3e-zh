# -*- coding: utf-8 -*-
"""
Chapter 34 (Globalization and Protectionism)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 3 Chapter 34 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C34_001.svg  (Figure 34.2: The Sugar Trade between Brazil and the United States)
  2. CNX_Econ3e_C34_003.svg  (Figure 34.3: Free Trade of Sugar — Gains from Trade)
  3. CNX_Econ3e_C34_002.svg  (Figure 34.4: U.S. Sugar Supply and Demand)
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
# 1. Figure 34.2: The Sugar Trade between Brazil and the United States
# (CNX_Econ3e_C34_001)
# =============================================================================

def gen_fig_34_2_sugar_trade() -> Path:
    c = S.EconCanvas(
        width=1180,
        height=600,
        title="巴西与美国的食糖贸易",
        subtitle="无贸易时巴西糖价为 12 美分/磅、美国为 24 美分/磅；自由贸易使两国糖价收敛至 16 美分/磅，巴西出口 15 吨、美国进口 15 吨",
    )

    # Custom two-panel layout with generous right margins for horizontal price labels
    panel_w = 390.0
    panel_h = 370.0
    top_y = 112.0
    ax1_x = 86.0
    ax2_x = 644.0

    # --- Panel (a): Brazil ---
    ax1 = c.add_axes(
        ax1_x, top_y, panel_w, panel_h,
        xlim=(8.0, 64.0),
        ylim=(0.0, 0.31),
        xlabel="数量（吨食糖）",
        ylabel="价格（美分 / 磅）",
        panel_title="(a) 巴西（出口国）",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[8, 20, 25, 28, 30, 35, 40, 60],
        x_tick_labels={
            8: "0", 20: "20", 25: "25", 28: "", 30: "30", 35: "", 40: "40", 60: "60",
        },
        y_ticks=[0.0, 0.05, 0.10, 0.12, 0.14, 0.16, 0.20, 0.25, 0.30],
        y_tick_labels={
            0.0: ".00", 0.05: ".05", 0.10: ".10", 0.12: ".12",
            0.14: ".14", 0.16: ".16", 0.20: ".20", 0.25: ".25", 0.30: ".30",
        },
        grid=False,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=54.0,
        tick_font_size=10.5,
    )
    ax1.draw_axis_break("x", frac=0.11)
    # Staggered secondary X-tick labels (28 and 35) slightly lower for zero crowding
    ax1.text(28.0, 0.0, "28", font_size=10.0, color=S.ACCENT_PURPLE, weight="600", anchor="middle", dy_px=31.0, halo=False)
    ax1.text(35.0, 0.0, "35", font_size=10.0, color=S.ACCENT_PURPLE, weight="600", anchor="middle", dy_px=31.0, halo=False)

    # Exact Table 34.1 points for Brazil
    br_p = [0.08, 0.12, 0.14, 0.16, 0.20, 0.24, 0.28]
    br_qs = [20, 30, 35, 40, 45, 50, 55]
    br_qd = [35, 30, 28, 25, 21, 18, 15]

    # Horizontal price lines in Panel (a)
    for py_val in [0.12, 0.14, 0.16]:
        p1x, py_px = ax1.pt(8.0, py_val)
        p2x, _ = ax1.pt(64.0, py_val)
        c.add(
            "guides",
            f'<line x1="{p1x:.1f}" y1="{py_px:.1f}" x2="{p2x:.1f}" y2="{py_px:.1f}" '
            f'stroke="{S.ACCENT_PURPLE}" stroke-width="1.3" stroke-dasharray="5,4"/>',
        )

    # Vertical drop lines for Brazil
    for (qx, py_val) in [(25, 0.16), (28, 0.14), (30, 0.12), (35, 0.14), (40, 0.16)]:
        ax1.drop_lines(qx, py_val, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="4,4", width=1.25)

    # Curves & data dots
    ax1.plot_curve(br_qd, br_p, color=S.DEMAND_BLUE, width=2.7, label="*D*", label_at="end", label_offset=(10.0, 0.0), label_size=13.5)
    ax1.plot_curve(br_qs, br_p, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*", label_at="end", label_offset=(10.0, 0.0), label_size=13.5)
    for x, y in zip(br_qd, br_p):
        ax1.point(x, y, color=S.DEMAND_BLUE, radius=3.8)
    for x, y in zip(br_qs, br_p):
        ax1.point(x, y, color=S.SUPPLY_CRIMSON, radius=3.8)
    ax1.point(30, 0.12, label="*E*", offset=(10.0, 10.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)

    # Exports bracket between Qd=25 and Qs=40 at P=0.16
    ax1.bracket_x(25.0, 40.0, 0.170, label="出口 15 吨", direction="up", depth_px=9.0, color=S.HIGHLIGHT_AMBER, font_size=11.0)

    # Clean non-overlapping price labels to the right of Panel (a) with delicate leaders
    right_a = ax1_x + panel_w + 10.0
    c.add_text(right_a + 18.0, ax1.ty(0.205), "自由贸易价格\n（16 美分）", font_size=10.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    c.add("annotations", f'<line x1="{right_a + 14:.1f}" y1="{ax1.ty(0.195):.1f}" x2="{ax1_x + panel_w + 2:.1f}" y2="{ax1.ty(0.16):.1f}" stroke="{S.PRIMARY_NAVY}" stroke-width="1.2" marker-end="url(#arrow-sm-navy)"/>')

    c.add_text(right_a + 18.0, ax1.ty(0.140), "部分保护价格\n（14 美分）", font_size=10.5, color=S.TEXT_MUTED, weight="600", anchor="start")
    c.add("annotations", f'<line x1="{right_a + 14:.1f}" y1="{ax1.ty(0.140):.1f}" x2="{ax1_x + panel_w + 2:.1f}" y2="{ax1.ty(0.14):.1f}" stroke="{S.TEXT_MUTED}" stroke-width="1.1"/>')

    c.add_text(right_a + 18.0, ax1.ty(0.080), "无贸易价格\n（12 美分）", font_size=10.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    c.add("annotations", f'<line x1="{right_a + 14:.1f}" y1="{ax1.ty(0.090):.1f}" x2="{ax1_x + panel_w + 2:.1f}" y2="{ax1.ty(0.12):.1f}" stroke="{S.PRIMARY_NAVY}" stroke-width="1.2" marker-end="url(#arrow-sm-navy)"/>')

    # --- Panel (b): The United States ---
    ax2 = c.add_axes(
        ax2_x, top_y, panel_w, panel_h,
        xlim=(46.0, 122.0),
        ylim=(0.0, 0.31),
        xlabel="数量（吨食糖）",
        ylabel="价格（美分 / 磅）",
        panel_title="(b) 美国（进口国）",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[46, 60, 72, 76, 80, 83, 87, 100, 120],
        x_tick_labels={
            46: "0", 60: "60", 72: "72", 76: "", 80: "80", 83: "", 87: "87", 100: "100", 120: "120",
        },
        y_ticks=[0.0, 0.05, 0.10, 0.16, 0.20, 0.24, 0.25, 0.30],
        y_tick_labels={
            0.0: ".00", 0.05: ".05", 0.10: ".10", 0.16: ".16",
            0.20: ".20", 0.24: ".24", 0.25: "", 0.30: ".30",
        },
        grid=False,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=54.0,
        tick_font_size=10.5,
    )
    ax2.draw_axis_break("x", frac=0.10)
    # Staggered secondary X-tick labels (76 and 83)
    ax2.text(76.0, 0.0, "76", font_size=10.0, color=S.ACCENT_PURPLE, weight="600", anchor="middle", dy_px=31.0, halo=False)
    ax2.text(83.0, 0.0, "83", font_size=10.0, color=S.ACCENT_PURPLE, weight="600", anchor="middle", dy_px=31.0, halo=False)

    # Exact Table 34.1 points for United States
    us_p = [0.08, 0.12, 0.14, 0.16, 0.20, 0.24, 0.28]
    us_qs = [60, 66, 69, 72, 76, 80, 82]
    us_qd = [100, 93, 90, 87, 83, 80, 78]

    # Cross-panel connecting dashed line at free-trade price 0.16
    y16_px = ax1.ty(0.16)
    c.add(
        "guides",
        f'<line x1="{ax1_x + panel_w:.1f}" y1="{y16_px:.1f}" x2="{ax2_x:.1f}" y2="{y16_px:.1f}" '
        f'stroke="{S.ACCENT_PURPLE}" stroke-width="1.2" stroke-dasharray="4,5" opacity="0.55"/>',
    )

    # Horizontal price lines in Panel (b)
    for py_val in [0.16, 0.20, 0.24]:
        p1x, py_px = ax2.pt(46.0, py_val)
        p2x, _ = ax2.pt(122.0, py_val)
        c.add(
            "guides",
            f'<line x1="{p1x:.1f}" y1="{py_px:.1f}" x2="{p2x:.1f}" y2="{py_px:.1f}" '
            f'stroke="{S.ACCENT_PURPLE}" stroke-width="1.3" stroke-dasharray="5,4"/>',
        )

    # Vertical drop lines for U.S.
    for (qx, py_val) in [(72, 0.16), (76, 0.20), (80, 0.24), (83, 0.20), (87, 0.16)]:
        ax2.drop_lines(qx, py_val, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="4,4", width=1.25)

    # Curves & data dots
    ax2.plot_curve(us_qd, us_p, color=S.DEMAND_BLUE, width=2.7, label="*D*", label_at="end", label_offset=(-12.0, 0.0), label_anchor="end", label_size=13.5)
    ax2.plot_curve(us_qs, us_p, color=S.SUPPLY_CRIMSON, width=2.7, label="*S*", label_at="end", label_offset=(10.0, 0.0), label_size=13.5)
    for x, y in zip(us_qd, us_p):
        ax2.point(x, y, color=S.DEMAND_BLUE, radius=3.8)
    for x, y in zip(us_qs, us_p):
        ax2.point(x, y, color=S.SUPPLY_CRIMSON, radius=3.8)
    ax2.point(80, 0.24, label="*E*", offset=(11.0, -6.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)

    # Imports bracket between Qs=72 and Qd=87 at P=0.16
    ax2.bracket_x(72.0, 87.0, 0.150, label="进口 15 吨", direction="down", depth_px=9.0, color=S.HIGHLIGHT_AMBER, font_size=11.0)

    # Price labels to the right of Panel (b)
    right_b = ax2_x + panel_w + 10.0
    c.add_text(right_b + 6.0, ax2.ty(0.245), "无贸易价格\n（24 美分）", font_size=10.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")
    c.add_text(right_b + 6.0, ax2.ty(0.200), "部分保护价格\n（20 美分）", font_size=10.5, color=S.TEXT_MUTED, weight="600", anchor="start")
    c.add_text(right_b + 6.0, ax2.ty(0.155), "自由贸易价格\n（16 美分）", font_size=10.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C34_001.svg")


# =============================================================================
# 2. Figure 34.3: Free Trade of Sugar — Gains from Trade (CNX_Econ3e_C34_003)
# =============================================================================

def gen_fig_34_3_free_trade_gains() -> Path:
    c = S.EconCanvas(
        width=1080,
        height=560,
        title="食糖自由贸易与贸易收益",
        subtitle="自由贸易使出口国巴西（a）与进口国美国（b）的社会总剩余均净增加（蓝色阴影三角形），同时带来收入分配效应",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=78, margin_right=58,
        margin_top=108, margin_bottom=82,
        h_gap=108,
    )

    # Shared free-trade price y_free = 5.4 across both panels (ylim 0..10.2)
    y_free = 5.4

    # --- Panel (a): Brazil (Exporter) ---
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.2),
        xlabel="食糖数量（吨）",
        ylabel="价格（美分 / 磅）",
        panel_title="(a) 巴西（出口国）",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
        x_tick_labels={i: "" for i in range(1, 10)},
        y_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
        y_tick_labels={i: "" for i in range(1, 10)},
        grid=False,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-38.0,
        xlabel_offset_y=36.0,
    )

    # Brazil no-trade equilibrium at (4.2, 3.8): S slope = +1.0, D slope = -0.92
    e_br = (4.2, 3.8)
    s_br = lambda x: e_br[1] + 1.0 * (x - e_br[0])
    d_br = lambda x: e_br[1] - 0.92 * (x - e_br[0])

    qd_br = e_br[0] - (y_free - e_br[1]) / 0.92  # ~2.46
    qs_br = e_br[0] + (y_free - e_br[1]) / 1.0   # 5.80

    # Shaded Gains from Trade triangle
    ax1.shade_polygon(
        [(qd_br, y_free), (qs_br, y_free), e_br],
        color=S.DEMAND_BLUE, opacity=0.32,
        stroke=S.DEMAND_BLUE, stroke_width=1.2,
    )

    # Horizontal dashed lines: no-trade price & free-trade price
    ax1.drop_lines(e_br[0], e_br[1], to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax1.drop_lines(qs_br, y_free, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    # Curves
    ax1.plot_function(
        s_br, 1.2, 7.2, n=40,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="国内供给", label_at="end", label_offset=(8.0, -4.0), label_size=12.5,
    )
    ax1.plot_function(
        d_br, 1.2, 7.9, n=40,
        color=S.DEMAND_BLUE, width=2.8,
        label="国内需求", label_at="end", label_offset=(8.0, 2.0), label_size=12.5,
    )

    # Annotations
    ax1.text(2.1, 4.15, "无贸易价格", font_size=11.5, color=S.TEXT_MUTED, weight="600", anchor="middle")
    ax1.text(4.1, 5.85, "自由贸易价格", font_size=11.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle")
    ax1.shift_arrow(6.7, 4.65, 4.55, 4.65, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.6)
    ax1.text(6.9, 4.65, "贸易收益", font_size=12.0, color=S.DEMAND_BLUE, weight="700", anchor="start")

    ax1.point(*e_br, color=S.PRIMARY_NAVY, radius=4.8)
    ax1.point(qs_br, y_free, color=S.DEMAND_BLUE, radius=4.8)

    # --- Panel (b): The United States (Importer) ---
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.2),
        xlabel="食糖数量（吨）",
        ylabel="价格（美分 / 磅）",
        panel_title="(b) 美国（进口国）",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
        x_tick_labels={i: "" for i in range(1, 10)},
        y_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
        y_tick_labels={i: "" for i in range(1, 10)},
        grid=False,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-38.0,
        xlabel_offset_y=36.0,
    )

    # Cross-panel connecting dashed line at y_free
    c.add(
        "guides",
        f'<line x1="{ax1.tx(qs_br):.1f}" y1="{ax1.ty(y_free):.1f}" x2="{ax2.tx(0.0):.1f}" y2="{ax2.ty(y_free):.1f}" '
        f'stroke="{S.ACCENT_PURPLE}" stroke-width="1.35" stroke-dasharray="4,5"/>',
    )

    # U.S. no-trade equilibrium at (4.2, 7.0)
    e_us = (4.2, 7.0)
    s_us = lambda x: e_us[1] + 1.0 * (x - e_us[0])
    d_us = lambda x: e_us[1] - 0.92 * (x - e_us[0])

    qs_us = e_us[0] - (e_us[1] - y_free) / 1.0   # 2.60
    qd_us = e_us[0] + (e_us[1] - y_free) / 0.92  # ~5.94

    # Shaded Gains from Trade triangle
    ax2.shade_polygon(
        [(qs_us, y_free), (qd_us, y_free), e_us],
        color=S.DEMAND_BLUE, opacity=0.32,
        stroke=S.DEMAND_BLUE, stroke_width=1.2,
    )

    # Horizontal & vertical dashed guides
    ax2.drop_lines(e_us[0], e_us[1], to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax2.drop_lines(qd_us, y_free, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    # Curves
    ax2.plot_function(
        s_us, 1.2, 7.2, n=40,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="国内供给", label_at="end", label_offset=(8.0, -4.0), label_size=12.5,
    )
    ax2.plot_function(
        d_us, 1.2, 8.0, n=40,
        color=S.DEMAND_BLUE, width=2.8,
        label="国内需求", label_at="end", label_offset=(8.0, 2.0), label_size=12.5,
    )

    # Annotations
    ax2.text(2.05, 7.38, "无贸易价格", font_size=11.5, color=S.TEXT_MUTED, weight="600", anchor="middle")
    ax2.text(1.45, 5.95, "自由贸易\n价格", font_size=11.0, color=S.PRIMARY_NAVY, weight="700", anchor="middle")
    ax2.shift_arrow(6.8, 6.1, 4.55, 6.1, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.6)
    ax2.text(7.0, 6.1, "贸易收益", font_size=12.0, color=S.DEMAND_BLUE, weight="700", anchor="start")

    ax2.point(*e_us, color=S.PRIMARY_NAVY, radius=4.8)
    ax2.point(qd_us, y_free, color=S.DEMAND_BLUE, radius=4.8)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C34_003.svg")


# =============================================================================
# 3. Figure 34.4: U.S. Sugar Supply and Demand (CNX_Econ3e_C34_002)
# =============================================================================

def gen_fig_34_4_us_sugar_supply_demand() -> Path:
    c = S.EconCanvas(
        width=800,
        height=540,
        title="美国食糖供给与需求（无贸易与自由贸易对比）",
        subtitle="无贸易时均衡在 *E* 点（*P*_{无贸易}，*Q*）；自由贸易引入进口后供给右移，均衡移至 *A* 点（*P*_{贸易}，*Q*_{d}），国内产量降至 *Q*_{s}",
    )
    ax = c.add_axes(
        106, 106, 594, 346,
        xlim=(0.0, 10.6),
        ylim=(0.0, 10.2),
        xlabel="*Q*",
        ylabel="*P*",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        xlabel_pos="right", ylabel_pos="top",
        label_font_size=14.5,
    )

    # Linear curves matching original geometry:
    # Demand (dashed blue): y = 8.8 - 0.90 * x  (B = (0, 8.8), x-intercept = 9.78)
    # Domestic supply (crimson): y = 1.8 + 0.85 * x  (D = (0, 1.8))
    # Equilibrium E: 8.8 - 0.90 x = 1.8 + 0.85 x => 1.75 x = 7.0 => x = 4.0, y = 5.2
    # Trade price P_trade = 3.8 => C = (2.353, 3.8), A = (5.556, 3.8)
    # Domestic supply + imports: parallel through A -> y = 3.8 + 0.85 * (x - 5.556)
    e_x, e_y = 4.0, 5.2
    p_trade = 3.8
    c_x = (p_trade - 1.8) / 0.85       # ~2.353
    a_x = (8.8 - p_trade) / 0.90       # ~5.556
    s_imp_x0 = a_x - p_trade / 0.85    # ~1.085

    def demand(x: float) -> float:
        return 8.8 - 0.90 * x

    def s_dom(x: float) -> float:
        return 1.8 + 0.85 * x

    def s_imp(x: float) -> float:
        return p_trade + 0.85 * (x - a_x)

    # Dashed drop lines matching original
    ax.drop_lines(
        e_x, e_y, to_x=True, to_y=True,
        x_label="*Q*", y_label="*P*_{无贸易}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0), font_size=13.0,
    )
    ax.drop_lines(
        a_x, p_trade, to_x=True, to_y=True,
        x_label="*Q*_{d}", y_label="*P*_{贸易}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0), font_size=13.0,
    )
    ax.drop_lines(
        c_x, p_trade, to_x=True, to_y=False,
        x_label="*Q*_{s}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), font_size=13.0,
    )

    # Curves
    ax.plot_function(
        demand, 0.0, 9.78, n=60,
        color=S.DEMAND_BLUE, width=2.6, dash="7,5", clip=False,
    )
    ax.text(2.45, 7.65, "需求", font_size=13.5, color=S.DEMAND_BLUE, weight="700", anchor="start")

    ax.plot_function(
        s_dom, 0.0, 8.2, n=60,
        color=S.SUPPLY_CRIMSON, width=2.9, clip=False,
        label="国内供给", label_at="end", label_offset=(10.0, -2.0), label_size=13.0,
    )
    ax.plot_function(
        s_imp, s_imp_x0, 9.8, n=60,
        color=S.ACCENT_TEAL, width=2.9, clip=False,
        label="国内供给\n+ 进口", label_at="end", label_offset=(10.0, 4.0), label_size=13.0,
    )

    # Key points B, D, C, E, A
    ax.point(0.0, 8.8, label="*B*", offset=(-16.0, 0.0), anchor="end", color=S.DEMAND_BLUE, radius=5.0, font_size=13.5)
    ax.point(0.0, 1.8, label="*D*", offset=(-16.0, 0.0), anchor="end", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=13.5)
    ax.point(c_x, p_trade, label="*C*", offset=(-10.0, -14.0), anchor="end", color=S.SUPPLY_CRIMSON, radius=5.2, font_size=13.5)
    ax.point(e_x, e_y, label="*E*", offset=(2.0, -15.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(a_x, p_trade, label="*A*", offset=(2.0, -15.0), anchor="middle", color=S.ACCENT_TEAL, radius=5.4, font_size=13.5)

    # Import quantity bracket cleanly in whitespace below (Domestic supply + imports)
    ax.bracket_x(c_x, a_x, 0.25, label="进口量（*Q*_{d} − *Q*_{s}）", direction="up", depth_px=7.0, color=S.HIGHLIGHT_AMBER, font_size=11.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C34_002.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_34_2_sugar_trade(),
        gen_fig_34_3_free_trade_gains(),
        gen_fig_34_4_us_sugar_supply_demand(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
