# -*- coding: utf-8 -*-
"""
Chapter 29 (Exchange Rates and International Capital Flows)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 5 Chapter 29 theoretical diagrams under media_zh/:
  1. CNX_Econv1-2_C29_05.svg  (Figure 29.5: Demand and Supply for the U.S. Dollar and Mexican Peso Exchange Rate)
  2. CNX_Econv1-2_C29_06.svg  (Figure 29.6: Exchange Rate Market for Mexican Peso Reacts to Expectations)
  3. CNX_Econv1-2_C29_07.svg  (Figure 29.7: Exchange Rate Market for U.S. Dollars Reacts to Higher Interest Rates)
  4. CNX_Econ3e_C29_010.svg   (Figure 29.8: Exchange Rate Markets React to Higher Inflation)
  5. CNX_Econ3e_C29_024.svg   (Figure 29.12: Pegging an Exchange Rate)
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
# 1. Figure 29.5: Demand and Supply for the U.S. Dollar and Mexican Peso
# (CNX_Econv1-2_C29_05)
# =============================================================================

def gen_fig_29_5_dollar_peso_fx() -> Path:
    c = S.EconCanvas(
        width=1040,
        height=540,
        title="美元与墨西哥比索汇率的需求与供给",
        subtitle="两种货币的外汇市场互为镜像：均衡汇率 10 比索/美元（a）等价于 0.10 美元/比索（b），交易量互为 85 亿美元与 850 亿比索",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=84, margin_right=36,
        margin_top=108, margin_bottom=86,
        h_gap=96,
    )

    # --- Panel (a): U.S. Dollar Exchange Rate (Pesos per Dollar) ---
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(5.0, 11.2),
        ylim=(7.0, 13.0),
        xlabel="美元兑换比索的交易量（十亿美元）",
        ylabel="汇率（墨西哥比索 / 美元）",
        panel_title="(a) 美元汇率",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[5, 6, 7, 8, 9],
        y_ticks=[7, 8, 9, 10, 11, 12],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-50.0,
        xlabel_offset_y=46.0,
    )

    # Curves passing cleanly through E = (8.5, 10.0)
    def s_a(x: float) -> float:
        return 8.0 + 2.0 * math.exp(0.55 * (x - 8.5))

    def d_a(x: float) -> float:
        return 8.6 + 1.4 * math.exp(-0.72 * (x - 8.5))

    ax1.drop_lines(8.5, 10.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    ax1.plot_function(
        s_a, 6.2, 10.15, n=100,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*", label_at="end", label_offset=(10.0, 2.0), label_size=14.0,
    )
    ax1.plot_function(
        d_a, 6.9, 10.5, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*", label_at="end", label_offset=(10.0, 2.0), label_size=14.0,
    )
    ax1.point(8.5, 10.0, label="*E*", offset=(12.0, -2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)

    # --- Panel (b): Mexican Peso Exchange Rate (Dollars per Peso) ---
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(50.0, 108.0),
        ylim=(0.0, 0.295),
        xlabel="比索兑换美元的交易量（十亿比索）",
        ylabel="汇率（美元 / 墨西哥比索）",
        panel_title="(b) 墨西哥比索汇率",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[50, 60, 70, 80, 90],
        y_ticks=[0.0, 0.05, 0.10, 0.15, 0.20, 0.25],
        y_fmt=lambda v: "0" if abs(v) < 1e-9 else f"{v:.2f}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-54.0,
        xlabel_offset_y=46.0,
    )

    # Curves passing cleanly through E = (85, 0.10)
    def s_b(x: float) -> float:
        return 0.055 + 0.045 * math.exp(0.052 * (x - 85.0))

    def d_b(x: float) -> float:
        return 0.058 + 0.042 * math.exp(-0.055 * (x - 85.0))

    ax2.drop_lines(85.0, 0.10, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    ax2.plot_function(
        s_b, 53.0, 104.5, n=100,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*", label_at="end", label_offset=(8.0, -4.0), label_size=14.0,
    )
    ax2.plot_function(
        d_b, 62.0, 103.5, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*", label_at="end", label_offset=(8.0, 2.0), label_size=14.0,
    )
    ax2.point(85.0, 0.10, label="*E*", offset=(0.0, -14.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econv1-2_C29_05.svg")


# =============================================================================
# 2. Figure 29.6: Exchange Rate Market for Mexican Peso Reacts to Expectations
# (CNX_Econv1-2_C29_06)
# =============================================================================

def gen_fig_29_6_peso_expectations() -> Path:
    c = S.EconCanvas(
        width=820,
        height=560,
        title="墨西哥比索外汇市场对未来汇率预期的反应",
        subtitle="预期升值使需求右移、供给左移（路径 ①：*E*_{0} → *E*_{1}）；预期贬值则反向移动（路径 ②：*E*_{1} → *E*_{2}）",
    )
    ax = c.add_axes(
        104, 92, 652, 376,
        xlim=(0.5, 3.35),
        ylim=(0.4, 1.95),
        xlabel="比索兑换美元的交易量（十亿比索）",
        ylabel="汇率（美元 / 墨西哥比索）",
    )
    ax.draw_axes(
        x_ticks=[0.5, 1.0, 1.5, 2.0, 2.5],
        y_ticks=[0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8],
        x_fmt=lambda v: f"{v:.1f}",
        y_fmt=lambda v: f"{v:.1f}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )

    # Smooth convex curves centered at x = 2.0 with equilibria E0=(2.0, 1.2), E1=(2.0, 1.4), E2=(2.0, 0.8)
    def s0(x: float) -> float:
        return 0.90 + 0.30 * math.exp(0.95 * (x - 2.0))

    def s1(x: float) -> float:
        return 1.10 + 0.30 * math.exp(0.95 * (x - 2.0))

    def s2(x: float) -> float:
        return 0.50 + 0.30 * math.exp(0.95 * (x - 2.0))

    def d0(x: float) -> float:
        return 0.82 + 0.38 * math.exp(-1.15 * (x - 2.0))

    def d1(x: float) -> float:
        return 1.02 + 0.38 * math.exp(-1.15 * (x - 2.0))

    def d2(x: float) -> float:
        return 0.58 + 0.22 * math.exp(-1.55 * (x - 2.0))

    # Drop lines for E1 (2.0, 1.4), E0 (2.0, 1.2), E2 (2.0, 0.8)
    ax.drop_lines(2.0, 1.4, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(2.0, 1.2, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(2.0, 0.8, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    # Supply curves
    ax.plot_function(
        s0, 0.98, 2.86, n=90,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.5,
        label="*S*_{0}", label_at="end", label_offset=(8.0, 2.0),
        label_size=13.5, label_color=S.SUPPLY_CRIMSON,
    )
    ax.plot_function(
        s1, 0.88, 2.78, n=90,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*_{1}", label_at="end", label_offset=(8.0, 0.0), label_size=13.5,
    )
    ax.plot_function(
        s2, 1.00, 2.74, n=90,
        color=S.ACCENT_TEAL, width=2.7,
        label="*S*_{2}", label_at="end", label_offset=(6.0, -10.0), label_size=13.5,
    )

    # Demand curves
    ax.plot_function(
        d0, 1.34, 2.95, n=90,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*D*_{0}", label_at="end", label_offset=(8.0, 2.0),
        label_size=13.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        d1, 1.50, 3.06, n=90,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(8.0, 6.0), label_size=13.5,
    )
    ax.plot_function(
        d2, 1.08, 2.60, n=90,
        color=S.ACCENT_PURPLE, width=2.7,
        label="*D*_{2}", label_at="end", label_offset=(8.0, 2.0), label_size=13.5,
    )

    # Shift arrows matching original labels 1 (appreciation) and 2 (depreciation)
    # Demand shift 1: D0 -> D1 (right/up)
    ax.shift_arrow(
        1.48, 1.66, 1.66, 1.72,
        color=S.DEMAND_BLUE, arrow_key="blue", width=1.9,
        label="①", label_offset=(-2.0, -14.0), font_size=12.5,
    )
    # Demand shift 2: D1 -> D2 (left/down)
    ax.shift_arrow(
        1.60, 1.57, 1.18, 1.44,
        color=S.ACCENT_PURPLE, arrow_key="purple", width=2.0,
        label="②", label_offset=(-4.0, -13.0), font_size=12.5,
    )
    # Supply shift 1: S0 -> S1 (left/up)
    ax.shift_arrow(
        2.68, 1.48, 2.54, 1.60,
        color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=1.9,
        label="①", label_offset=(12.0, 0.0), font_size=12.5,
    )
    # Supply shift 2: S1 -> S2 (right/down)
    ax.shift_arrow(
        2.44, 1.52, 2.74, 1.15,
        color=S.ACCENT_TEAL, arrow_key="teal", width=2.0,
        label="②", label_offset=(12.0, -2.0), font_size=12.5,
    )

    # Equilibrium points
    ax.point(2.0, 1.4, label="*E*_{1}", offset=(11.0, -12.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)
    ax.point(2.0, 1.2, label="*E*_{0}", offset=(12.0, 4.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.0)
    ax.point(2.0, 0.8, label="*E*_{2}", offset=(12.0, 10.0), anchor="start", color=S.ACCENT_PURPLE, radius=5.2, font_size=13.0)

    c.add_legend(
        118, 392,
        items=[
            {"label": "① 预期升值：*D*_{0}→*D*_{1}, *S*_{0}→*S*_{1}", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "② 预期贬值：*D*_{1}→*D*_{2}, *S*_{1}→*S*_{2}", "kind": "line", "color": S.ACCENT_PURPLE},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econv1-2_C29_06.svg")


# =============================================================================
# 3. Figure 29.7: Exchange Rate Market for U.S. Dollars Reacts to Higher Interest Rates
# (CNX_Econv1-2_C29_07)
# =============================================================================

def gen_fig_29_7_dollar_higher_interest() -> Path:
    c = S.EconCanvas(
        width=780,
        height=540,
        title="美元外汇市场对较高利率的反应",
        subtitle="美国利率上升提高美元资产预期收益率，使美元需求右移（*D*_{0} → *D*_{1}）、供给左移（*S*_{0} → *S*_{1}），美元由 8 升值至 9 比索/美元",
    )
    ax = c.add_axes(
        104, 94, 616, 356,
        xlim=(6.5, 9.95),
        ylim=(5.0, 11.4),
        xlabel="美元交易量（十亿美元）",
        ylabel="汇率（墨西哥比索 / 美元）",
    )
    ax.draw_axes(
        x_ticks=[6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5],
        y_ticks=[5, 6, 7, 8, 9, 10],
        x_fmt=lambda v: f"{v:.1f}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-54.0,
        xlabel_offset_y=44.0,
    )

    # Curves intersecting at E0 = (8.5, 8.0) and E1 = (8.5, 9.0)
    def s0(x: float) -> float:
        return 6.2 + 1.8 * math.exp(1.05 * (x - 8.5))

    def s1(x: float) -> float:
        return 7.0 + 2.0 * math.exp(1.12 * (x - 8.5))

    def d0(x: float) -> float:
        return 6.3 + 1.7 * math.exp(-0.92 * (x - 8.5))

    def d1(x: float) -> float:
        return 7.1 + 1.9 * math.exp(-0.92 * (x - 8.5))

    # Drop lines for E1 (8.5, 9.0) and E0 (8.5, 8.0)
    ax.drop_lines(8.5, 9.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)
    ax.drop_lines(8.5, 8.0, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)

    # Supply curves
    ax.plot_function(
        s0, 7.25, 9.42, n=90,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*S*_{0}", label_at="end", label_offset=(10.0, 4.0),
        label_size=14.0, label_color=S.SUPPLY_CRIMSON,
    )
    ax.plot_function(
        s1, 7.05, 9.18, n=90,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*_{1}", label_at="end", label_offset=(-12.0, -8.0),
        label_anchor="end", label_size=14.0,
    )

    # Demand curves
    ax.plot_function(
        d0, 7.35, 9.48, n=90,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(6.0, 10.0),
        label_size=14.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        d1, 7.62, 9.72, n=90,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(8.0, -2.0),
        label_anchor="start", label_size=14.0,
    )

    # Shift arrows matching original
    ax.shift_arrow(9.20, 9.95, 8.84, 9.95, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.1)
    ax.shift_arrow(8.92, 7.75, 9.32, 7.75, color=S.DEMAND_BLUE, arrow_key="blue", width=2.1)

    ax.point(8.5, 8.0, label="*E*_{0}", offset=(12.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(8.5, 9.0, label="*E*_{1}", offset=(12.0, -2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)

    c.add_legend(
        118, 376,
        items=[
            {"label": "*D*_{0} → *D*_{1}：美元需求增加", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "*S*_{0} → *S*_{1}：美元供给减少", "kind": "line", "color": S.SUPPLY_CRIMSON},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econv1-2_C29_07.svg")


# =============================================================================
# 4. Figure 29.8: Exchange Rate Markets React to Higher Inflation
# (CNX_Econ3e_C29_010)
# =============================================================================

def gen_fig_29_8_higher_inflation_fx() -> Path:
    c = S.EconCanvas(
        width=800,
        height=550,
        title="外汇市场对较高通货膨胀的反应",
        subtitle="墨西哥高通胀削弱比索购买力，使比索需求左移（*D*_{0} → *D*_{1}）、供给右移（*S*_{0} → *S*_{1}），汇率由 2.50 贬值至 0.50 美元/比索",
    )
    ax = c.add_axes(
        104, 94, 636, 366,
        xlim=(0.0, 92.0),
        ylim=(0.0, 4.0),
        xlabel="外汇市场比索交易量",
        ylabel="比索汇率（美元 / 墨西哥比索）",
    )
    ax.draw_axes(
        x_ticks=[10, 20, 30, 40, 50, 60, 70, 80],
        y_ticks=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5],
        y_fmt=lambda v: f"{v:g}",
        grid=True,
        origin_label="0",
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )

    # Parallel straight supply lines through E0=(40, 2.5) and E1=(40, 0.5)
    slope_s = 0.052

    def s0(x: float) -> float:
        return 2.5 + slope_s * (x - 40.0)

    def s1(x: float) -> float:
        return 0.5 + slope_s * (x - 40.0)

    # Convex downward demand curves through E0=(40, 2.5) and E1=(40, 0.5)
    # D0 passes cleanly through (36.2, 3.65), (40, 2.50), (78, 0.52)
    def d0(x: float) -> float:
        return 0.02 + 28.0 / (x - 28.71)

    # D1 shifted left and slightly down so it passes through (11.5, 3.25), (40, 0.50), (54, 0.16)
    def d1(x: float) -> float:
        return -0.25 + 26.25 / (x - 5.0)

    # Dashed guides for E0=(40, 2.5) and E1=(40, 0.5)
    ax.drop_lines(40.0, 2.5, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)
    ax.drop_lines(40.0, 0.5, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)

    # Supply curves
    ax.plot_function(
        s0, 10.5, 62.0, n=60,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*S*_{0}", label_at="end", label_offset=(8.0, -2.0),
        label_size=14.0, label_color=S.SUPPLY_CRIMSON,
    )
    ax.plot_function(
        s1, 34.0, 86.0, n=60,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*_{1}", label_at="end", label_offset=(8.0, -4.0), label_size=14.0,
    )

    # Demand curves
    ax.plot_function(
        d0, 36.4, 78.0, n=120,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(10.0, 0.0),
        label_size=14.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        d1, 12.2, 54.0, n=120,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(10.0, -2.0), label_size=14.0,
    )

    # Shift arrows matching original (leftward D0 -> D1, rightward S0 -> S1)
    ax.shift_arrow(
        37.2, 2.75, 15.5, 2.75,
        color=S.DEMAND_BLUE, arrow_key="blue", width=2.1,
        label="需求减少", label_offset=(0.0, -14.0), font_size=11.5,
    )
    ax.shift_arrow(
        48.5, 2.75, 79.0, 2.75,
        color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.1,
        label="供给增加", label_offset=(6.0, -14.0), font_size=11.5,
    )

    # Equilibrium points
    ax.point(40.0, 2.5, label="*E*_{0}", offset=(12.0, 4.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(40.0, 0.5, label="*E*_{1}", offset=(13.0, -11.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C29_010.svg")


# =============================================================================
# 5. Figure 29.12: Pegging an Exchange Rate (CNX_Econ3e_C29_024)
# =============================================================================

def gen_fig_29_12_pegging_exchange_rate() -> Path:
    c = S.EconCanvas(
        width=1060,
        height=560,
        title="盯住汇率（巴西雷亚尔外汇市场）",
        subtitle="盯住汇率低于均衡水平时导致超额需求（a，*Q*_{d} > *Q*_{s}）；高于均衡水平时导致超额供给（b，*Q*_{s} > *Q*_{d}）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=36,
        margin_top=108, margin_bottom=94,
        h_gap=96,
    )

    # Exact symmetric golden-ratio exponential curves passing through:
    # S: (13, 30), (15, 35), (16, 40)
    # D: (14, 40), (15, 35), (17, 30)
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    k = math.log(phi)
    A = 5.0 / (phi - 1.0)
    y0 = 35.0 - A

    def supply(x: float) -> float:
        return y0 + A * math.exp(k * (x - 15.0))

    def demand(x: float) -> float:
        return y0 + A * math.exp(k * (15.0 - x))

    # --- Panel (a): Pegging below equilibrium (30 cents/Real) ---
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(9.0, 19.6),
        ylim=(20.0, 48.0),
        xlabel="雷亚尔兑换美元的交易量（十亿雷亚尔）",
        ylabel="汇率（美分 / 雷亚尔）",
        panel_title="(a) 盯住汇率低于均衡水平",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[9, 11, 13, 15, 17],
        y_ticks=[20, 25, 30, 35, 40],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-48.0,
        xlabel_offset_y=56.0,
    )

    # Horizontal peg line at y = 30
    ax1.plot_hline(
        30.0, 9.0, 19.4,
        color=S.HIGHLIGHT_AMBER, width=2.2,
        label="盯住汇率", label_at="start", label_offset=(6.0, -11.0),
        label_anchor="start", label_size=11.5,
    )

    # Dashed guides
    ax1.drop_lines(15.0, 35.0, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax1.drop_lines(13.0, 30.0, to_x=True, to_y=False, x_label="*Q*_{s}", x_label_offset=(0.0, 34.0), color=S.ACCENT_PURPLE, label_color=S.SUPPLY_CRIMSON, dash="5,4", width=1.45, font_size=12.5)
    ax1.drop_lines(17.0, 30.0, to_x=True, to_y=False, x_label="*Q*_{d}", x_label_offset=(0.0, 34.0), color=S.ACCENT_PURPLE, label_color=S.DEMAND_BLUE, dash="5,4", width=1.45, font_size=12.5)

    # Curves
    ax1.plot_function(
        supply, 10.6, 16.45, n=100,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*", label_at="end", label_offset=(8.0, -2.0), label_size=14.0,
    )
    ax1.plot_function(
        demand, 13.55, 19.1, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*", label_at="end", label_offset=(0.0, 14.0), label_anchor="middle", label_size=14.0,
    )

    # Excess demand bracket
    ax1.bracket_x(
        13.0, 17.0, 29.4,
        label="超额需求（短缺）",
        direction="down", depth_px=10.0,
        color=S.HIGHLIGHT_AMBER, font_size=11.5,
    )

    ax1.point(15.0, 35.0, label="*E*_{0}", offset=(0.0, -16.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax1.point(13.0, 30.0, color=S.SUPPLY_CRIMSON, radius=4.8)
    ax1.point(17.0, 30.0, color=S.DEMAND_BLUE, radius=4.8)

    # --- Panel (b): Pegging above equilibrium (40 cents/Real) ---
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(9.0, 19.6),
        ylim=(20.0, 48.0),
        xlabel="雷亚尔兑换美元的交易量（十亿雷亚尔）",
        ylabel="汇率（美分 / 雷亚尔）",
        panel_title="(b) 盯住汇率高于均衡水平",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[9, 11, 13, 14, 15, 16, 17],
        y_ticks=[20, 25, 30, 35, 40],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-48.0,
        xlabel_offset_y=56.0,
    )

    # Horizontal peg line at y = 40
    ax2.plot_hline(
        40.0, 9.0, 19.4,
        color=S.HIGHLIGHT_AMBER, width=2.2,
        label="盯住汇率", label_at="start", label_offset=(6.0, -11.0),
        label_anchor="start", label_size=11.5,
    )

    # Dashed guides
    ax2.drop_lines(15.0, 35.0, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax2.drop_lines(14.0, 40.0, to_x=True, to_y=False, x_label="*Q*_{d}", x_label_offset=(0.0, 34.0), color=S.ACCENT_PURPLE, label_color=S.DEMAND_BLUE, dash="5,4", width=1.45, font_size=12.5)
    ax2.drop_lines(16.0, 40.0, to_x=True, to_y=False, x_label="*Q*_{s}", x_label_offset=(0.0, 34.0), color=S.ACCENT_PURPLE, label_color=S.SUPPLY_CRIMSON, dash="5,4", width=1.45, font_size=12.5)

    # Curves
    ax2.plot_function(
        supply, 10.6, 16.35, n=100,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*", label_at="end", label_offset=(10.0, 0.0), label_size=14.0,
    )
    ax2.plot_function(
        demand, 13.65, 19.1, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*", label_at="end", label_offset=(0.0, 14.0), label_anchor="middle", label_size=14.0,
    )

    # Excess supply bracket cleanly above y = 40 without touching curves
    ax2.bracket_x(
        14.0, 16.0, 41.2,
        label="超额供给（过剩）",
        direction="up", depth_px=12.0,
        color=S.HIGHLIGHT_AMBER, font_size=11.5,
    )

    ax2.point(15.0, 35.0, label="*E*_{0}", offset=(0.0, -16.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax2.point(14.0, 40.0, color=S.DEMAND_BLUE, radius=4.8)
    ax2.point(16.0, 40.0, color=S.SUPPLY_CRIMSON, radius=4.8)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C29_024.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_29_5_dollar_peso_fx(),
        gen_fig_29_6_peso_expectations(),
        gen_fig_29_7_dollar_higher_interest(),
        gen_fig_29_8_higher_inflation_fx(),
        gen_fig_29_12_pegging_exchange_rate(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
