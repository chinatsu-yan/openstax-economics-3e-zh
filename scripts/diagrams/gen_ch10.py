# -*- coding: utf-8 -*-
"""
Chapter 10 (Monopolistic Competition and Oligopoly) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 4 Chapter 10 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C10_008.svg  (Figure 10.2: Perceived Demand in Different Competitive Settings)
  2. CNX_Econ3e_C10_004.svg  (Figure 10.3: Monopolistic Competitor Profit Maximization)
  3. CNX_Econ3e_C10_009.svg  (Figure 10.4: Monopolistic Competition, Entry, and Exit)
  4. CNX_Econ3e_C10_007.svg  (Figure 10.5: A Kinked Demand Curve)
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
# 1. Figure 10.2: Perceived Demand in 3 Competitive Settings (C10_008)
# =============================================================================

def gen_fig_10_2_perceived_demand_3way() -> Path:
    c = S.EconCanvas(
        width=1020,
        height=440,
        title="不同竞争格局下企业面临的需求曲线",
        subtitle="完全竞争企业面临水平需求曲线（完全弹性），垄断企业面临陡峭的市场需求曲线，垄断竞争企业介于两者之间",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=3,
        margin_left=68, margin_right=28,
        margin_top=100, margin_bottom=68,
        h_gap=74,
    )

    # (a) Perfect competitor
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格（美元）",
        panel_title="(a) 完全竞争企业", panel_title_offset_y=-22.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-38.0, xlabel_offset_y=36.0,
        label_font_size=12.0,
    )
    ax1.plot_hline(5.0, x_min=0.0, x_max=8.6, color=S.DEMAND_BLUE, width=2.9, label="*D*", label_at="end", label_offset=(8, 0), label_size=13.5)

    # (b) Monopoly
    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格（美元）",
        panel_title="(b) 垄断企业", panel_title_offset_y=-22.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-38.0, xlabel_offset_y=36.0,
        label_font_size=12.0,
    )
    ax2.plot_function(
        lambda x: 10.6 - 1.55 * x + 0.068 * (x ** 2),
        1.1, 8.2, color=S.DEMAND_BLUE, width=2.9,
        label="*D*", label_at="end", label_offset=(8, 4), label_size=13.5,
    )

    # (c) Monopolistic competitor (flatter, more elastic downward slope)
    ax3 = c.add_axes(
        *boxes[2], xlim=(0, 10), ylim=(0, 10),
        xlabel="数量", ylabel="价格（美元）",
        panel_title="(c) 垄断竞争企业", panel_title_offset_y=-22.0,
    )
    ax3.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-38.0, xlabel_offset_y=36.0,
        label_font_size=12.0,
    )
    ax3.plot_function(
        lambda x: 7.7 - 0.72 * x + 0.042 * (x ** 2),
        1.0, 8.6, color=S.DEMAND_BLUE, width=2.9,
        label="*D*", label_at="end", label_offset=(8, 2), label_size=13.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C10_008.svg")


# =============================================================================
# 2. Figure 10.3: Monopolistic Competitor Output & Price (C10_004)
# =============================================================================

def gen_fig_10_3_pizza_profit() -> Path:
    c = S.EconCanvas(
        width=820,
        height=510,
        title="垄断竞争企业如何选择利润最大化的产量与价格",
        subtitle="正宗中式披萨店按 MR = MC 选定产量 Q = 40，按需求曲线定价 $16，高于平均成本 $14.50 而获得正利润",
    )
    ax = c.add_axes(
        96, 86, 626, 346,
        xlim=(0, 95),
        ylim=(-10, 36),
        xlabel="数量（*Q*）",
        ylabel="价格 / 成本（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90],
        y_ticks=[-10, -5, 0, 5, 10, 15, 20, 25, 30, 35],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v)}" if v >= 0 else f"−${abs(int(v))}",
        ylabel_pos="left",
        ylabel_offset_x=-56.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    ax.plot_hline(0.0, color=S.PRIMARY_NAVY, width=1.4)

    # Exact Table 10.1 data
    d_pts = [(10, 23), (20, 20), (30, 18), (40, 16), (50, 14), (60, 12), (70, 10), (80, 8)]
    mr_pts = [(20, 17), (30, 14), (40, 10), (50, 6), (60, 2), (70, -2), (80, -6)]
    mc_pts = [(20, 6), (30, 8), (40, 10), (50, 12), (60, 14), (70, 18), (80, 26)]
    ac_pts = [(10, 34), (20, 20), (30, 16), (40, 14.5), (50, 14), (60, 14), (70, 14.57), (80, 16)]

    # Shaded rectangles at Q=40: Total Cost [0,40]x[0,14.5], Total Profit [0,40]x[14.5,16]
    ax.shade_polygon([(0, 0), (40, 0), (40, 14.5), (0, 14.5)], color=S.SUPPLY_CRIMSON, opacity=0.14)
    ax.shade_polygon([(0, 14.5), (40, 14.5), (40, 16.0), (0, 16.0)], color=S.DEMAND_BLUE, opacity=0.28)

    ax.drop_lines(40, 16.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    ax.plot_curve([p[0] for p in d_pts], [p[1] for p in d_pts], color=S.DEMAND_BLUE, width=2.7, label="需求（*D*）", label_at="end", label_offset=(8, 4), label_size=12.5)
    ax.plot_curve([p[0] for p in mr_pts], [p[1] for p in mr_pts], color=S.DEMAND_BLUE_LIGHT, width=2.4, label="边际收益（*MR*）", label_at="end", label_offset=(-24, 16), label_anchor="end", label_size=12.0)
    ax.plot_curve([p[0] for p in mc_pts], [p[1] for p in mc_pts], color=S.ACCENT_TEAL, width=2.7, smooth=True, label="边际成本（*MC*）", label_at="end", label_offset=(-6, -16), label_anchor="middle", label_size=12.5)
    ax.plot_curve([p[0] for p in ac_pts], [p[1] for p in ac_pts], color=S.SUPPLY_CRIMSON, width=2.6, smooth=True, label="平均成本（*AC*）", label_at="end", label_offset=(8, -4), label_size=12.5)

    ax.point(40, 16.0, label="(40，$16)", offset=(10, -14), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=12.5)
    ax.point(40, 10.0, color=S.ACCENT_TEAL, radius=4.6)

    ax.text(20, 7.2, "总成本（$580）", font_size=12.5, color=S.SUPPLY_CRIMSON, weight="700")
    ax.callout(
        (16, 15.25), (34, 29.0),
        "总利润 = ($16 − $14.50) × 40 = $60",
        bg=S.PALETTE["blue_pale"], border=S.DEMAND_BLUE, arrow_color_key="blue", font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C10_004.svg")


# =============================================================================
# 3. Figure 10.4: Monopolistic Competition, Entry & Exit (C10_009)
# =============================================================================

def gen_fig_10_4_entry_exit() -> Path:
    c = S.EconCanvas(
        width=1000,
        height=510,
        title="垄断竞争中的企业进入与退出",
        subtitle="短期盈利吸引新企业进入使需求左移直至零利润；短期亏损促使企业退出使需求右移直至零利润（D₁ 与 AC 相切）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=78, margin_right=42,
        margin_top=104, margin_bottom=72,
        h_gap=96,
    )

    # Exact mathematical tangency model!
    # TC(q) = 4.6*q + 0.62*(q - 5.2)^2  =>  AC(q) = 4.6 + 0.62*(q - 5.2)^2 / q
    # MC(q) = dTC/dq = 4.6 + 1.24*(q - 5.2)  (strictly increasing, intersects AC at exact min q=5.2!)
    def ac_fn(q: float) -> float:
        return 4.6 + 0.62 * ((q - 5.2) ** 2) / q

    def mc_fn(q: float) -> float:
        return 4.6 + 1.24 * (q - 5.2)

    # Exact zero-profit tangency point at q_tan = 2.8:
    # AC(2.8) = 4.6 + 0.62 * 5.76 / 2.8 = 5.8754
    # MC(2.8) = 4.6 + 1.24 * (-2.4) = 1.624
    # Slope m = AC'(2.8) = (MC(2.8) - AC(2.8)) / 2.8 = -1.5184
    q_tan = 2.8
    p_tan = ac_fn(q_tan)
    y_mc_tan = mc_fn(q_tan)
    slope = (y_mc_tan - p_tan) / q_tan  # -1.5184
    a_tan = p_tan - slope * q_tan       # ~10.127

    def d_tan(q: float) -> float:
        return a_tan + slope * q

    def mr_tan(q: float) -> float:
        return a_tan + 2.0 * slope * q

    # Panel (a): Profit induces entry (D0 above D_tan -> shifts LEFT to D1 = D_tan)
    a_high = a_tan + 4.05
    # Solve MR_high(q) = MC(q): a_high + 2*slope*q = 4.6 + 1.24*(q - 5.2)
    q_high = (a_high - (4.6 - 1.24 * 5.2)) / (1.24 - 2.0 * slope)  # ~3.75
    p_high = a_high + slope * q_high
    y_mc_high = mc_fn(q_high)

    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 10.4), ylim=(0, 14.8),
        xlabel="数量", ylabel="价格（美元）",
        panel_title="(a) 盈利吸引进入，趋向零经济利润",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=42.0,
    )

    ax1.drop_lines(q_high, p_high, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.0)
    ax1.drop_lines(q_tan, p_tan, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.0)

    ax1.plot_function(ac_fn, 1.45, 8.6, color=S.DEMAND_BLUE, width=2.5, label="*AC*", label_at="end", label_offset=(0, -14), label_anchor="middle", label_size=12.5)
    ax1.plot_function(mc_fn, 1.9, 7.6, color=S.ACCENT_TEAL, width=2.5, label="*MC*", label_at="end", label_offset=(0, -14), label_anchor="middle", label_size=12.5)

    # D0 & MR0 (original profitable) in lighter crimson; D1 & MR1 (new zero-profit tangent) in deep crimson
    ax1.plot_curve([0.0, -a_high / slope], [a_high, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.3, label="*D*_{0}", label_at="end", label_offset=(4, -14), label_size=12.0)
    ax1.plot_curve([0.0, -a_high / (2 * slope)], [a_high, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.0, dash="6,3", label="*MR*_{0}", label_at="end", label_offset=(12, -12), label_size=11.0)
    ax1.plot_curve([0.0, -a_tan / slope], [a_tan, 0.0], color=S.SUPPLY_CRIMSON, width=2.6, label="*D*_{1}", label_at="end", label_offset=(6, -12), label_size=12.0)
    ax1.plot_curve([0.0, -a_tan / (2 * slope)], [a_tan, 0.0], color=S.SUPPLY_CRIMSON, width=2.2, dash="6,3")
    ax1.text(2.15, 0.65, "*MR*_{1}", font_size=11.0, color=S.SUPPLY_CRIMSON, weight="700", anchor="end")

    ax1.point(q_high, p_high, label="T", offset=(10, -10), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax1.point(q_high, y_mc_high, label="S", offset=(10, 12), anchor="start", color=S.ACCENT_TEAL, radius=4.6, font_size=12.5)
    ax1.point(q_tan, p_tan, label="Y", offset=(-12, -10), anchor="end", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=12.5)
    ax1.point(q_tan, y_mc_tan, label="U", offset=(-10, 12), anchor="end", color=S.ACCENT_TEAL, radius=4.6, font_size=12.5)

    # Leftward shift arrows
    ax1.shift_arrow(6.8, 3.2, 5.0, 3.2, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax1.shift_arrow(3.55, 3.2, 2.35, 3.2, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    # Panel (b): Loss induces exit (D0 below D_tan -> shifts RIGHT to D1 = D_tan!)
    def ac_b(q: float) -> float:
        return 5.4 + 0.65 * ((q - 5.6) ** 2) / q

    def mc_b(q: float) -> float:
        return 5.4 + 1.30 * (q - 5.6)

    qt_b = 3.55
    pt_b = ac_b(qt_b)
    ym_b = mc_b(qt_b)
    sl_b = (ym_b - pt_b) / qt_b
    at_b = pt_b - sl_b * qt_b

    a_low = at_b - 3.65
    q_low = (a_low - (5.4 - 1.30 * 5.6)) / (1.30 - 2.0 * sl_b)  # ~2.55
    p_low = a_low + sl_b * q_low
    y_mc_low = mc_b(q_low)

    ax2 = c.add_axes(
        *boxes[1], xlim=(0, 10.8), ylim=(0, 14.8),
        xlabel="数量", ylabel="价格（美元）",
        panel_title="(b) 亏损促使退出，趋向零经济利润",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=42.0,
    )

    ax2.drop_lines(q_low, p_low, to_x=True, to_y=True, x_label="*Q*_{0}", y_label="*P*_{0}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.0)
    ax2.drop_lines(qt_b, pt_b, to_x=True, to_y=True, x_label="*Q*_{1}", y_label="*P*_{1}", color=S.ACCENT_PURPLE, dash="5,4", font_size=12.0)

    ax2.plot_function(ac_b, 2.0, 9.0, color=S.DEMAND_BLUE, width=2.5, label="*AC*", label_at="end", label_offset=(0, -14), label_anchor="middle", label_size=12.5)
    ax2.plot_function(mc_b, 2.2, 8.2, color=S.ACCENT_TEAL, width=2.5, label="*MC*", label_at="end", label_offset=(0, -14), label_anchor="middle", label_size=12.5)

    ax2.plot_curve([0.0, -a_low / sl_b], [a_low, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.3, label="*D*_{0}", label_at="end", label_offset=(6, -12), label_size=12.0)
    ax2.plot_curve([0.0, -a_low / (2 * sl_b)], [a_low, 0.0], color=S.SUPPLY_CRIMSON_LIGHT, width=2.0, dash="6,3")
    ax2.text(1.70, 0.65, "*MR*_{0}", font_size=11.0, color=S.SUPPLY_CRIMSON_LIGHT, weight="700", anchor="end")
    ax2.plot_curve([0.0, -at_b / sl_b], [at_b, 0.0], color=S.SUPPLY_CRIMSON, width=2.6, label="*D*_{1}", label_at="end", label_offset=(-4, -15), label_anchor="end", label_size=12.0)
    ax2.plot_curve([0.0, -at_b / (2 * sl_b)], [at_b, 0.0], color=S.SUPPLY_CRIMSON, width=2.2, dash="6,3", label="*MR*_{1}", label_at="end", label_offset=(12, -12), label_size=11.0)

    ax2.point(q_low, p_low, label="X", offset=(10, -10), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax2.point(q_low, y_mc_low, label="W", offset=(-10, -11), anchor="end", color=S.ACCENT_TEAL, radius=4.6, font_size=12.5)
    ax2.point(qt_b, pt_b, label="Z", offset=(10, -10), anchor="start", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=12.5)
    ax2.point(qt_b, ym_b, label="Y", offset=(10, 12), anchor="start", color=S.ACCENT_TEAL, radius=4.6, font_size=12.5)

    # Rightward shift arrows
    ax2.shift_arrow(4.7, 3.6, 6.4, 3.6, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax2.shift_arrow(2.1, 3.6, 3.3, 3.6, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C10_009.svg")


# =============================================================================
# 4. Figure 10.5: A Kinked Demand Curve (CNX_Econ3e_C10_007)
# =============================================================================

def gen_fig_10_5_kinked_demand() -> Path:
    c = S.EconCanvas(
        width=740,
        height=500,
        title="弯折需求曲线",
        subtitle="寡头卡特尔成员面对“跟跌不跟涨”的竞争对手，需求曲线在约定产销点 (10,000，$500) 处出现明显弯折",
    )
    ax = c.add_axes(
        96, 86, 580, 336,
        xlim=(0, 20500),
        ylim=(0, 680),
        xlabel="数量",
        ylabel="价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 5000, 10000, 15000, 20000],
        y_ticks=[0, 100, 200, 300, 400, 500, 600],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v)}" if v > 0 else "0",
        ylabel_pos="left",
        ylabel_offset_x=-56.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Exact piecewise linear kinked demand curve:
    # Segment 1 (flat/elastic): (0, 600) -> (5000, 550) -> (10000, 500)
    # Segment 2 (steep/inelastic): (10000, 500) -> (11000, 300) -> (12500, 0)
    ax.plot_curve([0, 10000, 12500], [600, 500, 0], color=S.DEMAND_BLUE, width=3.0)

    ax.drop_lines(10000, 500, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.3)

    ax.point(5000, 550, label="(5,000，$550)", offset=(0, -18), anchor="middle", color=S.DEMAND_BLUE, radius=5.2, font_size=12.5)
    ax.point(10000, 500, label="(10,000，$500)", offset=(14, -12), anchor="start", color=S.HIGHLIGHT_AMBER, radius=5.8, font_size=13.0)
    ax.point(11000, 300, label="(11,000，$300)", offset=(14, -4), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=12.5)

    ax.text(5200, 435, "提价时对手不跟进\n（销量大幅萎缩）", font_size=11.0, color=S.TEXT_MUTED, weight="500")
    ax.text(15800, 175, "降价时对手立刻跟进\n（销量增幅微弱）", font_size=11.0, color=S.TEXT_MUTED, weight="500")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C10_007.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_10_2_perceived_demand_3way(),
        gen_fig_10_3_pizza_profit(),
        gen_fig_10_4_entry_exit(),
        gen_fig_10_5_kinked_demand(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
