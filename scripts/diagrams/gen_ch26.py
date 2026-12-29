# -*- coding: utf-8 -*-
"""
Chapter 26 (The Neoclassical Perspective)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 5 Chapter 26 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C26_002.svg  (Figure 26.3: A Vertical AS Curve)
  2. CNX_Econ3e_C26_003.svg  (Figure 26.4: The Rebound to Potential GDP after AD Increases)
  3. CNX_Econ3e_C26_004.svg  (Figure 26.5: A Rebound Back to Potential GDP from Leftward AD Shift)
  4. CNX_Econ_C26_012.svg    (Figure 26.6: From a Long-Run AS Curve to a Long-Run Phillips Curve)
  5. CNX_Econ3e_C26_005.svg  (Figure 26.8: How Aggregate Demand Determines the Price Level in the Long Run)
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
# 1. Figure 26.3: A Vertical AS Curve (CNX_Econ3e_C26_002)
# =============================================================================

def gen_fig_26_3_vertical_as() -> Path:
    c = S.EconCanvas(
        width=780,
        height=510,
        title="垂直的总供给曲线（LRAS）",
        subtitle="新古典模型将长期总供给绘为位于潜在 GDP 处的垂直线，决定长期产出水平；生产率提高将使其右移",
    )
    ax = c.add_axes(
        98, 86, 622, 340,
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.2),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-52.0, xlabel_offset_y=46.0,
    )

    yp = 6.50
    ax.plot_vline(
        yp, y_min=0.0, y_max=9.60,
        color=S.ACCENT_TEAL, width=3.2,
        label="*LRAS*", label_at="end", label_offset=(0.0, -16.0),
        label_anchor="middle", label_size=14.5,
    )
    c.add_text(
        ax.tx(yp), ax.y0 + ax.h + 18.0, "潜在 GDP（*Y*_{p}）",
        font_size=12.5, color=S.ACCENT_TEAL, weight="700", anchor="middle", layer="ui",
    )

    # Subtle explanatory callout in open left area
    ax.callout(
        target_data=(yp - 0.12, 5.40),
        box_data=(3.00, 5.40),
        text="新古典长期观点：\n无论 *AD* 处于何处，\n长期产出均由潜在 GDP 决定",
        bg=S.PALETTE["teal_pale"],
        border=S.ACCENT_TEAL,
        text_color=S.TEXT_DARK,
        arrow_color_key="teal",
        font_size=12.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C26_002.svg")


# =============================================================================
# 2. Figure 26.4: Rebound to Potential GDP after AD Increases
# (CNX_Econ3e_C26_003)
# =============================================================================

def gen_fig_26_4_rebound_ad_increase() -> Path:
    c = S.EconCanvas(
        width=820,
        height=550,
        title="总需求增加后向潜在 GDP 的回弹",
        subtitle="*AD*_{0} 右移至 *AD*_{1} 使产出短期升至 *E*_{1}（550, 125）；工资上涨使 *SRAS*_{0} 左移至 *SRAS*_{1}，最终回到潜在产出 *E*_{2}（500, 130）",
    )
    ax = c.add_axes(
        104, 92, 650, 366,
        xlim=(0, 860),
        ylim=(90, 141),
        xlabel="实际 GDP（十亿美元，不变价）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[0, 100, 200, 300, 400, 500, 600, 700, 800],
        y_ticks=[90, 95, 100, 105, 110, 115, 120, 125, 130, 135],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=46.0,
        tick_font_size=11.0,
    )

    # Exact analytic curves passing through E0(500,120), E1(550,125), E2(500,130)
    k_s = math.log(26.5 / 21.5) / 50.0
    dx_s = math.log(31.5 / 21.5) / k_s
    sras0 = lambda x: 98.5 + 21.5 * math.exp(k_s * (x - 500.0))
    sras1 = lambda x: 98.5 + 21.5 * math.exp(k_s * (x + dx_s - 500.0))

    c_ad = math.log(60.0 / 55.0) / 50.0
    dx_ad = math.log(60.0 / 50.0) / c_ad
    ad1 = lambda x: 70.0 + 60.0 * math.exp(-c_ad * (x - 500.0))
    ad0 = lambda x: 70.0 + 60.0 * math.exp(-c_ad * (x + dx_ad - 500.0))

    assert abs(sras0(500) - 120.0) < 1e-6 and abs(ad0(500) - 120.0) < 1e-6
    assert abs(sras0(550) - 125.0) < 1e-6 and abs(ad1(550) - 125.0) < 1e-6
    assert abs(sras1(500) - 130.0) < 1e-6 and abs(ad1(500) - 130.0) < 1e-6

    # Vertical LRASn at 500
    ax.plot_vline(
        500, y_min=90, y_max=139.0,
        color=S.ACCENT_TEAL, width=2.5,
        label="*LRAS*_{n}", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=13.5,
    )

    # SRAS0 and SRAS1
    ax.plot_function(
        sras0, 95, 595, n=120,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*SRAS*_{0}", label_at="end", label_offset=(10.0, 2.0),
        label_anchor="start", label_size=12.5, label_color=S.SUPPLY_CRIMSON,
    )
    ax.plot_function(
        sras1, 70, 540, n=120,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="*SRAS*_{1}", label_at="end", label_offset=(10.0, 0.0),
        label_anchor="start", label_size=12.5,
    )

    # AD0 and AD1
    ax.plot_function(
        ad0, 365, 745, n=120,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{0}", label_at="end", label_offset=(-4.0, 15.0),
        label_anchor="middle", label_size=12.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, 445, 830, n=120,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="end", label_offset=(6.0, 12.0),
        label_anchor="start", label_size=12.5,
    )

    # Shift arrows matching original Figure 26.4
    ax.shift_arrow(552, 116.5, 622, 116.5, color=S.DEMAND_BLUE, arrow_key="blue", width=2.1)
    ax.shift_arrow(446, 116.5, 348, 116.5, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.1)

    # Equilibria E0, E1, E2
    ax.point(500, 120, label="*E*_{0}", offset=(-14.0, -4.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(550, 125, label="*E*_{1}", offset=(14.0, 2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)
    ax.point(500, 130, label="*E*_{2}", offset=(-14.0, -4.0), anchor="end", color=S.SUPPLY_CRIMSON, radius=5.4, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C26_003.svg")


# =============================================================================
# 3. Figure 26.5: Rebound Back to Potential GDP from Leftward AD Shift
# (CNX_Econ3e_C26_004)
# =============================================================================

def gen_fig_26_5_rebound_ad_decrease() -> Path:
    c = S.EconCanvas(
        width=820,
        height=550,
        title="总需求左移后向潜在 GDP 的回弹",
        subtitle="*AD*_{0} 左移至 *AD*_{1} 使产出短期降至 *E*_{1}（450, 115）；高失业压低工资使 *SRAS*_{0} 右移至 *SRAS*_{1}，长期回归潜在产出 *E*_{2}（500, 110）",
    )
    ax = c.add_axes(
        104, 92, 650, 366,
        xlim=(0, 840),
        ylim=(90, 141),
        xlabel="实际 GDP（十亿美元，不变价）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[0, 100, 200, 300, 400, 500, 600, 700, 800],
        y_ticks=[90, 95, 100, 105, 110, 115, 120, 125, 130, 135],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=46.0,
        tick_font_size=11.0,
    )

    # Exact analytic curves passing through E0(500,120), E1(450,115), E2(500,110)
    k_s = math.log(21.5 / 16.5) / 50.0
    dx_s = math.log(21.5 / 11.5) / k_s
    sras0 = lambda x: 98.5 + 21.5 * math.exp(k_s * (x - 500.0))
    sras1 = lambda x: 98.5 + 21.5 * math.exp(k_s * (x - dx_s - 500.0))

    c_ad = math.log(45.0 / 40.0) / 50.0
    dx_ad = math.log(50.0 / 40.0) / c_ad
    ad1 = lambda x: 70.0 + 40.0 * math.exp(-c_ad * (x - 500.0))
    ad0 = lambda x: 70.0 + 40.0 * math.exp(-c_ad * (x - dx_ad - 500.0))

    assert abs(sras0(500) - 120.0) < 1e-6 and abs(ad0(500) - 120.0) < 1e-6
    assert abs(sras0(450) - 115.0) < 1e-6 and abs(ad1(450) - 115.0) < 1e-6
    assert abs(sras1(500) - 110.0) < 1e-6 and abs(ad1(500) - 110.0) < 1e-6

    # Vertical LRASn at 500
    ax.plot_vline(
        500, y_min=90, y_max=139.0,
        color=S.ACCENT_TEAL, width=2.5,
        label="*LRAS*_{n}", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=13.5,
    )

    # SRAS0 and SRAS1
    ax.plot_function(
        sras0, 175, 575, n=120,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*SRAS*_{0}", label_at="end", label_offset=(10.0, -2.0),
        label_anchor="start", label_size=12.5, label_color=S.SUPPLY_CRIMSON,
    )
    ax.plot_function(
        sras1, 220, 650, n=120,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="*SRAS*_{1}", label_at="end", label_offset=(10.0, 2.0),
        label_anchor="start", label_size=12.5,
    )

    # AD0 and AD1
    ax.plot_function(
        ad0, 375, 745, n=120,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{0}", label_at="end", label_offset=(8.0, 10.0),
        label_anchor="start", label_size=12.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, 295, 675, n=120,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="end", label_offset=(6.0, 12.0),
        label_anchor="start", label_size=12.5,
    )

    # Shift arrows matching original Figure 26.5
    ax.shift_arrow(448, 124.2, 378, 124.2, color=S.DEMAND_BLUE, arrow_key="blue", width=2.1)
    ax.shift_arrow(560, 124.2, 635, 124.2, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.1)

    # Equilibria E0, E1, E2
    ax.point(500, 120, label="*E*_{0}", offset=(14.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(450, 115, label="*E*_{1}", offset=(-14.0, -4.0), anchor="end", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)
    ax.point(500, 110, label="*E*_{2}", offset=(-14.0, 10.0), anchor="end", color=S.SUPPLY_CRIMSON, radius=5.4, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C26_004.svg")


# =============================================================================
# 4. Figure 26.6: From a Long-Run AS Curve to a Long-Run Phillips Curve
# (CNX_Econ_C26_012)
# =============================================================================

def gen_fig_26_6_lras_to_phillips() -> Path:
    c = S.EconCanvas(
        width=1060,
        height=540,
        title="从长期总供给曲线到长期菲利普斯曲线",
        subtitle="垂直的 *LRAS*_{n} 使总需求移动仅改变价格水平而不改变长期产出（a），对应自然失业率 5% 处的垂直长期菲利普斯曲线（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=92, margin_right=36,
        margin_top=106, margin_bottom=78,
        h_gap=96,
    )

    # --- Panel (a): The long-run AS curve ---
    ax1 = c.add_axes(
        *boxes[0], xlim=(0, 820), ylim=(90, 141),
        xlabel="实际 GDP（十亿美元，不变价）",
        ylabel="价格水平（基年 = 100）",
        panel_title="(a) 长期总供给曲线",
        panel_title_offset_y=-26.0,
    )
    ax1.draw_axes(
        x_ticks=[0, 100, 200, 300, 400, 500, 600, 700, 800],
        y_ticks=[90, 95, 100, 105, 110, 115, 120, 125, 130, 135],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-54.0,
        xlabel_offset_y=46.0,
        tick_font_size=10.5,
    )

    # Vertical LRASn at 400
    ax1.plot_vline(
        400, y_min=90, y_max=139.0,
        color=S.ACCENT_TEAL, width=2.5,
        label="*LRAS*_{n}", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=13.0,
    )

    # Three AD curves intersecting LRASn(400) at 110, 115, 120
    def make_ad(p_at_400: float):
        return lambda x: 66.0 + (p_at_400 - 66.0) * math.exp(-0.0028 * (x - 400.0))

    ad0 = make_ad(110.0)
    ad1 = make_ad(115.0)
    ad2 = make_ad(120.0)

    for pv, pl in [(110.0, "*P*_{0}"), (115.0, "*P*_{1}"), (120.0, "*P*_{2}")]:
        ax1.drop_lines(400, pv, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
        ax1.text(48, pv + 1.8, pl, font_size=11.5, color=S.PRIMARY_NAVY, weight="700", anchor="start")

    ax1.plot_function(
        ad0, 260, 625, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.4,
        label="*AD*_{0}", label_at="start", label_offset=(-8.0, 6.0),
        label_anchor="end", label_size=11.5, label_color=S.DEMAND_BLUE,
    )
    ax1.plot_function(
        ad1, 285, 655, n=100,
        color=S.DEMAND_BLUE, width=2.6, opacity=0.85,
        label="*AD*_{1}", label_at="start", label_offset=(-4.0, -10.0),
        label_anchor="end", label_size=11.5,
    )
    ax1.plot_function(
        ad2, 315, 685, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*_{2}", label_at="start", label_offset=(2.0, -14.0),
        label_anchor="middle", label_size=11.5,
    )

    ax1.point(400, 110, label="*E*_{0}", offset=(-12.0, 10.0), anchor="end", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax1.point(400, 115, label="*E*_{1}", offset=(12.0, 4.0), anchor="start", color=S.DEMAND_BLUE, radius=4.8, font_size=12.5)
    ax1.point(400, 120, label="*E*_{2}", offset=(12.0, -4.0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    # --- Panel (b): The vertical Phillips curve ---
    ax2 = c.add_axes(
        *boxes[1], xlim=(0.0, 8.2), ylim=(0.0, 9.2),
        xlabel="失业率（%）",
        ylabel="通货膨胀率（%）",
        panel_title="(b) 垂直的长期菲利普斯曲线",
        panel_title_offset_y=-26.0,
    )
    ax2.draw_axes(
        x_ticks=list(range(0, 9)),
        y_ticks=list(range(0, 10)),
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-48.0,
        xlabel_offset_y=46.0,
        tick_font_size=10.5,
    )

    ax2.plot_vline(
        5.0, y_min=0.0, y_max=8.85,
        color=S.ACCENT_TEAL, width=3.1,
        label="长期菲利普斯曲线", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=12.0,
    )
    ax2.callout(
        target_data=(4.92, 4.50),
        box_data=(2.35, 4.50),
        text="自然失业率 = 5%\n长期不存在通胀与\n失业之间的权衡",
        bg=S.PALETTE["teal_pale"],
        border=S.ACCENT_TEAL,
        text_color=S.TEXT_DARK,
        arrow_color_key="teal",
        font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ_C26_012.svg")


# =============================================================================
# 5. Figure 26.8: How Aggregate Demand Determines the Price Level in the Long Run
# (CNX_Econ3e_C26_005)
# =============================================================================

def gen_fig_26_8_ad_determines_price() -> Path:
    c = S.EconCanvas(
        width=820,
        height=550,
        title="长期中总需求如何决定价格水平",
        subtitle="总需求从 *AD*_{0} 右移至 *AD*_{1} 和 *AD*_{2} 时，实际 GDP 与失业率保持在潜在水平不变，但价格水平从 *E*_{0} 升至 *E*_{1}、*E*_{2}",
    )
    ax = c.add_axes(
        104, 92, 650, 366,
        xlim=(0, 860),
        ylim=(90, 140),
        xlabel="实际 GDP（十亿美元，不变价）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[0, 100, 200, 300, 400, 500, 600, 700, 800],
        y_ticks=[90, 95, 100, 105, 110, 115, 120, 125, 130, 135],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=46.0,
        tick_font_size=11.0,
    )

    yp = 620.0
    ax.plot_vline(
        yp, y_min=90, y_max=138.0,
        color=S.ACCENT_TEAL, width=2.6,
        label="*LRAS*_{n}", label_at="end", label_offset=(0.0, -14.0),
        label_anchor="middle", label_size=13.5,
    )

    # Three AD curves intersecting LRASn(620) at 100, 108, 115
    def make_ad(p_at_yp: float):
        return lambda x: 64.0 + (p_at_yp - 64.0) * math.exp(-0.0026 * (x - yp))

    ad0 = make_ad(100.0)
    ad1 = make_ad(108.0)
    ad2 = make_ad(115.0)

    for pv in (100.0, 108.0, 115.0):
        ax.drop_lines(yp, pv, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    ax.plot_function(
        ad0, 405, 740, n=110,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*AD*_{0}", label_at="start", label_offset=(-8.0, -6.0),
        label_anchor="end", label_size=12.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, 455, 800, n=110,
        color=S.DEMAND_BLUE, width=2.7, opacity=0.85,
        label="*AD*_{1}", label_at="start", label_offset=(-8.0, -8.0),
        label_anchor="end", label_size=12.5,
    )
    ax.plot_function(
        ad2, 505, 845, n=110,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{2}", label_at="start", label_offset=(-6.0, -10.0),
        label_anchor="end", label_size=12.5,
    )

    ax.point(yp, 100.0, label="*E*_{0}", offset=(-14.0, 10.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(yp, 108.0, label="*E*_{1}", offset=(-14.0, 8.0), anchor="end", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)
    ax.point(yp, 115.0, label="*E*_{2}", offset=(-14.0, 10.0), anchor="end", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    # Crisp rightward AD shift arrow + clean self-contained summary card (zero curve-crossing leader)
    ax.shift_arrow(435.0, 122.0, 560.0, 122.0, color=S.DEMAND_BLUE, arrow_key="blue", width=2.0)
    c.add_callout(
        265.0, 182.0,
        "*AD* 持续右移：\n实际 GDP 维持在潜在水平\n价格水平不断攀升（通胀压力）",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        font_size=11.5,
        anchor="center",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C26_005.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_26_3_vertical_as(),
        gen_fig_26_4_rebound_ad_increase(),
        gen_fig_26_5_rebound_ad_decrease(),
        gen_fig_26_6_lras_to_phillips(),
        gen_fig_26_8_ad_determines_price(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
