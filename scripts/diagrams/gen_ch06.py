# -*- coding: utf-8 -*-
"""
Chapter 06 (Consumer Choices) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 4 Chapter 06 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C06_001.svg  (Figure 6.2: A Choice between Consumption Goods)
  2. CNX_Econ3e_C06_002.svg  (Figure 6.3: How a Change in Income Affects Consumption Choices)
  3. CNX_Econ3e_C06_003.svg  (Figure 6.4: How a Change in Price Affects Consumption Choices)
  4. CNX_Econ3e_C06_004.svg  (Figure 6.5: The Foundations of a Demand Curve: Housing)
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
# 1. Figure 6.2: A Choice between Consumption Goods (CNX_Econ3e_C06_001)
# =============================================================================

def gen_fig_6_2_budget_constraint() -> Path:
    c = S.EconCanvas(
        width=760,
        height=470,
        title="消费品之间的选择",
        subtitle="何塞收入为 $56，每场电影 $7，每件 T 恤 $14，预算约束线展示全部可负担组合",
    )
    ax = c.add_axes(
        92, 86, 608, 306,
        xlim=(0, 5),
        ylim=(0, 9.2),
        xlabel="T 恤（件）",
        ylabel="电影（场）",
    )
    ax.draw_axes(
        x_ticks=[0, 1, 2, 3, 4, 5],
        y_ticks=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        ylabel_pos="left",
        ylabel_offset_x=-46.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    ax.shade_polygon([(0, 0), (0, 8), (4, 0)], color=S.DEMAND_BLUE, opacity=0.07)
    ax.plot_curve([0, 4], [8, 0], color=S.DEMAND_BLUE, width=2.8)

    pts = [
        ("T", 0, 8, (12, -10)),
        ("S", 1, 6, (10, -14)),
        ("R", 2, 4, (10, -14)),
        ("Q", 3, 2, (10, -14)),
        ("P", 4, 0, (10, -14)),
    ]
    for lbl, x, y, off in pts:
        ax.point(x, y, label=lbl, offset=off, anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=13.5)

    c.add_callout(
        688, 134,
        "收入：$56\n电影：$7 / 场\nT 恤：$14 / 件",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        font_size=12.0,
        pad_x=13.0,
        pad_y=8.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C06_001.svg")


# =============================================================================
# 2. Figure 6.3: How a Change in Income Affects Consumption Choices (C06_002)
# =============================================================================

def gen_fig_6_3_income_change() -> Path:
    c = S.EconCanvas(
        width=720,
        height=520,
        title="收入变动如何影响消费选择",
        subtitle="收入翻倍使预算约束向外平移；两种商品均为正常品选 N，若某项为劣等品则选 P 或 Q",
    )
    ax = c.add_axes(
        96, 88, 560, 354,
        xlim=(0, 15.2),
        ylim=(0, 41.5),
        xlabel="过夜旅行（次）",
        ylabel="音乐会门票（张）",
    )
    ax.draw_axes(
        x_ticks=[0, 5, 10, 15],
        y_ticks=[0, 5, 10, 15, 20, 25, 30, 35, 40],
        ylabel_pos="left",
        ylabel_offset_x=-50.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Dashed reference crosshairs through M(3, 8)
    ax.plot_vline(3.0, y_min=0.0, y_max=36.0, color=S.ACCENT_PURPLE, width=1.4, dash="6,4")
    ax.plot_hline(8.0, x_min=0.0, x_max=9.6, color=S.ACCENT_PURPLE, width=1.4, dash="6,4")

    # Original and new budget constraints
    ax.plot_curve([0, 5], [20, 0], color=S.DEMAND_BLUE_LIGHT, width=2.6)
    ax.plot_curve([0, 10], [40, 0], color=S.DEMAND_BLUE, width=2.9)

    # Shift arrows
    ax.shift_arrow(0.8, 19.6, 2.75, 23.6, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1)
    ax.shift_arrow(2.7, 12.2, 4.75, 16.2, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1)
    ax.shift_arrow(4.6, 4.6, 6.7, 8.6, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1)

    ax.point(3, 8, label="M", offset=(10, -13), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.text(2.55, 5.8, "(3, 8)", font_size=12.0, color=S.PRIMARY_NAVY, weight="600", anchor="end")

    ax.point(2, 32, label="P (2, 32)", offset=(10, -14), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)
    ax.point(5, 20, label="N (5, 20)", offset=(12, -8), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)
    ax.point(9, 4, label="Q (9, 4)", offset=(12, -8), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C06_002.svg")


# =============================================================================
# 3. Figure 6.4: How a Change in Price Affects Consumption Choices (C06_003)
# =============================================================================

def gen_fig_6_4_price_change() -> Path:
    c = S.EconCanvas(
        width=780,
        height=470,
        title="价格变动如何影响消费选择",
        subtitle="棒球棒价格上涨使预算约束线绕纵轴截距向内旋转，原最优点 M 转向新预算线上的可能点",
    )
    ax = c.add_axes(
        92, 86, 626, 308,
        xlim=(0, 10.2),
        ylim=(0, 10.2),
        xlabel="棒球棒",
        ylabel="相机",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=36.0,
    )

    y_top = 8.4
    x_orig = 9.2
    x_new = 7.1

    def y_orig(x: float) -> float:
        return y_top * (1.0 - x / x_orig)

    def y_new(x: float) -> float:
        return y_top * (1.0 - x / x_new)

    xm = 4.6
    ym = y_orig(xm)  # 4.2

    ax.drop_lines(xm, ym, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="6,4", width=1.45)

    ax.plot_curve([0, x_orig], [y_top, 0], color=S.DEMAND_BLUE_LIGHT, width=2.6)
    ax.plot_curve([0, x_new], [y_top, 0], color=S.DEMAND_BLUE, width=2.9)

    ax.point(xm, ym, label="M", offset=(8, -15), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)

    xh = 2.85; yh = y_new(xh)
    xj = 4.05; yj = y_new(xj)
    xk = xm;   yk = y_new(xk)
    xl = 5.65; yl = y_new(xl)

    ax.point(xh, yh, label="H", offset=(-14, 10), anchor="end", color=S.DEMAND_BLUE, radius=5.0, font_size=13.5)
    ax.point(xj, yj, label="J", offset=(-12, 13), anchor="end", color=S.DEMAND_BLUE, radius=5.0, font_size=13.5)
    ax.point(xk, yk, label="K", offset=(-12, 13), anchor="end", color=S.DEMAND_BLUE, radius=5.0, font_size=13.5)
    ax.point(xl, yl, label="L", offset=(-12, 13), anchor="end", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=13.5)

    # Rotation arrows between original and new budget lines
    ax.shift_arrow(5.35, 3.25, 4.95, 2.75, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax.shift_arrow(6.45, 2.25, 6.05, 1.75, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)
    ax.shift_arrow(7.75, 1.05, 7.35, 0.55, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C06_003.svg")


# =============================================================================
# 4. Figure 6.5: Foundations of a Demand Curve: Housing (CNX_Econ3e_C06_004)
# =============================================================================

def gen_fig_6_5_deriving_demand() -> Path:
    c = S.EconCanvas(
        width=760,
        height=940,
        title="需求曲线的理论基础：以住房为例",
        subtitle="住房价格连续上涨使预算约束线顺时针旋转，对应最优点 M₀→M₃ 直接推导出向下倾斜的需求曲线 D",
    )

    x_left = 104.0
    plot_w = 576.0
    # Top panel (a): Budget constraint
    ax1 = c.add_axes(
        x_left, 94, plot_w, 332,
        xlim=(0, 10.5),
        ylim=(0, 10.2),
        xlabel="住房",
        ylabel="其他一切商品",
        panel_title="(a) 预算约束图",
        panel_title_offset_y=-18.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        xlabel_pos="right",
        ylabel_pos="left", ylabel_offset_x=-50.0,
    )

    # Bottom panel (b): Deriving a demand curve (IDENTICAL x_left, plot_w, xlim!)
    ax2 = c.add_axes(
        x_left, 520, plot_w, 332,
        xlim=(0, 10.5),
        ylim=(0, 10.2),
        xlabel="住房数量",
        ylabel="住房价格",
        panel_title="(b) 推导需求曲线",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-56.0, xlabel_offset_y=46.0,
    )

    y_top = 8.4
    x_ints = [9.0, 7.6, 6.2, 4.8]  # P0, P1, P2, P3
    qs = [6.2, 4.75, 3.35, 2.15]   # Q0, Q1, Q2, Q3
    ps = [2.8, 3.9, 5.4, 7.4]      # P0, P1, P2, P3

    colors = [S.DEMAND_BLUE, S.DEMAND_BLUE_LIGHT, S.ACCENT_TEAL, S.ACCENT_PURPLE]

    # Plot four rotating budget lines
    for i, x_int in enumerate(x_ints):
        ax1.plot_curve([0.0, x_int], [y_top, 0.0], color=colors[i], width=2.5)

    # Continuous vertical dashed alignment lines spanning Panel (a) straight down into Panel (b)!
    for i, (q, p, x_int) in enumerate(zip(qs, ps, x_ints)):
        ym = y_top * (1.0 - q / x_int)
        # Top point in panel (a) -> bottom of panel (b)
        px = ax1.tx(q)
        py_top = ax1.ty(ym)
        py_bot = ax2.ty(0.0)
        c.add(
            "guides",
            f'<line x1="{px:.1f}" y1="{py_top:.1f}" x2="{px:.1f}" y2="{py_bot:.1f}" '
            f'stroke="{S.ACCENT_PURPLE}" stroke-width="1.35" stroke-dasharray="5,4"/>',
        )
        # Q labels under panel (a) X-axis AND panel (b) X-axis
        c.add_text(px + 12, ax1.ty(0.0) + 17, f"*Q*_{{{i}}}", font_size=12.0, color=S.PRIMARY_NAVY, weight="700", anchor="start", halo=True)
        c.add_text(px, ax2.ty(0.0) + 18, f"*Q*_{{{i}}}", font_size=12.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle")

        # Horizontal dashed line in panel (b) to P_i
        ax2.drop_lines(q, p, to_x=False, to_y=True, y_label=f"*P*_{{{i}}}", color=S.ACCENT_PURPLE, dash="5,4", width=1.35, font_size=12.5)

        # Points M_i in panel (a) and E_i in panel (b)
        m_off = (-12, 8)
        ax1.point(q, ym, label=f"*M*_{{{i}}}", offset=m_off, anchor="end", color=S.PRIMARY_NAVY, radius=5.0, font_size=12.5)
        ax2.point(q, p, label=f"*E*_{{{i}}}", offset=(12, -10), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)

    # Smooth demand curve D passing through E3, E2, E1, E0 and extending smoothly
    d_pts = [(1.45, 9.5), (2.15, 7.4), (3.35, 5.4), (4.75, 3.9), (6.2, 2.8), (8.2, 2.0), (9.6, 1.7)]
    ax2.plot_curve(
        [pt[0] for pt in d_pts], [pt[1] for pt in d_pts],
        color=S.DEMAND_BLUE, width=2.9, smooth=True,
        label="*D*", label_at="end", label_offset=(8, 12), label_size=15.0,
    )

    # Four clean leader arrows pointing to the 4 budget lines in panel (a)
    annotations_a = [
        ((1.4, y_top * (1 - 1.4 / 9.0)), (4.8, 9.4), "初始住房价格 *P*_{0}"),
        ((2.2, y_top * (1 - 2.2 / 7.6)), (5.4, 7.9), "住房价格第 1 次上涨至 *P*_{1}"),
        ((2.7, y_top * (1 - 2.7 / 6.2)), (5.8, 6.4), "住房价格第 2 次上涨至 *P*_{2}"),
        ((3.9, y_top * (1 - 3.9 / 4.8)), (6.9, 3.85), "住房价格第 3 次上涨至 *P*_{3}"),
    ]
    for target, text_pt, lbl in annotations_a:
        tpx = ax1.pt(*target)
        spx = ax1.pt(*text_pt)
        c.add(
            "annotations",
            f'<line x1="{spx[0] - 6:.1f}" y1="{spx[1]:.1f}" x2="{tpx[0] + 4:.1f}" y2="{tpx[1] - 2:.1f}" '
            f'stroke="{S.PRIMARY_NAVY}" stroke-width="1.5" marker-end="url(#arrow-sm-navy)"/>',
        )
        c.add_text(spx[0], spx[1], lbl, font_size=11.5, color=S.PRIMARY_NAVY, weight="600", anchor="start", halo=True)

    # Small leftward rotation arrows near the bottom of panel (a)
    ax1.shift_arrow(7.8, 1.35, 7.0, 0.85, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.8)
    ax1.shift_arrow(6.6, 1.05, 5.8, 0.65, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.8)
    ax1.shift_arrow(5.4, 0.90, 4.65, 0.55, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.8)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C06_004.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_6_2_budget_constraint(),
        gen_fig_6_3_income_change(),
        gen_fig_6_4_price_change(),
        gen_fig_6_5_deriving_demand(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
