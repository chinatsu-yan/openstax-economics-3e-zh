# -*- coding: utf-8 -*-
"""
Chapter 02 (Choice in a World of Scarcity) L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates all 5 Chapter 02 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C02_001.svg  (Figure 2.2: The Budget Constraint)
  2. CNX_Econ3e_C02_010.svg  (Figure 2.3: Healthcare vs. Education PPF)
  3. CNX_Econ3e_C02_011.svg  (Figure 2.4: Productive and Allocative Efficiency)
  4. CNX_Econ3e_C02_016.svg  (Figure 2.5: PPF for the U.S. and Brazil)
  5. CNX_Econ3e_C02_014.svg  (Figure 2.6: The Tradeoff Diagram)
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
# Figure 2.2: The Budget Constraint (CNX_Econ3e_C02_001)
# =============================================================================

def gen_fig_2_2_budget_constraint() -> Path:
    c = S.EconCanvas(
        width=760,
        height=440,
        title="预算约束：阿方索的消费选择机会边界",
        subtitle="沿预算约束线，每放弃 1 个汉堡可多获得 4 张公交车票",
    )
    ax = c.add_axes(
        96, 86, 600, 275,
        xlim=(0, 24),
        ylim=(0, 6.2),
        xlabel="公交车票（张）",
        ylabel="汉堡（个）",
    )
    ax.draw_axes(
        x_ticks=[0, 4, 8, 12, 16, 20, 24],
        y_ticks=[0, 1, 2, 3, 4, 5, 6],
        ylabel_pos="left",
        ylabel_offset_x=-48.0,
        xlabel_offset_y=40.0,
        origin_label=None,
    )

    # Budget constraint line: y = 5 - 0.25 * x
    ax.shade_polygon(
        [(0, 0), (0, 5), (20, 0)],
        color=S.DEMAND_BLUE,
        opacity=0.07,
    )
    ax.plot_curve(
        [0, 20], [5, 0],
        color=S.DEMAND_BLUE,
        width=2.8,
    )

    points = [
        ("A", 0, 5, (11, -10)),
        ("B", 4, 4, (10, -13)),
        ("C", 8, 3, (10, -13)),
        ("D", 12, 2, (10, -13)),
        ("E", 16, 1, (10, -13)),
        ("F", 20, 0, (10, -15)),
    ]
    for lbl, x, y, off in points:
        ax.point(
            x, y,
            label=lbl,
            offset=off,
            anchor="start",
            color=S.DEMAND_BLUE,
            radius=4.8,
            font_size=13.0,
        )

    # Budget info callout card at top-right (matching original)
    c.add_callout(
        686, 134,
        "预算：$10\n汉堡：$2 / 个\n公交车票：50 美分 / 张",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        font_size=12.5,
        pad_x=14.0,
        pad_y=9.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C02_001.svg")


# =============================================================================
# Figure 2.3: Healthcare vs. Education PPF (CNX_Econ3e_C02_010)
# =============================================================================

def gen_fig_2_3_ppf_healthcare_education() -> Path:
    c = S.EconCanvas(
        width=700,
        height=500,
        title="医疗保健与教育的生产可能性边界（PPF）",
        subtitle="社会将有限资源在医疗保健与教育之间进行权衡取舍",
    )
    ax = c.add_axes(
        92, 108, 520, 326,
        xlim=(0, 11.8),
        ylim=(0, 12.2),
        xlabel="教育",
        ylabel="医疗保健",
    )
    ax.draw_axes(
        x_ticks=None,
        y_ticks=None,
        grid=False,
        origin_label=None,
        xlabel_pos="bottom",
        ylabel_pos="top",
        xlabel_offset_y=30.0,
    )

    # Quarter-ellipse PPF: (x/9.8)^2 + (y/9.6)^2 = 1
    a, b = 9.8, 9.6
    n = 120
    xs = [a * math.sin(math.pi / 2 * i / n) for i in range(n + 1)]
    ys = [b * math.cos(math.pi / 2 * i / n) for i in range(n + 1)]
    ax.shade_polygon(
        [(0, 0)] + list(zip(xs, ys)),
        color=S.ACCENT_PURPLE,
        opacity=0.06,
    )
    ax.plot_curve(xs, ys, color=S.ACCENT_PURPLE, width=2.8)

    def y_ppf(x: float) -> float:
        return b * math.sqrt(max(0.0, 1.0 - (x / a) ** 2))

    xA, yA = 0.0, b
    xB, yB = 2.6, y_ppf(2.6)
    xC, yC = 5.2, y_ppf(5.2)
    xD, yD = 9.52, y_ppf(9.52)
    xF, yF = a, 0.0

    # Dashed drop lines for B and D (faithful to original Fig 2.3)
    ax.drop_lines(xB, yB, to_x=True, to_y=True, color=S.DEMAND_BLUE, dash="6,5", width=1.4)
    ax.drop_lines(xD, yD, to_x=True, to_y=True, color=S.DEMAND_BLUE, dash="6,5", width=1.4)

    ax.point(xA, yA, label="A", offset=(-14, 0), anchor="end", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xB, yB, label="B", offset=(2, -16), anchor="middle", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xC, yC, label="C", offset=(8, -14), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xD, yD, label="D", offset=(14, 0), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xF, yF, label="F", offset=(14, -12), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)

    ax.text(6.6, 5.7, "PPF", font_size=14.5, color=S.PRIMARY_NAVY, weight="700")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C02_010.svg")


# =============================================================================
# Figure 2.4: Productive and Allocative Efficiency (CNX_Econ3e_C02_011)
# =============================================================================

def gen_fig_2_4_efficiency() -> Path:
    c = S.EconCanvas(
        width=700,
        height=510,
        title="生产效率与配置效率",
        subtitle="边界上的选择（如 B、C、D）具有生产效率；内部点 R 缺乏生产效率",
    )
    ax = c.add_axes(
        96, 110, 518, 326,
        xlim=(0, 11.8),
        ylim=(0, 12.2),
        xlabel="教育",
        ylabel="医疗保健",
    )
    ax.draw_axes(
        x_ticks=None,
        y_ticks=None,
        grid=False,
        origin_label=None,
        xlabel_pos="bottom",
        ylabel_pos="top",
        xlabel_offset_y=36.0,
    )

    a, b = 9.8, 9.6
    n = 120
    xs = [a * math.sin(math.pi / 2 * i / n) for i in range(n + 1)]
    ys = [b * math.cos(math.pi / 2 * i / n) for i in range(n + 1)]
    ax.shade_polygon(
        [(0, 0)] + list(zip(xs, ys)),
        color=S.ACCENT_PURPLE,
        opacity=0.06,
    )
    ax.plot_curve(xs, ys, color=S.ACCENT_PURPLE, width=2.8)

    def y_ppf(x: float) -> float:
        return b * math.sqrt(max(0.0, 1.0 - (x / a) ** 2))

    xA, yA = 0.0, b
    xB, yB = 2.6, y_ppf(2.6)
    xC, yC = 4.0, y_ppf(4.0)
    xD, yD = 5.8, y_ppf(5.8)
    xF, yF = a, 0.0

    # Interior inefficient point R directly below B (at x = E_1, y = H_1 < H_2)
    xR, yR = xB, 7.5

    # Drop lines for C (H_2, E_2) and R (H_1, E_1)
    ax.drop_lines(
        xC, yC, to_x=True, to_y=True,
        x_label="*E*_{2}", y_label="*H*_{2}",
        color=S.DEMAND_BLUE, label_color=S.PRIMARY_NAVY,
        dash="6,5", width=1.4, font_size=13.0,
    )
    ax.drop_lines(
        xR, yR, to_x=True, to_y=True,
        x_label="*E*_{1}", y_label="*H*_{1}",
        color=S.DEMAND_BLUE, label_color=S.PRIMARY_NAVY,
        dash="6,5", width=1.4, font_size=13.0,
    )

    ax.point(xA, yA, label="A", offset=(-14, -4), anchor="end", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xB, yB, label="B", offset=(0, -16), anchor="middle", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xC, yC, label="C", offset=(6, -15), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xD, yD, label="D", offset=(10, -13), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xF, yF, label="F", offset=(12, -13), anchor="start", color=S.ACCENT_PURPLE, radius=5.0, font_size=13.5)
    ax.point(xR, yR, label="R", offset=(11, 2), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=13.5)

    ax.text(8.4, 0.85, "PPF_{2}", font_size=14.0, color=S.PRIMARY_NAVY, weight="700")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C02_011.svg")


# =============================================================================
# Figure 2.5: PPF for the U.S. and Brazil (CNX_Econ3e_C02_016)
# =============================================================================

def gen_fig_2_5_us_brazil_ppf() -> Path:
    c = S.EconCanvas(
        width=920,
        height=490,
        title="巴西与美国的生产可能性边界（PPF）",
        subtitle="美国 PPF 更平缓（小麦机会成本更低），巴西 PPF 更陡峭（甘蔗机会成本更低）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=78, margin_right=36,
        margin_top=108, margin_bottom=72,
        h_gap=96,
    )

    specs = [
        (boxes[0], "(a) 巴西每英亩产量（吨）", 4.3, 8.6, S.DEMAND_BLUE),
        (boxes[1], "(b) 美国每英亩产量（吨）", 8.6, 4.5, S.DEMAND_BLUE),
    ]
    n = 100
    for (bx, by, bw, bh), ptitle, a_val, b_val, color in specs:
        ax = c.add_axes(
            bx, by, bw, bh,
            xlim=(0, 10.2),
            ylim=(0, 10.2),
            xlabel="小麦",
            ylabel="甘蔗",
            panel_title=ptitle,
            panel_title_offset_y=-24.0,
        )
        ax.draw_axes(
            x_ticks=None,
            y_ticks=None,
            grid=False,
            origin_label=None,
            xlabel_pos="bottom",
            ylabel_pos="left",
            ylabel_offset_x=-38.0,
            xlabel_offset_y=36.0,
        )
        xs = [a_val * math.sin(math.pi / 2 * i / n) for i in range(n + 1)]
        ys = [b_val * math.cos(math.pi / 2 * i / n) for i in range(n + 1)]
        ax.shade_polygon([(0, 0)] + list(zip(xs, ys)), color=color, opacity=0.07)
        ax.plot_curve(xs, ys, color=color, width=2.8)
        ax.point(0.0, b_val, label="B", offset=(-14, 0), anchor="end", color=color, radius=4.2, font_size=13.5)
        ax.point(a_val, 0.0, label="A", offset=(0, 18), anchor="middle", color=color, radius=4.2, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C02_016.svg")


# =============================================================================
# Figure 2.6: The Tradeoff Diagram (CNX_Econ3e_C02_014)
# =============================================================================

def gen_fig_2_6_tradeoff_diagram() -> Path:
    c = S.EconCanvas(
        width=920,
        height=470,
        title="权衡取舍图",
        subtitle="个人机会集与社会生产可能性边界均体现了“多得一种商品必以少得另一种商品为代价”的约束",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=74, margin_right=44,
        margin_top=116, margin_bottom=68,
        h_gap=104,
    )

    # Panel (a): Individual opportunity set (linear budget constraint)
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(0, 10.2),
        ylim=(0, 10.2),
        xlabel="商品 1",
        ylabel="商品 2",
        panel_title="(a) 个人机会集",
        panel_title_offset_y=-38.0,
    )
    ax1.draw_axes(
        x_ticks=None,
        y_ticks=None,
        grid=False,
        origin_label=None,
        xlabel_pos="bottom",
        ylabel_pos="top",
        xlabel_offset_y=30.0,
    )
    ax1.shade_polygon([(0, 0), (0, 7.2), (8.2, 0)], color=S.ACCENT_PURPLE, opacity=0.07)
    ax1.plot_curve([0.0, 8.2], [7.2, 0.0], color=S.ACCENT_PURPLE, width=2.8)

    # Panel (b): Social production possibilities frontier (concave bowed-out)
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(0, 10.2),
        ylim=(0, 10.2),
        xlabel="商品 2",
        ylabel="商品 1",
        panel_title="(b) 社会生产可能性边界",
        panel_title_offset_y=-38.0,
    )
    ax2.draw_axes(
        x_ticks=None,
        y_ticks=None,
        grid=False,
        origin_label=None,
        xlabel_pos="bottom",
        ylabel_pos="top",
        xlabel_offset_y=30.0,
    )
    n = 100
    xs = [8.4 * math.sin(math.pi / 2 * i / n) for i in range(n + 1)]
    ys = [8.0 * math.cos(math.pi / 2 * i / n) for i in range(n + 1)]
    ax2.shade_polygon([(0, 0)] + list(zip(xs, ys)), color=S.ACCENT_PURPLE, opacity=0.07)
    ax2.plot_curve(xs, ys, color=S.ACCENT_PURPLE, width=2.8)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C02_014.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_2_2_budget_constraint(),
        gen_fig_2_3_ppf_healthcare_education(),
        gen_fig_2_4_efficiency(),
        gen_fig_2_5_us_brazil_ppf(),
        gen_fig_2_6_tradeoff_diagram(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
