# -*- coding: utf-8 -*-
"""
Chapter 30 (Government Budgets and Fiscal Policy)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 4 Chapter 30 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C30_009.svg  (Figure 30.10: A Healthy, Growing Economy)
  2. CNX_Econ3e_C30_010.svg  (Figure 30.11: Expansionary Fiscal Policy)
  3. CNX_Econ3e_C30_011.svg  (Figure 30.12: A Contractionary Fiscal Policy)
  4. CNX_Econ3e_C30_013.svg  (Figure 30.14: Fiscal Policy and Interest Rates)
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
# 1. Figure 30.10: A Healthy, Growing Economy (CNX_Econ3e_C30_009)
# =============================================================================

def gen_fig_30_10_healthy_growing_economy() -> Path:
    c = S.EconCanvas(
        width=820,
        height=550,
        title="健康增长的经济",
        subtitle="总供给（*SRAS*, *LRAS*）与总需求（*AD*）逐年同步右移，均衡沿 *E*_{0} → *E*_{1} → *E*_{2} 演进，产出保持在潜在 GDP 且通胀温和",
    )
    ax = c.add_axes(
        104, 96, 656, 362,
        xlim=(188.0, 221.0),
        ylim=(82.0, 107.0),
        xlabel="实际产出（不变美元）",
        ylabel="价格水平（基年 = 100）",
    )
    ax.draw_axes(
        x_ticks=[200, 206, 212],
        y_ticks=[90, 92, 94],
        grid=False,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )

    # Three equilibria: E0=(200, 90), E1=(206, 92), E2=(212, 94)
    equilibria = [
        (200.0, 90.0, "0", 85.4, 191.2, 204.5, 192.2, 209.6),
        (206.0, 92.0, "1", 84.2, 195.2, 209.2, 196.8, 214.8),
        (212.0, 94.0, "2", 83.2, 199.8, 213.8, 202.2, 219.8),
    ]

    lras_colors = [S.ACCENT_TEAL, S.ACCENT_TEAL, S.ACCENT_TEAL]
    sras_colors = [S.SUPPLY_CRIMSON_LIGHT, "#D45245", S.SUPPLY_CRIMSON]
    ad_colors = [S.DEMAND_BLUE_LIGHT, "#2B8AC6", S.DEMAND_BLUE]

    for idx, (ex, ey, sub, y_base, sx0, sx1, dx0, dx1) in enumerate(equilibria):
        # Horizontal dashed guide to Y-axis
        ax.drop_lines(
            ex, ey, to_x=False, to_y=True,
            color=S.ACCENT_PURPLE, dash="5,4", width=1.45,
        )
        # Vertical LRAS
        ax.plot_vline(
            ex, 82.0, 105.5,
            color=lras_colors[idx], width=2.1,
            label=f"LRAS_{{{sub}}}", label_at="end", label_offset=(0.0, -12.0),
            label_anchor="middle", label_size=12.5,
        )

        # SRAS curve passing strictly through (ex, ey)
        A_s = ey - y_base
        k_s = 0.295 if idx == 0 else (0.32 if idx == 1 else 0.36)

        def make_sras(xc: float, yb: float, amp: float, kk: float):
            return lambda x: yb + amp * math.exp(kk * (x - xc))

        s_fn = make_sras(ex, y_base, A_s, k_s)
        ax.plot_function(
            s_fn, sx0, sx1, n=90,
            color=sras_colors[idx], width=2.6 if idx < 2 else 2.9,
            label=f"SRAS_{{{sub}}}", label_at="start",
            label_offset=(-8.0, 2.0), label_anchor="end",
            label_size=12.5, label_color=S.SUPPLY_CRIMSON,
        )

        # AD curve passing strictly through (ex, ey)
        def make_ad(xc: float, yc: float):
            return lambda x: (yc - 7.0) + 7.0 * math.exp(-0.125 * (x - xc))

        d_fn = make_ad(ex, ey)
        ax.plot_function(
            d_fn, dx0, dx1, n=90,
            color=ad_colors[idx], width=2.6 if idx < 2 else 2.9,
            label=f"*AD*_{{{sub}}}", label_at="end",
            label_offset=(4.0, 12.0), label_anchor="middle",
            label_size=13.0, label_color=S.DEMAND_BLUE,
        )

    # Equilibrium points on top
    ax.point(200.0, 90.0, label="*E*_{0}", offset=(12.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax.point(206.0, 92.0, label="*E*_{1}", offset=(12.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.0)
    ax.point(212.0, 94.0, label="*E*_{2}", offset=(12.0, -4.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C30_009.svg")


# =============================================================================
# 2. Figure 30.11: Expansionary Fiscal Policy (CNX_Econ3e_C30_010)
# =============================================================================

def gen_fig_30_11_expansionary_fiscal() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="扩张性财政政策",
        subtitle="经济处于低于潜在 GDP 的衰退均衡 *E*_{0} 时，扩张性财政政策使总需求右移（*AD*_{0} → *AD*_{1}），推动产出回升至 *Y*_{1}",
    )
    ax = c.add_axes(
        104, 92, 616, 344,
        xlim=(0.0, 10.2),
        ylim=(0.0, 10.2),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-56.0, xlabel_offset_y=44.0,
    )

    y0_x, y1_x = 4.15, 6.0

    # Smooth SRAS_0 curve: flat at low GDP, curving up through E0 and E1
    def sras0(x: float) -> float:
        return 0.72 + 2.88 * math.exp(0.45 * (x - y1_x))

    p0 = sras0(y0_x)  # ~1.97
    p1 = sras0(y1_x)  # 3.60

    # AD curves passing cleanly through E0 and E1
    def ad0(x: float) -> float:
        return 0.05 + (p0 - 0.05) * math.exp(-0.42 * (x - y0_x))

    def ad1(x: float) -> float:
        return 1.35 + (p1 - 1.35) * math.exp(-0.36 * (x - y1_x))

    # Drop lines
    ax.drop_lines(
        y0_x, p0, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0), font_size=13.5,
    )
    ax.drop_lines(
        y1_x, p1, to_x=False, to_y=True,
        y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        y_label_offset=(-12.0, 0.0), font_size=13.5,
    )
    # X label Y1 directly beneath LRAS
    ax.text(y1_x, 0.0, "*Y*_{1}", font_size=13.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle", dy_px=18.0, halo=False)

    # LRAS vertical at Y1
    ax.plot_vline(
        y1_x, 0.0, 9.6,
        color=S.ACCENT_TEAL, width=2.6,
        label="LRAS", label_at="end", label_offset=(0.0, -12.0),
        label_anchor="middle", label_size=13.5,
    )

    # SRAS0
    ax.plot_function(
        sras0, 0.55, 8.45, n=120,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="SRAS_{0}", label_at="end", label_offset=(12.0, 4.0),
        label_anchor="start", label_size=13.5,
    )

    # AD0 & AD1
    ax.plot_function(
        ad0, 1.15, 6.45, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{0}", label_at="end", label_offset=(8.0, 2.0),
        label_anchor="start", label_size=13.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, 2.85, 8.20, n=100,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="end", label_offset=(8.0, 2.0),
        label_anchor="start", label_size=13.5,
    )

    # Shift arrow AD0 -> AD1
    ax.shift_arrow(2.25, 5.55, 3.85, 5.55, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.3)

    ax.point(y0_x, p0, label="*E*_{0}", offset=(4.0, -14.0), anchor="middle", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(y1_x, p1, label="*E*_{1}", offset=(14.0, 2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C30_010.svg")


# =============================================================================
# 3. Figure 30.12: A Contractionary Fiscal Policy (CNX_Econ3e_C30_011)
# =============================================================================

def gen_fig_30_12_contractionary_fiscal() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="紧缩性财政政策",
        subtitle="经济处于高于潜在 GDP 的过热均衡 *E*_{0} 时，紧缩性财政政策使总需求左移（*AD*_{0} → *AD*_{1}），抑制通胀并回归 *Y*_{1}",
    )
    ax = c.add_axes(
        104, 92, 616, 344,
        xlim=(0.0, 10.2),
        ylim=(0.0, 10.2),
        xlabel="实际 GDP",
        ylabel="价格水平",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-56.0, xlabel_offset_y=44.0,
    )

    y1_x = 5.45  # Potential GDP (LRAS)
    y0_x = 6.18  # Overheated initial GDP (> LRAS)

    # SRAS_0 flat on left, turning steeply upward near LRAS through E1 and E0
    def sras0(x: float) -> float:
        return 0.65 + 4.55 * math.exp(0.50 * (x - y1_x))

    p1 = sras0(y1_x)  # 5.20
    p0 = sras0(y0_x)  # ~7.20

    # AD1 passes through E1=(y1_x, p1); AD0 passes through E0=(y0_x, p0)
    def ad1(x: float) -> float:
        return 2.05 + (p1 - 2.05) * math.exp(-0.42 * (x - y1_x))

    def ad0(x: float) -> float:
        return 3.10 + (p0 - 3.10) * math.exp(-0.38 * (x - y0_x))

    # Drop lines
    ax.drop_lines(
        y0_x, p0, to_x=True, to_y=True,
        x_label="*Y*_{0}", y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0), font_size=13.5,
    )
    ax.drop_lines(
        y1_x, p1, to_x=False, to_y=True,
        y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        y_label_offset=(-12.0, 0.0), font_size=13.5,
    )
    ax.text(y1_x, 0.0, "*Y*_{1}", font_size=13.5, color=S.PRIMARY_NAVY, weight="700", anchor="middle", dy_px=18.0, halo=False)

    # LRAS vertical at Y1
    ax.plot_vline(
        y1_x, 0.0, 9.6,
        color=S.ACCENT_TEAL, width=2.6,
        label="LRAS", label_at="end", label_offset=(0.0, -12.0),
        label_anchor="middle", label_size=13.5,
    )

    # SRAS0
    ax.plot_function(
        sras0, 0.45, 6.65, n=120,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="SRAS_{0}", label_at="end", label_offset=(12.0, 4.0),
        label_anchor="start", label_size=13.5,
    )

    # AD0 & AD1
    ax.plot_function(
        ad0, 4.75, 9.20, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{0}", label_at="end", label_offset=(6.0, 12.0),
        label_anchor="middle", label_size=13.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, 3.85, 8.45, n=100,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="end", label_offset=(6.0, 12.0),
        label_anchor="middle", label_size=13.5,
    )

    # Leftward shift arrow AD0 -> AD1
    ax.shift_arrow(8.45, 4.55, 6.95, 4.55, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.3)

    ax.point(y0_x, p0, label="*E*_{0}", offset=(12.0, -2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(y1_x, p1, label="*E*_{1}", offset=(-12.0, 12.0), anchor="end", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C30_011.svg")


# =============================================================================
# 4. Figure 30.14: Fiscal Policy and Interest Rates (CNX_Econ3e_C30_013)
# =============================================================================

def gen_fig_30_14_fiscal_policy_interest_rates() -> Path:
    c = S.EconCanvas(
        width=820,
        height=550,
        title="财政政策与利率（金融资本市场）",
        subtitle="政府在金融资本市场借债使资金需求右移（*D*_{0} → *D*_{1}），均衡利率由 6% 升至 7%（挤出效应）",
    )
    ax = c.add_axes(
        96, 94, 668, 366,
        xlim=(0.0, 1440.0),
        ylim=(0.0, 11.2),
        xlabel="金融资本数量（十亿美元）",
        ylabel="利率（%）",
    )
    ax.draw_axes(
        x_ticks=[0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000],
        y_ticks=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        x_fmt=lambda v: f"{int(v):,}",
        grid=True,
        origin_label="0",
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=44.0,
        tick_font_size=11.0,
    )

    # Supply curve passing strictly through E0=(800, 6) and E1=(900, 7)
    k_s = math.log(6.8 / 5.8) / 100.0

    def supply(x: float) -> float:
        return 0.2 + 5.8 * math.exp(k_s * (x - 800.0))

    # Demand curves passing strictly through E0=(800, 6) and E1=(900, 7)
    def d0(x: float) -> float:
        u = x - 800.0
        return 6.0 - 0.0078 * u + 0.0000042 * (u * u)

    # Solve shift s so d0(900 - s) = 7.0 -> u = -120.49 -> s = 220.49
    s_shift = 220.49

    def d1(x: float) -> float:
        return d0(x - s_shift)

    # Drop lines for E0=(800, 6) and E1=(900, 7)
    ax.drop_lines(800.0, 6.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)
    ax.drop_lines(900.0, 7.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)

    # Supply curve
    ax.plot_function(
        supply, 240.0, 1045.0, n=100,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*", label_at="end", label_offset=(6.0, -10.0), label_size=14.0,
    )

    # Demand curves
    ax.plot_function(
        d0, 390.0, 1280.0, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(0.0, 14.0),
        label_anchor="middle", label_size=14.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        d1, 525.0, 1405.0, n=100,
        color=S.DEMAND_BLUE, width=3.0,
        label="*D*_{1}", label_at="end", label_offset=(-4.0, -14.0),
        label_anchor="middle", label_size=14.0,
    )

    # Shift arrow D0 -> D1 cleanly between the two curves at y = 4.4
    ax.shift_arrow(1055.0, 4.4, 1218.0, 4.4, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)

    ax.point(800.0, 6.0, label="*E*_{0}", offset=(-14.0, 12.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(900.0, 7.0, label="*E*_{1}", offset=(14.0, 2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    c.add_legend(
        110, 106,
        items=[
            {"label": "*S*：金融资本供给", "kind": "line", "color": S.SUPPLY_CRIMSON},
            {"label": "*D*_{0}：初始资金需求", "kind": "line", "color": S.DEMAND_BLUE_LIGHT},
            {"label": "*D*_{1}：政府借债后需求", "kind": "line", "color": S.DEMAND_BLUE},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C30_013.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_30_10_healthy_growing_economy(),
        gen_fig_30_11_expansionary_fiscal(),
        gen_fig_30_12_contractionary_fiscal(),
        gen_fig_30_14_fiscal_policy_interest_rates(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
