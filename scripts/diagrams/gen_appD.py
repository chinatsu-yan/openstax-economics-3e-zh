# -*- coding: utf-8 -*-
"""
Appendix D (The Expenditure-Output Model)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 11 Appendix D theoretical diagrams under media_zh/:
  1.  CNX_Econ3e_C25_011.svg  (Figure D1: The Expenditure-Output Diagram)
  2.  CNX_Econ3e_C25_012.svg  (Figure D2: The Consumption Function)
  3.  CNX_Econ3e_C25_013.svg  (Figure D3: The Investment Function)
  4.  CNX_Econ3e_C25_014.svg  (Figure D4: The Government Spending Function)
  5.  CNX_Econ3e_C25_015.svg  (Figure D5: The Consumption Function Before and After Taxes)
  6.  CNX_Econ3e_C25_025.svg  (Figure D6: The Export and Import Functions)
  7.  CNX_Econ3e_C25_018.svg  (Figure D7: A Keynesian Cross Diagram)
  8.  CNX_Econ3e_C25_019.svg  (Figure D8: Equilibrium in the Keynesian Cross Diagram)
  9.  CNX_Econ3e_C25_026.svg  (Figure D9: Addressing Recessionary and Inflationary Gaps)
  10. CNX_Econ3e_C25_022.svg  (Figure D10: The Multiplier Effect)
  11. CNX_Econ3e_C25_023.svg  (Figure D11: The Multiplier Effect in an Expenditure-Output Model)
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


def _draw_45_arc(ax: S.Axes, radius_px: float = 46.0, label: str = "45°") -> None:
    """Draw a true 45-degree angle arc from the horizontal axis to the 45-degree line."""
    ox, oy = ax.pt(ax.xlim[0], ax.ylim[0])
    x1 = ox + radius_px
    y1 = oy
    ang = math.radians(45.0)
    x2 = ox + radius_px * math.cos(ang)
    y2 = oy - radius_px * math.sin(ang)
    ax.canvas.add(
        "guides",
        f'<path d="M {x1:.1f},{y1:.1f} A {radius_px:.1f},{radius_px:.1f} 0 0,0 {x2:.1f},{y2:.1f}" '
        f'fill="none" stroke="{S.PRIMARY_NAVY}" stroke-width="1.4"/>',
    )
    mid_ang = math.radians(22.5)
    lx = ox + (radius_px + 18.0) * math.cos(mid_ang)
    ly = oy - (radius_px + 18.0) * math.sin(mid_ang)
    ax.canvas.add_text(lx, ly, label, font_size=12.0, color=S.PRIMARY_NAVY, weight="700", anchor="middle")


def _draw_curly_brace_left(
    c: S.EconCanvas,
    x_px: float,
    y_top: float,
    y_bot: float,
    width_px: float = 10.0,
    color: str = S.PRIMARY_NAVY,
) -> float:
    """Draw a crisp left-pointing curly brace from y_top to y_bot; returns y_mid."""
    ym = (y_top + y_bot) / 2.0
    h = y_bot - y_top
    r = min(width_px * 0.55, h * 0.18)
    xm = x_px - width_px * 0.5
    xtip = x_px - width_px
    d = (
        f"M {x_px:.1f},{y_top:.1f} "
        f"Q {xm:.1f},{y_top:.1f} {xm:.1f},{y_top + r:.1f} "
        f"L {xm:.1f},{ym - r:.1f} "
        f"Q {xm:.1f},{ym:.1f} {xtip:.1f},{ym:.1f} "
        f"Q {xm:.1f},{ym:.1f} {xm:.1f},{ym + r:.1f} "
        f"L {xm:.1f},{y_bot - r:.1f} "
        f"Q {xm:.1f},{y_bot:.1f} {x_px:.1f},{y_bot:.1f}"
    )
    c.add(
        "annotations",
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round"/>',
    )
    return ym


# =============================================================================
# 1. Figure D1: The Expenditure-Output Diagram (CNX_Econ3e_C25_011)
# =============================================================================

def gen_fig_d1_ae_diagram() -> Path:
    c = S.EconCanvas(
        width=710,
        height=560,
        title="支出—产出图",
        subtitle="总支出曲线与 45° 线的交点 E₀ 决定均衡实际 GDP（Y₀），竖线标示充分就业下的潜在 GDP",
    )
    # Square plot box so 45-degree line is geometrically 45 degrees
    ax = c.add_axes(
        136, 102, 390, 390,
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.0),
        xlabel="实际 GDP（*Y*）",
        ylabel="总支出（*AE*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False,
        ylabel_pos="left", ylabel_offset_x=-60.0,
        xlabel_offset_y=40.0, origin_label="0",
    )

    # 45-degree line
    ax.plot_curve([0.0, 9.6], [0.0, 9.6], color=S.PRIMARY_NAVY, width=2.9)
    _draw_45_arc(ax, radius_px=44.0)
    ax.text(9.75, 9.55, "45° 线\n（*AE* = *Y*）", font_size=11.5, color=S.PRIMARY_NAVY, weight="600", anchor="start")

    # Potential GDP vertical line
    ax.plot_vline(7.3, y_min=0.0, y_max=10.0, color=S.ACCENT_TEAL, width=2.2, clip=False)
    p_top = ax.pt(7.3, 10.0)
    c.add_text(p_top[0], p_top[1] - 14.0, "潜在 GDP", font_size=13.0, color=S.ACCENT_TEAL, weight="700", anchor="middle")

    # Aggregate expenditure line: AE = 3.0 + 0.5 Y -> crosses 45° at (6.0, 6.0)
    ax.plot_curve(
        [0.0, 10.0], [3.0, 8.0],
        color=S.DEMAND_BLUE, width=2.9, clip=False,
        label="总支出曲线\n（*AE*）", label_at="end", label_offset=(12, 0), label_size=13.0,
    )

    # Dashed drop lines from E0(6, 6)
    ax.drop_lines(
        6.0, 6.0,
        to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*AE*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="6,4", width=1.5, font_size=13.0,
    )
    ax.point(6.0, 6.0, label="*E*_{0}", offset=(11, 14), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_011.svg")


# =============================================================================
# 2. Figure D2: The Consumption Function (CNX_Econ3e_C25_012)
# =============================================================================

def gen_fig_d2_consumption() -> Path:
    c = S.EconCanvas(
        width=760,
        height=520,
        title="消费函数",
        subtitle="自发消费为 $600，边际消费倾向 MPC = 0.8（国民收入每增加 $1,000，消费增加 $800）",
    )
    ax = c.add_axes(
        110, 86, 578, 356,
        xlim=(0.0, 10400.0),
        ylim=(0.0, 10400.0),
        xlabel="实际 GDP（*Y*，美元）",
        ylabel="总支出（*AE*，美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-62.0,
        xlabel_offset_y=38.0, origin_label=None,
    )

    # C = 600 + 0.8 Y
    ax.plot_curve([0.0, 10000.0], [600.0, 8600.0], color=S.DEMAND_BLUE, width=2.9, clip=False)
    for y_val in range(0, 10000, 1000):
        ax.point(float(y_val), 600.0 + 0.8 * y_val, color=S.DEMAND_BLUE, radius=4.6)

    ax.text(7800.0, 8950.0, "消费函数", font_size=14.0, color=S.DEMAND_BLUE, weight="700", anchor="middle")
    ax.text(7800.0, 8250.0, "*C* = 600 + 0.8*Y*", font_size=12.0, color=S.DEMAND_BLUE, weight="600", anchor="middle")

    ax.callout(
        target_data=(80.0, 620.0),
        box_data=(2750.0, 920.0),
        text="自发消费 = $600\n（*Y* = 0 时的消费）",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        arrow_color_key="blue",
        font_size=11.5,
        pad_x=10.0,
        pad_y=5.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_012.svg")


# =============================================================================
# 3. Figure D3: The Investment Function (CNX_Econ3e_C25_013)
# =============================================================================

def gen_fig_d3_investment() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="投资函数",
        subtitle="投资取决于利率与未来预期，不随当期国民收入水平变动，故呈水平直线（I = $500）",
    )
    ax = c.add_axes(
        110, 86, 560, 346,
        xlim=(0.0, 10400.0),
        ylim=(0.0, 10400.0),
        xlabel="实际 GDP（*Y*，美元）",
        ylabel="总支出（*AE*，美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 500, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-62.0,
        xlabel_offset_y=38.0, origin_label=None,
    )

    ax.plot_hline(500.0, x_min=0.0, x_max=10000.0, color=S.DEMAND_BLUE, width=2.9, clip=False)
    ax.text(8500.0, 1180.0, "投资函数（*I* = 500）", font_size=13.5, color=S.DEMAND_BLUE, weight="700", anchor="middle")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_013.svg")


# =============================================================================
# 4. Figure D4: The Government Spending Function (CNX_Econ3e_C25_014)
# =============================================================================

def gen_fig_d4_government() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="政府支出函数",
        subtitle="政府支出由财政政策与政治决策决定，不随当期实际 GDP 变动，故呈水平直线（G = $1,300）",
    )
    ax = c.add_axes(
        110, 86, 560, 346,
        xlim=(0.0, 10400.0),
        ylim=(0.0, 10400.0),
        xlabel="实际 GDP（*Y*，美元）",
        ylabel="总支出（*AE*，美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 1300, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-62.0,
        xlabel_offset_y=38.0, origin_label=None,
    )

    ax.plot_hline(1300.0, x_min=0.0, x_max=10000.0, color=S.ACCENT_TEAL, width=2.9, clip=False)
    ax.text(8300.0, 2020.0, "政府支出函数（*G* = 1,300）", font_size=13.5, color=S.ACCENT_TEAL, weight="700", anchor="middle")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_014.svg")


# =============================================================================
# 5. Figure D5: Consumption Function Before & After Taxes (CNX_Econ3e_C25_015)
# =============================================================================

def gen_fig_d5_consumption_tax() -> Path:
    c = S.EconCanvas(
        width=770,
        height=530,
        title="税前与税后消费函数",
        subtitle="税率为 30% 时，税后消费基于可支配收入 0.7Y 计算，斜率由 0.80 降至 0.56，曲线变得更平缓",
    )
    ax = c.add_axes(
        116, 86, 582, 364,
        xlim=(0.0, 10300.0),
        ylim=(0.0, 10300.0),
        xlabel="实际 GDP（*Y*）",
        ylabel="总支出（*AE*）",
    )
    ax.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"${int(v):,}",
        y_fmt=lambda v: f"${int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-68.0,
        xlabel_offset_y=38.0, origin_label=None,
    )

    # Pre-tax: C = 600 + 0.8 Y; Post-tax (30% tax): C = 600 + 0.56 Y
    ax.plot_curve([0.0, 9000.0], [600.0, 7800.0], color=S.DEMAND_BLUE, width=2.8, clip=False)
    ax.plot_curve([0.0, 9000.0], [600.0, 5640.0], color=S.ACCENT_TEAL, width=2.8, clip=False)

    for y_val in range(0, 10000, 1000):
        ax.point(float(y_val), 600.0 + 0.8 * y_val, color=S.DEMAND_BLUE, radius=4.5)
        ax.point(float(y_val), 600.0 + 0.56 * y_val, color=S.ACCENT_TEAL, radius=4.5)

    ax.text(7900.0, 8850.0, "税前消费函数", font_size=13.5, color=S.DEMAND_BLUE, weight="700", anchor="middle")
    ax.text(7900.0, 8180.0, "*C* = 600 + 0.80*Y*", font_size=11.5, color=S.DEMAND_BLUE, weight="600", anchor="middle")

    ax.text(8050.0, 3850.0, "税后消费函数", font_size=13.5, color=S.ACCENT_TEAL, weight="700", anchor="middle")
    ax.text(8050.0, 3180.0, "*C* = 600 + 0.56*Y*", font_size=11.5, color=S.ACCENT_TEAL, weight="600", anchor="middle")

    # Downward arrow between the two lines illustrating tax flattening
    ax.shift_arrow(6000.0, 5200.0, 6000.0, 4180.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_015.svg")


# =============================================================================
# 6. Figure D6: The Export and Import Functions (CNX_Econ3e_C25_025)
# =============================================================================

def gen_fig_d6_export_import() -> Path:
    c = S.EconCanvas(
        width=980,
        height=540,
        title="出口函数与进口函数",
        subtitle="(a) 出口取决于外国购买力，呈水平线（X = $840）；(b) 进口是国内总支出的减项，随收入增加而呈负斜率（−M = −0.1Y）",
    )
    boxes = c.add_panel_grid(
        1, 2,
        margin_left=96.0, margin_right=36.0,
        margin_top=106.0, margin_bottom=68.0,
        h_gap=96.0,
    )

    # Panel (a): Export function (ylim 0 to 10000)
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(0.0, 10500.0),
        ylim=(0.0, 10500.0),
        xlabel="实际 GDP（*Y*）",
        ylabel="总支出（*AE*）",
        panel_title="(a) 出口函数",
        panel_title_offset_y=-20.0,
    )
    ax1.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 840, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: "0" if v == 0 else f"${int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-62.0,
        xlabel_offset_y=38.0, tick_font_size=10.5, origin_label=None,
    )
    ax1.plot_hline(840.0, x_min=0.0, x_max=10000.0, color=S.DEMAND_BLUE, width=2.8, clip=False)
    ax1.text(7800.0, 1680.0, "出口（*X* = $840）", font_size=13.0, color=S.DEMAND_BLUE, weight="700", anchor="middle")

    # Panel (b): Import function (ylim -4000 to 10000, horizontal zero axis at y = 0!)
    bx, by, bw, bh = boxes[1]
    ax2 = c.add_axes(
        bx, by, bw, bh,
        xlim=(0.0, 10500.0),
        ylim=(-4000.0, 10500.0),
        xlabel="实际 GDP（*Y*）",
        ylabel="总支出（*AE*）",
        panel_title="(b) 进口函数",
        panel_title_offset_y=-20.0,
    )
    # Custom crisp negative-region axes so X-axis is cleanly at y=0 and tick labels never collide with -0.1Y!
    y_ticks_b = [-4000, -2000, 0, 2000, 4000, 6000, 8000, 10000]
    x_ticks_b = [2000, 4000, 6000, 8000, 10000]
    left_b, top_b = bx, by
    right_b, bot_b = bx + bw, by + bh
    y0_px = ax2.ty(0.0)

    # Gridlines
    for yv in y_ticks_b:
        py = ax2.ty(yv)
        if yv != 0:
            c.add("grid", f'<line x1="{left_b:.1f}" y1="{py:.1f}" x2="{right_b:.1f}" y2="{py:.1f}" stroke="{S.GRID_COLOR}" stroke-width="1.0"/>')
        c.add("grid", f'<line x1="{left_b - 5:.1f}" y1="{py:.1f}" x2="{left_b:.1f}" y2="{py:.1f}" stroke="{S.PRIMARY_NAVY}" stroke-width="1.2"/>')
        lbl = "$0" if yv == 0 else (f"−${abs(yv):,}" if yv < 0 else f"${yv:,}")
        c.add_text(left_b - 10.0, py, lbl, font_size=10.5, color=S.TEXT_MUTED, weight="500", anchor="end", layer="ui")

    for xv in x_ticks_b:
        px = ax2.tx(xv)
        c.add("grid", f'<line x1="{px:.1f}" y1="{top_b:.1f}" x2="{px:.1f}" y2="{bot_b:.1f}" stroke="{S.GRID_COLOR}" stroke-width="1.0"/>')
        # Tick mark on y=0 axis
        c.add("ui", f'<line x1="{px:.1f}" y1="{y0_px:.1f}" x2="{px:.1f}" y2="{y0_px + 5:.1f}" stroke="{S.PRIMARY_NAVY}" stroke-width="1.2"/>')
        # Tick label cleanly at bottom edge (zero collision with import line!)
        c.add_text(px, bot_b + 17.0, f"{xv:,}", font_size=10.5, color=S.TEXT_MUTED, weight="500", anchor="middle", layer="ui")
    c.add_text(left_b, bot_b + 17.0, "0", font_size=10.5, color=S.TEXT_MUTED, weight="500", anchor="middle", layer="ui")

    # Subtle negative zone tint
    ax2.shade_polygon([(0.0, 0.0), (10500.0, 0.0), (10500.0, -4000.0), (0.0, -4000.0)], color=S.SUPPLY_CRIMSON, opacity=0.05)

    # Primary Y-axis and X-axis (at y=0)
    c.add(
        "ui",
        f'<line x1="{left_b:.1f}" y1="{bot_b:.1f}" x2="{left_b:.1f}" y2="{top_b - 10:.1f}" '
        f'stroke="{S.PRIMARY_NAVY}" stroke-width="2.0" marker-end="url(#arrow-navy)"/>',
    )
    c.add(
        "ui",
        f'<line x1="{left_b:.1f}" y1="{y0_px:.1f}" x2="{right_b + 10:.1f}" y2="{y0_px:.1f}" '
        f'stroke="{S.PRIMARY_NAVY}" stroke-width="2.0" marker-end="url(#arrow-navy)"/>',
    )
    c.add_text(left_b + bw / 2.0, bot_b + 38.0, "实际 GDP（*Y*）", font_size=13.0, color=S.PRIMARY_NAVY, weight="700", anchor="middle", layer="ui")
    c.add_text(left_b - 68.0, top_b + bh / 2.0, "总支出（*AE*）", font_size=13.0, color=S.PRIMARY_NAVY, weight="700", anchor="middle", rotate=-90.0, layer="ui")

    # Import line: -M = -0.1 Y from (0, 0) to (10000, -1000)
    ax2.plot_curve([0.0, 10000.0], [0.0, -1000.0], color=S.SUPPLY_CRIMSON, width=2.9, clip=False)
    ax2.callout(
        target_data=(6800.0, -720.0),
        box_data=(4400.0, 2700.0),
        text="进口函数（−*M* = −0.1*Y*）",
        bg=S.PALETTE["crimson_pale"],
        border=S.SUPPLY_CRIMSON,
        text_color=S.SUPPLY_CRIMSON,
        arrow_color_key="crimson",
        font_size=12.0,
        pad_x=9.0,
        pad_y=5.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_025.svg")


# =============================================================================
# 7. Figure D7: A Keynesian Cross Diagram (CNX_Econ3e_C25_018)
# =============================================================================

def gen_fig_d7_keynesian_cross() -> Path:
    c = S.EconCanvas(
        width=790,
        height=570,
        title="凯恩斯交叉图",
        subtitle="总支出 AE = C + I + G + X − M = 3,240 + 0.46Y 与 45° 线交于 E₀（$6,000），低于潜在 GDP（$7,000）",
    )
    # Square plot box so 45-degree line is a true 45-degree angle
    ax = c.add_axes(
        142, 104, 396, 396,
        xlim=(0.0, 10400.0),
        ylim=(0.0, 10400.0),
        xlabel="实际 GDP（*Y*）",
        ylabel="总支出（*AE*）",
    )
    ax.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"${int(v):,}",
        y_fmt=lambda v: f"${int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-68.0,
        xlabel_offset_y=40.0, tick_font_size=10.8, origin_label=None,
    )

    # 45-degree line
    ax.plot_curve([0.0, 10200.0], [0.0, 10200.0], color=S.PRIMARY_NAVY, width=2.9)
    _draw_45_arc(ax, radius_px=42.0)

    # Potential GDP at $7,000
    ax.plot_vline(7000.0, y_min=0.0, y_max=10400.0, color=S.ACCENT_TEAL, width=2.2, clip=False)
    p_top = ax.pt(7000.0, 10400.0)
    c.add_text(p_top[0], p_top[1] - 14.0, "潜在 GDP（$7,000）", font_size=12.5, color=S.ACCENT_TEAL, weight="700", anchor="middle")

    # Aggregate expenditure line: AE = 3240 + 0.46 Y
    ax.plot_curve(
        [0.0, 10200.0], [3240.0, 3240.0 + 0.46 * 10200.0],
        color=S.DEMAND_BLUE, width=2.9, clip=False,
        label="总支出曲线\n（*AE*）", label_at="end", label_offset=(12, 0), label_size=13.0,
    )

    # Dashed drop lines at E0(6000, 6000)
    ax.drop_lines(6000.0, 6000.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="6,4", width=1.5)

    # Dots from Table D3 at Y = 5000, 6000, 7000, 8000, 9000
    for yv in [5000, 7000, 8000, 9000]:
        ax.point(float(yv), 3240.0 + 0.46 * yv, color=S.DEMAND_BLUE, radius=4.4)
    ax.point(6000.0, 6000.0, label="*E*_{0}", offset=(11, 14), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)

    c.add_callout(
        764, 240,
        "均衡点 *E*_{0}：\n*Y* = *AE* = $6,000\n低于潜在 GDP（$7,000）\n存在 $1,000 衰退缺口",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        font_size=11.5,
        pad_x=10.0,
        pad_y=7.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_018.svg")


# =============================================================================
# 8. Figure D8: Equilibrium in the Keynesian Cross Diagram (CNX_Econ3e_C25_019)
# =============================================================================

def gen_fig_d8_equilibrium() -> Path:
    c = S.EconCanvas(
        width=720,
        height=550,
        title="凯恩斯交叉图中的均衡",
        subtitle="在 L 点总支出大于产出（存货减少，产出扩张）；在 H 点产出大于总支出（存货积压，产出收缩）；唯 E 点稳定均衡",
    )
    # Square plot box for true 45-degree line
    ax = c.add_axes(
        142, 92, 396, 396,
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.0),
        xlabel="实际 GDP（*Y*）",
        ylabel="总支出（*AE*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False,
        ylabel_pos="left", ylabel_offset_x=-52.0,
        xlabel_offset_y=36.0, origin_label="0",
    )

    # 45-degree line
    ax.plot_curve([0.0, 9.6], [0.0, 9.6], color=S.PRIMARY_NAVY, width=2.9)
    _draw_45_arc(ax, radius_px=44.0)

    # AE = 3.0 + 0.5 Y -> equilibrium at E(6.0, 6.0)
    ax.plot_curve(
        [0.0, 9.8], [3.0, 7.9],
        color=S.DEMAND_BLUE, width=2.9, clip=False,
        label="总支出曲线\n（*AE*）", label_at="end", label_offset=(10, 0), label_size=13.0,
    )

    # L at Y = 3.8 (AE = 4.9, 45° = 3.8 -> AE > Y, clear 1.1-unit vertical gap)
    xl = 3.8
    yl_ae, yl_45 = 3.0 + 0.5 * xl, xl
    ax.plot_vline(xl, y_min=yl_45, y_max=yl_ae, color=S.ACCENT_TEAL, width=1.6, dash="4,3")
    ax.point(xl, yl_ae, label="*L*", offset=(0, -16), anchor="middle", color=S.ACCENT_TEAL, radius=5.0, font_size=13.5)
    ax.point(xl, yl_45, color=S.ACCENT_TEAL, radius=5.0)

    # Curly brace left of L
    pl_x = ax.tx(xl) - 10.0
    ym_l = _draw_curly_brace_left(c, pl_x, ax.ty(yl_ae), ax.ty(yl_45), width_px=12.0, color=S.ACCENT_TEAL)
    c.add("annotations", f'<line x1="{pl_x - 14:.1f}" y1="{ym_l:.1f}" x2="{pl_x - 32:.1f}" y2="{ym_l:.1f}" stroke="{S.ACCENT_TEAL}" stroke-width="1.6"/>')
    c.add_text(pl_x - 38.0, ym_l - 10.0, "产出 < 总支出\n（存货下降）", font_size=12.0, color=S.ACCENT_TEAL, weight="700", anchor="end", halo=True)

    # H at Y = 8.4 (45° = 8.4, AE = 7.2 -> Y > AE, clear 1.2-unit vertical gap)
    xh = 8.4
    yh_45, yh_ae = xh, 3.0 + 0.5 * xh
    ax.plot_vline(xh, y_min=yh_ae, y_max=yh_45, color=S.SUPPLY_CRIMSON, width=1.6, dash="4,3")
    ax.point(xh, yh_45, color=S.SUPPLY_CRIMSON, radius=5.0)
    ax.point(xh, yh_ae, label="*H*", offset=(0, 18), anchor="middle", color=S.SUPPLY_CRIMSON, radius=5.0, font_size=13.5)

    # Curly brace left of H
    ph_x = ax.tx(xh) - 10.0
    ym_h = _draw_curly_brace_left(c, ph_x, ax.ty(yh_45), ax.ty(yh_ae), width_px=12.0, color=S.SUPPLY_CRIMSON)
    c.add("annotations", f'<line x1="{ph_x - 14:.1f}" y1="{ym_h:.1f}" x2="{ph_x - 38:.1f}" y2="{ym_h:.1f}" stroke="{S.SUPPLY_CRIMSON}" stroke-width="1.6"/>')
    c.add_text(ph_x - 44.0, ym_h, "产出 > 总支出\n（存货积压）", font_size=12.0, color=S.SUPPLY_CRIMSON, weight="700", anchor="end", halo=True)

    # Equilibrium point E(6, 6)
    ax.point(6.0, 6.0, label="*E*", offset=(10, 16), anchor="start", color=S.PRIMARY_NAVY, radius=5.6, font_size=14.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_019.svg")


# =============================================================================
# 9. Figure D9: Addressing Recessionary & Inflationary Gaps (CNX_Econ3e_C25_026)
# =============================================================================

def gen_fig_d9_gaps() -> Path:
    c = S.EconCanvas(
        width=1020,
        height=575,
        title="应对衰退缺口与通货膨胀缺口的政策",
        subtitle="(a) 扩张性政策使 AE 上移以消除衰退缺口；(b) 紧缩性政策使 AE 下移以消除通货膨胀缺口",
    )
    # Two square panels (348 x 348 each!) for exact 45-degree lines
    p_size = 348.0
    y_top = 122.0
    ax1 = c.add_axes(
        98.0, y_top, p_size, p_size,
        xlim=(0.0, 10200.0),
        ylim=(0.0, 10200.0),
        xlabel="实际 GDP（十亿不变美元）",
        ylabel="总支出（美元）",
        panel_title="(a) 应对衰退缺口的政策",
        panel_title_offset_y=-34.0,
    )
    ax1.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0, tick_font_size=10.2, origin_label=None,
    )

    ax2 = c.add_axes(
        594.0, y_top, p_size, p_size,
        xlim=(0.0, 10200.0),
        ylim=(0.0, 10200.0),
        xlabel="实际 GDP（十亿不变美元）",
        ylabel="总支出（美元）",
        panel_title="(b) 应对通货膨胀缺口的政策",
        panel_title_offset_y=-34.0,
    )
    ax2.draw_axes(
        x_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        y_ticks=[0, 2000, 4000, 6000, 8000, 10000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0, tick_font_size=10.2, origin_label=None,
    )

    # --- Panel (a): Recessionary Gap (E0=6000 -> E1=7000, Potential GDP=7000) ---
    ax1.plot_curve([0.0, 10000.0], [0.0, 10000.0], color=S.PRIMARY_NAVY, width=2.8)
    _draw_45_arc(ax1, radius_px=38.0)
    ax1.plot_vline(7000.0, y_min=0.0, y_max=10200.0, color=S.ACCENT_TEAL, width=2.1, clip=False)
    pt1 = ax1.pt(7000.0, 10200.0)
    c.add_text(pt1[0], pt1[1] - 12.0, "潜在 GDP", font_size=11.8, color=S.ACCENT_TEAL, weight="700", anchor="middle")

    # AE0 = 3240 + 0.46 Y (E0 = 6000), AE1 = 3780 + 0.46 Y (E1 = 7000)
    ax1.plot_curve([0.0, 10000.0], [3240.0, 7840.0], color=S.DEMAND_BLUE_LIGHT, width=2.5, clip=False,
                   label="*AE*_{0}", label_at="end", label_offset=(6, 4), label_size=12.5)
    ax1.plot_curve([0.0, 10000.0], [3780.0, 8380.0], color=S.DEMAND_BLUE, width=2.8, clip=False,
                   label="*AE*_{1}", label_at="end", label_offset=(6, -4), label_size=12.5)
    ax1.shift_arrow(3400.0, 4880.0, 3400.0, 5260.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9)
    ax1.shift_arrow(4000.0, 5150.0, 4000.0, 5530.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9)

    ax1.drop_lines(6000.0, 6000.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax1.drop_lines(7000.0, 7000.0, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax1.point(6000.0, 6000.0, label="*E*_{0}", offset=(8, 14), anchor="start", color=S.DEMAND_BLUE_LIGHT, radius=4.8, font_size=12.5, label_color=S.PRIMARY_NAVY)
    ax1.point(7000.0, 7000.0, label="*E*_{1}", offset=(-10, -14), anchor="end", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    # Recessionary gap shading & bracket (6000 to 7000)
    ax1.shade_polygon([(6000.0, 0.0), (7000.0, 0.0), (7000.0, 1000.0), (6000.0, 1000.0)], color=S.HIGHLIGHT_AMBER, opacity=0.18)
    ax1.bracket_x(6000.0, 7000.0, 950.0, "", direction="up", depth_px=6.0, color=S.HIGHLIGHT_AMBER)
    ax1.callout(
        target_data=(6500.0, 1250.0),
        box_data=(8850.0, 2600.0),
        text="衰退缺口",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        arrow_color_key="amber",
        font_size=11.8,
        pad_x=8.0,
        pad_y=5.0,
    )

    # --- Panel (b): Inflationary Gap (E0=8000 -> E1=7000, Potential GDP=7000) ---
    ax2.plot_curve([0.0, 10000.0], [0.0, 10000.0], color=S.PRIMARY_NAVY, width=2.8)
    _draw_45_arc(ax2, radius_px=38.0)
    ax2.plot_vline(7000.0, y_min=0.0, y_max=10200.0, color=S.ACCENT_TEAL, width=2.1, clip=False)
    pt2 = ax2.pt(7000.0, 10200.0)
    c.add_text(pt2[0], pt2[1] - 12.0, "潜在 GDP", font_size=11.8, color=S.ACCENT_TEAL, weight="700", anchor="middle")

    # AE0 = 3000 + 0.625 Y (E0 = 8000), AE1 = 2625 + 0.625 Y (E1 = 7000)
    ax2.plot_curve([0.0, 10000.0], [3000.0, 9250.0], color=S.DEMAND_BLUE_LIGHT, width=2.5, clip=False,
                   label="*AE*_{0}", label_at="end", label_offset=(6, -5), label_size=12.5)
    ax2.plot_curve([0.0, 10000.0], [2625.0, 8875.0], color=S.DEMAND_BLUE, width=2.8, clip=False,
                   label="*AE*_{1}", label_at="end", label_offset=(6, 6), label_size=12.5)
    ax2.shift_arrow(3400.0, 5050.0, 3400.0, 4780.0, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=1.9)
    ax2.shift_arrow(4000.0, 5425.0, 4000.0, 5155.0, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=1.9)

    ax2.drop_lines(8000.0, 8000.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax2.drop_lines(7000.0, 7000.0, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.35)
    ax2.point(8000.0, 8000.0, label="*E*_{0}", offset=(-10, -14), anchor="end", color=S.DEMAND_BLUE_LIGHT, radius=4.8, font_size=12.5, label_color=S.PRIMARY_NAVY)
    ax2.point(7000.0, 7000.0, label="*E*_{1}", offset=(8, 14), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    # Inflationary gap shading & bracket (7000 to 8000)
    ax2.shade_polygon([(7000.0, 0.0), (8000.0, 0.0), (8000.0, 1000.0), (7000.0, 1000.0)], color=S.SUPPLY_CRIMSON, opacity=0.16)
    ax2.bracket_x(7000.0, 8000.0, 950.0, "", direction="up", depth_px=6.0, color=S.SUPPLY_CRIMSON)
    ax2.callout(
        target_data=(7500.0, 1250.0),
        box_data=(4800.0, 2400.0),
        text="通货膨胀缺口",
        bg=S.PALETTE["crimson_pale"],
        border=S.SUPPLY_CRIMSON,
        text_color=S.SUPPLY_CRIMSON,
        arrow_color_key="crimson",
        font_size=11.8,
        pad_x=8.0,
        pad_y=5.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_026.svg")


# =============================================================================
# 10. Figure D10: The Multiplier Effect (CNX_Econ3e_C25_022)
# =============================================================================

def gen_fig_d10_multiplier_rounds() -> Path:
    c = S.EconCanvas(
        width=820,
        height=490,
        title="乘数效应",
        subtitle="初始 $100 政府支出引发多轮再消费（每轮国内再支出比例 53%），累计总支出增额收敛于 $213（乘数 = 2.13）",
    )
    ax = c.add_axes(
        118, 86, 636, 326,
        xlim=(0.0, 35.5),
        ylim=(0.0, 260.0),
        xlabel="支出轮次",
        ylabel="总支出累计增额（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 5, 10, 15, 20, 25, 30, 35],
        y_ticks=[0, 50, 100, 150, 200, 250],
        ylabel_pos="left", ylabel_offset_x=-58.0,
        xlabel_offset_y=38.0, origin_label=None,
    )

    # Asymptote at 100 / (1 - 0.53) = 212.77
    asym = 100.0 / 0.47
    ax.plot_hline(asym, x_min=0.0, x_max=35.0, color=S.HIGHLIGHT_AMBER, width=1.6, dash="6,4")

    # Compute exact cumulative values for rounds 0..30
    xs = [0.0]
    ys = [0.0]
    cum = 0.0
    for r in range(1, 31):
        cum += 100.0 * (0.53 ** (r - 1))
        xs.append(float(r))
        ys.append(cum)

    ax.plot_curve(xs, ys, color=S.DEMAND_BLUE, width=2.5)
    for x, y in zip(xs[1:], ys[1:]):
        ax.point(x, y, color=S.DEMAND_BLUE, radius=3.8)

    # Key annotations
    ax.callout(
        target_data=(1.1, 100.0),
        box_data=(8.0, 82.0),
        text="第 1 轮：+$100\n第 2 轮：+$53（累计 $153）\n第 3 轮：+$28.09（累计 $181.09）",
        bg=S.PALETTE["blue_pale"],
        border=S.DEMAND_BLUE,
        text_color=S.PRIMARY_NAVY,
        arrow_color_key="blue",
        font_size=11.2,
        pad_x=10.0,
        pad_y=6.0,
    )
    ax.callout(
        target_data=(22.0, asym),
        box_data=(24.0, 152.0),
        text="收敛极限 ≈ $213\n支出乘数 = $213 / $100 = 2.13",
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        arrow_color_key="amber",
        font_size=11.5,
        pad_x=10.0,
        pad_y=6.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_022.svg")


# =============================================================================
# 11. Figure D11: Multiplier Effect in Expenditure-Output Model (C25_023)
# =============================================================================

def gen_fig_d11_multiplier_ae() -> Path:
    c = S.EconCanvas(
        width=770,
        height=575,
        title="支出—产出模型中的乘数效应",
        subtitle="总支出向上平移 ΔAE = $47，经乘数（2.13）放大后使均衡实际 GDP 增加 ΔY = $100，消除衰退缺口",
    )
    # Square plot box for exact 45-degree line
    ax = c.add_axes(
        126, 104, 396, 396,
        xlim=(0.0, 1040.0),
        ylim=(0.0, 1040.0),
        xlabel="实际 GDP（十亿不变美元）",
        ylabel="总支出（美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 200, 400, 600, 700, 800, 1000],
        y_ticks=[0, 200, 400, 600, 700, 800, 1000],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"{int(v):,}",
        ylabel_pos="left", ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0, tick_font_size=10.5, origin_label=None,
    )

    # 45-degree line
    ax.plot_curve([0.0, 1020.0], [0.0, 1020.0], color=S.PRIMARY_NAVY, width=2.9)
    _draw_45_arc(ax, radius_px=42.0)

    # Potential GDP at 800
    ax.plot_vline(800.0, y_min=0.0, y_max=1040.0, color=S.ACCENT_TEAL, width=2.2, clip=False)
    p_top = ax.pt(800.0, 1040.0)
    c.add_text(p_top[0], p_top[1] - 14.0, "潜在 GDP（$800）", font_size=12.5, color=S.ACCENT_TEAL, weight="700", anchor="middle")

    # Exact AE0 = 329 + 0.53 Y (crosses 45° at 700), AE1 = 376 + 0.53 Y (crosses 45° at 800)
    # Vertical shift = +47; horizontal shift = +100 -> multiplier = 100/47 = 2.13!
    ax.plot_curve(
        [0.0, 1020.0], [329.0, 329.0 + 0.53 * 1020.0],
        color=S.DEMAND_BLUE_LIGHT, width=2.6, clip=False,
        label="*AE*_{0}", label_at="end", label_offset=(8, 6), label_size=13.0,
    )
    ax.plot_curve(
        [0.0, 1020.0], [376.0, 376.0 + 0.53 * 1020.0],
        color=S.DEMAND_BLUE, width=2.9, clip=False,
        label="*AE*_{1}", label_at="end", label_offset=(8, -6), label_size=13.0,
    )

    # Upward shift arrows between AE0 and AE1
    ax.shift_arrow(320.0, 329.0 + 0.53 * 320.0 + 6.0, 320.0, 376.0 + 0.53 * 320.0 - 4.0,
                   color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9)
    ax.shift_arrow(380.0, 329.0 + 0.53 * 380.0 + 6.0, 380.0, 376.0 + 0.53 * 380.0 - 4.0,
                   color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9)
    ax.text(280.0, 565.0, "Δ*AE* = +$47", font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="end")

    # Dashed guides for E0(700, 700) and E1(800, 800)
    ax.drop_lines(700.0, 700.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax.drop_lines(800.0, 800.0, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    ax.point(700.0, 700.0, label="*E*_{0}", offset=(9, 14), anchor="start", color=S.DEMAND_BLUE_LIGHT, radius=5.0, font_size=13.0, label_color=S.PRIMARY_NAVY)
    ax.point(800.0, 800.0, label="*E*_{1}", offset=(-10, -14), anchor="end", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)

    # Recessionary gap shading & callout (700 to 800)
    ax.shade_polygon([(700.0, 0.0), (800.0, 0.0), (800.0, 120.0), (700.0, 120.0)], color=S.HIGHLIGHT_AMBER, opacity=0.18)
    ax.bracket_x(700.0, 800.0, 115.0, "", direction="up", depth_px=6.0, color=S.HIGHLIGHT_AMBER)
    c.add_callout(
        734, 372,
        "衰退缺口\nΔ*Y* = +$100\n（远大于 Δ*AE* = +$47）",
        target=ax.pt(750.0, 145.0),
        bg=S.PALETTE["amber_pale"],
        border=S.HIGHLIGHT_AMBER,
        text_color=S.TEXT_DARK,
        arrow_color_key="amber",
        font_size=11.5,
        pad_x=10.0,
        pad_y=6.0,
        anchor="right",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C25_023.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_d1_ae_diagram(),
        gen_fig_d2_consumption(),
        gen_fig_d3_investment(),
        gen_fig_d4_government(),
        gen_fig_d5_consumption_tax(),
        gen_fig_d6_export_import(),
        gen_fig_d7_keynesian_cross(),
        gen_fig_d8_equilibrium(),
        gen_fig_d9_gaps(),
        gen_fig_d10_multiplier_rounds(),
        gen_fig_d11_multiplier_ae(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
