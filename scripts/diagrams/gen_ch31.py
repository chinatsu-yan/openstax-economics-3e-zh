# -*- coding: utf-8 -*-
"""
Chapter 31 (The Impacts of Government Borrowing)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates both Chapter 31 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C31_008.svg  (Figure 31.5: Budget Deficits and Exchange Rates)
  2. CNX_Econ3e_C31_004.svg  (Figure 31.8: Budget Deficits and Interest Rates)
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
# 1. Figure 31.5: Budget Deficits and Exchange Rates (CNX_Econ3e_C31_008)
# =============================================================================

def gen_fig_31_5_deficits_exchange_rates() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="预算赤字与汇率",
        subtitle="外国投资者购买美国国债推升美元需求（*D*_{0} → *D*_{1}）并减少美元供给（*S*_{0} → *S*_{1}），美元由 0.9 升值至 1.05 欧元/美元",
    )
    ax = c.add_axes(
        104, 92, 616, 344,
        xlim=(50.0, 162.0),
        ylim=(0.55, 1.46),
        xlabel="美元日交易量（十亿美元 / 日）",
        ylabel="汇率（欧元 / 美元）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-58.0, xlabel_offset_y=44.0,
    )

    # Supply curves passing strictly through E0=(100, 0.90) and E1=(100, 1.05)
    def s0(x: float) -> float:
        return 0.45 + 0.45 * math.exp(0.028 * (x - 100.0))

    def s1(x: float) -> float:
        return 0.55 + 0.50 * math.exp(0.028 * (x - 100.0))

    # Demand curves passing strictly through E0=(100, 0.90) and E1=(100, 1.05)
    def d0(x: float) -> float:
        return 0.48 + 0.42 * math.exp(-0.0175 * (x - 100.0))

    def d1(x: float) -> float:
        return 0.62 + 0.43 * math.exp(-0.0175 * (x - 100.0))

    # Drop lines
    ax.drop_lines(
        100.0, 1.05, to_x=True, to_y=True,
        x_label="100", y_label="1.05",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0), font_size=13.0,
    )
    ax.drop_lines(
        100.0, 0.90, to_x=False, to_y=True,
        y_label="0.9",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        y_label_offset=(-12.0, 0.0), font_size=13.0,
    )

    # Supply curves
    ax.plot_function(
        s0, 74.0, 121.5, n=90,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*S*_{0}", label_at="end", label_offset=(6.0, -8.0),
        label_size=13.5, label_color=S.SUPPLY_CRIMSON,
    )
    ax.plot_function(
        s1, 68.0, 114.5, n=90,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*_{1}", label_at="end", label_offset=(-4.0, -11.0),
        label_anchor="middle", label_size=13.5,
    )

    # Demand curves
    ax.plot_function(
        d0, 58.0, 148.0, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(8.0, 4.0),
        label_size=13.5, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        d1, 66.0, 155.0, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(8.0, 2.0), label_size=13.5,
    )

    # Shift arrows matching original
    ax.shift_arrow(117.5, 1.24, 110.2, 1.24, color=S.SUPPLY_CRIMSON, arrow_key="crimson", width=2.0)
    ax.shift_arrow(127.0, 0.78, 149.0, 0.78, color=S.DEMAND_BLUE, arrow_key="blue", width=2.1)

    ax.point(100.0, 0.90, label="*E*_{0}", offset=(12.0, 2.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(100.0, 1.05, label="*E*_{1}", offset=(12.0, -2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.2, font_size=13.5)

    c.add_legend(
        118, 368,
        items=[
            {"label": "*D*_{0} → *D*_{1}：美元需求增加", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "*S*_{0} → *S*_{1}：美元供给减少", "kind": "line", "color": S.SUPPLY_CRIMSON},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C31_008.svg")


# =============================================================================
# 2. Figure 31.8: Budget Deficits and Interest Rates (CNX_Econ3e_C31_004)
# =============================================================================

def gen_fig_31_8_deficits_interest_rates() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="预算赤字与利率",
        subtitle="政府借债增加使金融资本需求右移（*D*_{0} → *D*_{1}），均衡利率由 5% 升至 6%，从而可能挤出私人投资",
    )
    ax = c.add_axes(
        104, 92, 616, 344,
        xlim=(13.5, 27.5),
        ylim=(1.5, 9.8),
        xlabel="金融资本数量（占 GDP 百分比）",
        ylabel="利率（%）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-54.0, xlabel_offset_y=44.0,
    )

    # Supply S0 passing strictly through E0=(20, 5) and E1=(21, 6)
    k_s = math.log(5.0 / 4.0)

    def s0(x: float) -> float:
        return 1.0 + 4.0 * math.exp(k_s * (x - 20.0))

    # Demand D0 passing through E0=(20, 5) and D1 shifted right passing through E1=(21, 6)
    k_d = 0.185

    def d0(x: float) -> float:
        return 1.0 + 4.0 * math.exp(-k_d * (x - 20.0))

    s_shift = 1.0 + math.log(5.0 / 4.0) / k_d

    def d1(x: float) -> float:
        return d0(x - s_shift)

    # Drop lines
    ax.drop_lines(
        20.0, 5.0, to_x=True, to_y=True,
        x_label="20", y_label="5",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0), font_size=13.0,
    )
    ax.drop_lines(
        21.0, 6.0, to_x=True, to_y=True,
        x_label="21", y_label="6",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0), font_size=13.0,
    )

    # Curves
    ax.plot_function(
        s0, 15.6, 23.25, n=100,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*_{0}", label_at="end", label_offset=(10.0, -4.0), label_size=14.0,
    )
    ax.plot_function(
        d0, 16.4, 24.5, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(8.0, 4.0),
        label_size=14.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        d1, 17.7, 25.8, n=100,
        color=S.DEMAND_BLUE, width=3.0,
        label="*D*_{1}", label_at="end", label_offset=(8.0, 4.0), label_size=14.0,
    )

    # Shift arrow D0 -> D1 cleanly between D0 (x~22.2) and D1 (x~24.4) at y = 3.65
    ax.shift_arrow(22.55, 3.65, 24.05, 3.65, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)

    ax.point(20.0, 5.0, label="*E*_{0}", offset=(12.0, 4.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(21.0, 6.0, label="*E*_{1}", offset=(12.0, 0.0), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    c.add_legend(
        118, 368,
        items=[
            {"label": "*S*_{0}：金融资本供给", "kind": "line", "color": S.SUPPLY_CRIMSON},
            {"label": "*D*_{0} → *D*_{1}：政府借债推升资金需求", "kind": "line", "color": S.DEMAND_BLUE},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C31_004.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_31_5_deficits_exchange_rates(),
        gen_fig_31_8_deficits_interest_rates(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
