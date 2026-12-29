# -*- coding: utf-8 -*-
"""
Chapter 33 (International Trade)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 4 Chapter 33 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C33_010.svg  (Figure 33.2: Production Possibilities Frontiers — Saudi Arabia & U.S.)
  2. CNX_Econ3e_C33_011.svg  (Figure 33.3: Production Possibilities Frontier in Saudi Arabia — Gains from Trade)
  3. CNX_Econ3e_C33_008.svg  (Figure 33.4: Production Possibility Frontiers — U.S. & Mexico)
  4. CNX_Econ3e_C33_005.svg  (Figure 33.5: Economies of Scale)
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
# 1. Figure 33.2: Production Possibilities Frontiers (CNX_Econ3e_C33_010)
# =============================================================================

def gen_fig_33_2_ppf_saudi_us() -> Path:
    c = S.EconCanvas(
        width=1060,
        height=540,
        title="沙特阿拉伯与美国的生产可能性边界（PPF）",
        subtitle="沙特阿拉伯在石油生产上具有比较优势（a），美国在玉米生产上具有比较优势（b）；边界之外的组合在无贸易时无法实现",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=36,
        margin_top=108, margin_bottom=82,
        h_gap=96,
    )

    # --- Panel (a): Saudi Arabia ---
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(0.0, 31.5),
        ylim=(0.0, 114.0),
        xlabel="玉米（蒲式耳）",
        ylabel="石油（桶）",
        panel_title="(a) 沙特阿拉伯",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[0, 10, 20, 30],
        y_ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-50.0,
        xlabel_offset_y=44.0,
        tick_font_size=11.0,
    )

    ax1.shade_polygon([(0.0, 0.0), (0.0, 100.0), (25.0, 0.0)], color=S.DEMAND_BLUE, opacity=0.09)
    ax1.plot_curve([0.0, 25.0], [100.0, 0.0], color=S.DEMAND_BLUE, width=3.0, clip=False)
    ax1.point(0.0, 100.0, label="*A*", offset=(12.0, -6.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax1.point(10.0, 60.0, label="*C*", offset=(12.0, -6.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)
    ax1.point(25.0, 0.0, label="*B*", offset=(8.0, -14.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)

    # --- Panel (b): The United States ---
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(0.0, 114.0),
        ylim=(0.0, 62.0),
        xlabel="玉米（蒲式耳）",
        ylabel="石油（桶）",
        panel_title="(b) 美国",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110],
        y_ticks=[0, 10, 20, 30, 40, 50, 60],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-46.0,
        xlabel_offset_y=44.0,
        tick_font_size=10.5,
    )

    ax2.shade_polygon([(0.0, 0.0), (0.0, 50.0), (100.0, 0.0)], color=S.ACCENT_TEAL, opacity=0.09)
    ax2.plot_curve([0.0, 100.0], [50.0, 0.0], color=S.ACCENT_TEAL, width=3.0, clip=False)
    ax2.point(0.0, 50.0, label="*A'*", offset=(12.0, -6.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax2.point(60.0, 20.0, label="*C'*", offset=(12.0, -8.0), anchor="start", color=S.ACCENT_TEAL, radius=5.2, font_size=13.5)
    ax2.point(100.0, 0.0, label="*B'*", offset=(6.0, -15.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C33_010.svg")


# =============================================================================
# 2. Figure 33.3: Production Possibilities Frontier in Saudi Arabia (Trade Gain)
# (CNX_Econ3e_C33_011)
# =============================================================================

def gen_fig_33_3_saudi_ppf_trade() -> Path:
    c = S.EconCanvas(
        width=800,
        height=550,
        title="沙特阿拉伯的生产可能性边界与贸易收益",
        subtitle="从 *C* 点（10 蒲式耳玉米，60 桶石油）出发，出口 20 桶石油换取 20 蒲式耳玉米，消费点可突破国内 PPF 抵达 *D* 点（30, 40）",
    )
    ax = c.add_axes(
        98, 94, 646, 366,
        xlim=(0.0, 41.5),
        ylim=(0.0, 114.0),
        xlabel="玉米（蒲式耳）",
        ylabel="石油（桶）",
    )
    ax.draw_axes(
        x_ticks=[0, 10, 20, 30, 40],
        y_ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=44.0,
        tick_font_size=11.0,
    )

    ax.shade_polygon([(0.0, 0.0), (0.0, 100.0), (25.0, 0.0)], color=S.DEMAND_BLUE, opacity=0.09)
    ax.plot_curve([0.0, 25.0], [100.0, 0.0], color=S.DEMAND_BLUE, width=3.0, clip=False)

    # Dashed L-path from C(10, 60) -> (10, 40) -> D(30, 40)
    ax.plot_curve([10.0, 10.0, 30.0], [60.0, 40.0, 40.0], color=S.ACCENT_PURPLE, width=1.9, dash="6,4")

    # Subtle directional annotations on the trade legs
    ax.text(9.2, 50.0, "出口 20 桶石油", font_size=11.5, color=S.ACCENT_PURPLE, weight="600", anchor="end")
    ax.text(21.5, 44.5, "进口 20 蒲式耳玉米", font_size=11.5, color=S.ACCENT_PURPLE, weight="600", anchor="middle")

    ax.point(0.0, 100.0, label="*A*", offset=(12.0, -6.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(10.0, 60.0, label="*C*", offset=(12.0, -6.0), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)
    ax.point(25.0, 0.0, label="*B*", offset=(10.0, -14.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(30.0, 40.0, label="*D*（贸易后）", offset=(0.0, -16.0), anchor="middle", color=S.HIGHLIGHT_AMBER, radius=5.6, font_size=13.0)

    c.add_legend(
        526, 106,
        items=[
            {"label": "国内生产可能性边界（PPF）", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "*C* → *D*：专业化贸易路径", "kind": "dashed", "color": S.ACCENT_PURPLE},
            {"label": "*D*：超越 PPF 的消费组合", "kind": "dot", "color": S.HIGHLIGHT_AMBER},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C33_011.svg")


# =============================================================================
# 3. Figure 33.4: Production Possibility Frontiers — U.S. & Mexico
# (CNX_Econ3e_C33_008)
# =============================================================================

def gen_fig_33_4_ppf_us_mexico() -> Path:
    c = S.EconCanvas(
        width=1060,
        height=540,
        title="生产可能性边界：美国与墨西哥（各 40 名工人）",
        subtitle="即使美国在两种产品上均具绝对优势，两国按比较优势分工并贸易后，仍能同时从 *A* 点跃升至边界外的 *B* 点",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=94, margin_right=36,
        margin_top=108, margin_bottom=82,
        h_gap=104,
    )

    # --- Panel (a): U.S. PPF (40 workers) ---
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(0.0, 50000.0),
        ylim=(0.0, 12500.0),
        xlabel="冰箱（台）",
        ylabel="鞋（双）",
        panel_title="(a) 美国 PPF（40 名工人）",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[0, 10000, 20000, 30000, 40000, 50000],
        x_tick_labels={0: "0", 10000: "", 20000: "20,000", 30000: "", 40000: "40,000", 50000: ""},
        y_ticks=[0, 2000, 4000, 6000, 8000, 10000, 12000],
        y_fmt=lambda v: f"{int(v):,}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=44.0,
        tick_font_size=11.0,
    )

    ax1.shade_polygon([(0.0, 0.0), (0.0, 10000.0), (40000.0, 0.0)], color=S.DEMAND_BLUE, opacity=0.09)
    ax1.plot_curve([0.0, 40000.0], [10000.0, 0.0], color=S.DEMAND_BLUE, width=3.0, clip=False)
    for (px, py) in [(0.0, 10000.0), (10000.0, 7500.0), (30000.0, 2500.0), (40000.0, 0.0)]:
        ax1.point(px, py, color=S.DEMAND_BLUE, radius=4.4)
    ax1.point(20000.0, 5000.0, label="*A*", offset=(-4.0, -15.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax1.point(23500.0, 5400.0, label="*B*", offset=(10.0, -10.0), anchor="start", color=S.HIGHLIGHT_AMBER, radius=5.4, font_size=13.5)

    # --- Panel (b): Mexico PPF (40 workers) ---
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(0.0, 50000.0),
        ylim=(0.0, 12500.0),
        xlabel="冰箱（台）",
        ylabel="鞋（双）",
        panel_title="(b) 墨西哥 PPF（40 名工人）",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[0, 10000, 20000, 30000, 40000, 50000],
        x_tick_labels={0: "0", 10000: "10,000", 20000: "", 30000: "30,000", 40000: "", 50000: "50,000"},
        y_ticks=[0, 2000, 4000, 6000, 8000, 10000, 12000],
        y_fmt=lambda v: f"{int(v):,}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=44.0,
        tick_font_size=11.0,
    )

    ax2.shade_polygon([(0.0, 0.0), (0.0, 8000.0), (10000.0, 0.0)], color=S.ACCENT_TEAL, opacity=0.11)
    ax2.plot_curve([0.0, 10000.0], [8000.0, 0.0], color=S.ACCENT_TEAL, width=3.0, clip=False)
    for (px, py) in [(0.0, 8000.0), (2500.0, 6000.0), (7500.0, 2000.0), (10000.0, 0.0)]:
        ax2.point(px, py, color=S.ACCENT_TEAL, radius=4.4)
    ax2.point(5000.0, 4000.0, label="*A*", offset=(-12.0, 6.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax2.point(6500.0, 4400.0, label="*B*", offset=(10.0, -10.0), anchor="start", color=S.HIGHLIGHT_AMBER, radius=5.4, font_size=13.5)

    c.add_legend(
        812, 120,
        items=[
            {"label": "*A*：贸易前生产/消费点", "kind": "dot", "color": S.PRIMARY_NAVY},
            {"label": "*B*：贸易后消费点", "kind": "dot", "color": S.HIGHLIGHT_AMBER},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C33_008.svg")


# =============================================================================
# 4. Figure 33.5: Economies of Scale (CNX_Econ3e_C33_005)
# =============================================================================

def gen_fig_33_5_economies_of_scale() -> Path:
    c = S.EconCanvas(
        width=800,
        height=540,
        title="规模经济（烤面包机工厂平均生产成本）",
        subtitle="工厂规模从 *S* 扩至 *M*、*L* 时，平均成本由 30 美元降至 10 美元（规模经济）；产量超过 150 后（*L* → *V*）平均成本保持不变",
    )
    ax = c.add_axes(
        98, 92, 646, 360,
        xlim=(0.0, 255.0),
        ylim=(0.0, 36.5),
        xlabel="产量",
        ylabel="平均生产成本（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 30, 50, 100, 150, 200, 250],
        y_ticks=[0, 5, 10, 15, 20, 25, 30, 35],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=44.0,
    )

    # Exact C1-smooth economies-of-scale curve through S=(30,30), M=(50,20), L=(150,10), V=(200,10)
    p_exp = math.log(0.5) / math.log(5.0 / 6.0)

    def avg_cost(x: float) -> float:
        if x >= 150.0:
            return 10.0
        return 10.0 + 20.0 * (((150.0 - x) / 120.0) ** p_exp)

    # Drop lines
    ax.drop_lines(30.0, 30.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(50.0, 20.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(150.0, 10.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(200.0, 10.0, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    # Curve (declining economies of scale + flat constant returns)
    ax.plot_function(avg_cost, 30.0, 150.0, n=120, color=S.DEMAND_BLUE, width=3.1)
    ax.plot_curve([150.0, 200.0], [10.0, 10.0], color=S.ACCENT_TEAL, width=3.1)

    # Plant points
    ax.point(30.0, 30.0, label="*S*", offset=(0.0, -15.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)
    ax.point(50.0, 20.0, label="*M*", offset=(14.0, -8.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)
    ax.point(150.0, 10.0, label="*L*", offset=(0.0, -16.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)
    ax.point(200.0, 10.0, label="*V*", offset=(0.0, -16.0), anchor="middle", color=S.ACCENT_TEAL, radius=5.4, font_size=14.0)

    # Subtle explanatory brackets in open lower space
    ax.bracket_x(30.0, 150.0, 5.2, label="规模经济区域", direction="down", depth_px=8.0, color=S.DEMAND_BLUE, font_size=11.5)
    ax.bracket_x(150.0, 200.0, 5.2, label="规模经济结束", direction="down", depth_px=8.0, color=S.ACCENT_TEAL, font_size=11.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C33_005.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_33_2_ppf_saudi_us(),
        gen_fig_33_3_saudi_ppf_trade(),
        gen_fig_33_4_ppf_us_mexico(),
        gen_fig_33_5_economies_of_scale(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
