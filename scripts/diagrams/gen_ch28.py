# -*- coding: utf-8 -*-
"""
Chapter 28 (Monetary Policy and Bank Regulation)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 3 Chapter 28 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C28_002.svg   (Figure 28.5: Monetary Policy and Interest Rates)
  2. CNX_Econv1-2_C28_08.svg  (Figure 28.6: Expansionary or Contractionary Monetary Policy)
  3. CNX_Econ3e_C28_009.svg   (Figure 28.10: Monetary Policy in a Neoclassical Model)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Callable, List

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
MEDIA_ZH = PROJECT_ROOT / "media_zh"
sys.path.insert(0, str(SCRIPT_DIR))

import style as S


def _solve_x(
    f1: Callable[[float], float],
    f2: Callable[[float], float],
    lo: float,
    hi: float,
) -> float:
    v_lo = f1(lo) - f2(lo)
    for _ in range(70):
        mid = (lo + hi) / 2.0
        v_mid = f1(mid) - f2(mid)
        if (v_lo > 0 and v_mid > 0) or (v_lo < 0 and v_mid < 0):
            lo = mid
            v_lo = v_mid
        else:
            hi = mid
    return (lo + hi) / 2.0


# =============================================================================
# 1. Figure 28.5: Monetary Policy and Interest Rates (CNX_Econ3e_C28_002)
# =============================================================================

def gen_fig_28_5_monetary_policy_interest_rates() -> Path:
    c = S.EconCanvas(
        width=800,
        height=540,
        title="货币政策与利率",
        subtitle="扩张性货币政策使可贷资金供给右移（*S*_{0} → *S*_{1}），利率由 8% 降至 6%；紧缩性货币政策使其左移（*S*_{0} → *S*_{2}），利率升至 10%",
    )
    ax = c.add_axes(
        98, 92, 640, 360,
        xlim=(0.0, 18.0),
        ylim=(0.0, 14.2),
        xlabel="可贷资金数量（十亿美元）",
        ylabel="利率",
    )
    ax.draw_axes(
        x_ticks=[0, 2, 4, 6, 8, 10, 12, 14, 16],
        y_ticks=[2, 4, 6, 8, 10, 12],
        y_fmt=lambda v: f"{int(v)}%",
        grid=True,
        origin_label="0",
        ylabel_pos="left",
        ylabel_offset_x=-58.0,
        xlabel_offset_y=44.0,
    )

    # Exact demand curve passing through E2=(8,10), E0=(10,8), E1=(14,6):
    # y = 2 + 48 / (x - 2)
    def demand(x: float) -> float:
        return 2.0 + 48.0 / (x - 2.0)

    slope = 1.55

    def s0(x: float) -> float:
        return 8.0 + slope * (x - 10.0)

    def s1(x: float) -> float:
        return 6.0 + slope * (x - 14.0)

    def s2(x: float) -> float:
        return 10.0 + slope * (x - 8.0)

    # Drop lines for E2 (8, 10%), E0 (10, 8%), E1 (14, 6%)
    for (ex, ey) in [(8.0, 10.0), (10.0, 8.0), (14.0, 6.0)]:
        ax.drop_lines(
            ex, ey, to_x=True, to_y=True,
            color=S.ACCENT_PURPLE, dash="5,4", width=1.45,
        )

    # Supply curves
    ax.plot_function(
        s2, 4.8, 9.9, n=60,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{2}", label_at="start", label_offset=(-10.0, 10.0),
        label_anchor="end", label_size=14.0,
    )
    ax.plot_function(
        s0, 6.8, 13.3, n=60,
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.7,
        label="*S*_{0}", label_at="start", label_offset=(-8.0, 10.0),
        label_anchor="end", label_size=14.0, label_color=S.SUPPLY_CRIMSON,
    )
    ax.plot_function(
        s1, 11.0, 17.4, n=60,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{1}", label_at="start", label_offset=(-8.0, 10.0),
        label_anchor="end", label_size=14.0,
    )

    # Demand curve
    ax.plot_function(
        demand, 6.3, 17.3, n=120,
        color=S.DEMAND_BLUE, width=3.0,
        label="*D*", label_at="end", label_offset=(6.0, 12.0),
        label_anchor="middle", label_size=14.5,
    )

    # Shift arrows & policy annotations
    ax.shift_arrow(
        12.55, 12.25, 10.25, 12.25,
        color=S.PRIMARY_NAVY, arrow_key="navy", width=2.1,
        label="紧缩性货币政策",
        label_offset=(4.0, -17.0), anchor="middle", font_size=12.5,
    )
    ax.shift_arrow(
        11.8, 10.1, 16.0, 10.1,
        color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2,
        label="扩张性货币政策",
        label_offset=(6.0, -17.0), anchor="middle", font_size=12.5,
    )

    # Equilibrium points
    ax.point(8.0, 10.0, label="*E*_{2}", offset=(11.0, -4.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)
    ax.point(10.0, 8.0, label="*E*_{0}", offset=(11.0, -3.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(14.0, 6.0, label="*E*_{1}", offset=(11.0, -6.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.2, font_size=13.5)

    c.add_legend(
        112, 104,
        items=[
            {"label": "*D*：可贷资金需求", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "*S*_{0}：初始供给", "kind": "line", "color": S.SUPPLY_CRIMSON_LIGHT},
            {"label": "*S*_{1}, *S*_{2}：政策后供给", "kind": "line", "color": S.SUPPLY_CRIMSON},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C28_002.svg")


# =============================================================================
# 2. Figure 28.6: Expansionary or Contractionary Monetary Policy
# (CNX_Econv1-2_C28_08)
# =============================================================================

def gen_fig_28_6_expansionary_contractionary_mp() -> Path:
    c = S.EconCanvas(
        width=1040,
        height=550,
        title="扩张性与紧缩性货币政策（AD/AS 模型）",
        subtitle="扩张性政策将衰退中的产出推回潜在 GDP（a）；紧缩性政策抑制过热经济中的通胀压力（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=88, margin_right=36,
        margin_top=108, margin_bottom=82,
        h_gap=96,
    )

    # Shared SRAS curve: flat at low output, passing through (600, ~90.4), (700, 100), (746, 110), steep near 785
    def sras(x: float) -> float:
        return 85.6 + 14.4 * math.exp(0.0115 * (x - 700.0))

    # Downward-sloping convex AD template anchored at (700, 100)
    k_ad = 0.0096

    def make_ad(x_shift: float) -> Callable[[float], float]:
        def fn(x: float) -> float:
            return 80.0 + 20.0 * math.exp(-k_ad * ((x - x_shift) - 700.0))
        return fn

    # Calibrate shifts so:
    # - AD_potential passes through (700, 100) -> x_shift = 0.0
    # - AD_recession passes through (600, sras(600))
    y_600 = sras(600.0)  # ~90.16
    xs_rec = 600.0 - 700.0 + math.log((y_600 - 80.0) / 20.0) / k_ad
    ad_rec = make_ad(xs_rec)
    ad_pot = make_ad(0.0)

    # - AD_boom passes through (x_boom, 110) where sras(x_boom) = 110
    x_boom = _solve_x(sras, lambda _: 110.0, 700.0, 780.0)  # ~745.8
    xs_boom = x_boom - 700.0 + math.log((110.0 - 80.0) / 20.0) / k_ad
    ad_boom = make_ad(xs_boom)

    # --- Panel (a): Expansionary monetary policy ---
    ax1 = c.add_axes(
        *boxes[0],
        xlim=(400.0, 845.0),
        ylim=(80.0, 138.0),
        xlabel="实际产出（不变美元）",
        ylabel="价格水平（基年 = 100）",
        panel_title="(a) 扩张性货币政策",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=[400, 500, 600, 700, 800],
        y_ticks=[80, 90, 100, 110, 120],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=44.0,
    )

    # LRAS vertical at 700
    ax1.plot_vline(
        700.0, 80.0, 136.0,
        color=S.ACCENT_TEAL, width=2.4,
        label="LRAS", label_at="end", label_offset=(0.0, -11.0),
        label_anchor="middle", label_size=12.5,
    )
    # SRAS
    ax1.plot_function(
        sras, 420.0, 795.0, n=120,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="SRAS", label_at="end", label_offset=(-4.0, -10.0),
        label_anchor="middle", label_size=12.5,
    )
    # AD0 (recession) & AD1 (potential)
    ax1.plot_function(
        ad_rec, 440.0, 745.0, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{0}", label_at="end", label_offset=(6.0, 4.0),
        label_anchor="start", label_size=13.0, label_color=S.DEMAND_BLUE,
    )
    ax1.plot_function(
        ad_pot, 592.0, 832.0, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*_{1}", label_at="end", label_offset=(-6.0, 14.0),
        label_anchor="middle", label_size=13.0,
    )

    # Drop lines for E0 (600, y_600) and E1 (700, 100)
    ax1.drop_lines(600.0, y_600, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax1.drop_lines(700.0, 100.0, to_x=False, to_y=True, color=S.DEMAND_BLUE_LIGHT, dash="5,4", width=1.4)

    # Shift arrow AD0 -> AD1 cleanly spanning between the two curves at y=116
    ax1.shift_arrow(495.0, 116.0, 615.0, 116.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)

    ax1.point(600.0, y_600, label="*E*_{0}", offset=(8.0, -11.0), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax1.point(700.0, 100.0, label="*E*_{1}", offset=(12.0, 2.0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    # --- Panel (b): Contractionary monetary policy ---
    ax2 = c.add_axes(
        *boxes[1],
        xlim=(400.0, 845.0),
        ylim=(80.0, 138.0),
        xlabel="实际产出（不变美元）",
        ylabel="价格水平（基年 = 100）",
        panel_title="(b) 紧缩性货币政策",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=[400, 500, 600, 700, 800],
        y_ticks=[80, 90, 100, 110, 120],
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=44.0,
    )

    ax2.plot_vline(
        700.0, 80.0, 136.0,
        color=S.ACCENT_TEAL, width=2.4,
        label="LRAS", label_at="end", label_offset=(0.0, -11.0),
        label_anchor="middle", label_size=12.5,
    )
    ax2.plot_function(
        sras, 420.0, 795.0, n=120,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="SRAS", label_at="end", label_offset=(-4.0, -10.0),
        label_anchor="middle", label_size=12.5,
    )
    # AD0 (inflationary boom) & AD1 (back to potential)
    ax2.plot_function(
        ad_boom, 675.0, 836.0, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*AD*_{0}", label_at="end", label_offset=(-12.0, 15.0),
        label_anchor="middle", label_size=13.0, label_color=S.DEMAND_BLUE,
    )
    ax2.plot_function(
        ad_pot, 592.0, 832.0, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*AD*_{1}", label_at="end", label_offset=(-10.0, 14.0),
        label_anchor="middle", label_size=13.0,
    )

    ax2.drop_lines(x_boom, 110.0, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)
    ax2.drop_lines(700.0, 100.0, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    # Shift arrow AD0 -> AD1 (leftward, cleanly between AD0 at x~712 and AD1 at x~624 at y=121)
    ax2.shift_arrow(696.0, 121.0, 636.0, 121.0, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)

    ax2.point(x_boom, 110.0, label="*E*_{0}", offset=(11.0, -4.0), anchor="start", color=S.PRIMARY_NAVY, radius=4.8, font_size=12.5)
    ax2.point(700.0, 100.0, label="*E*_{1}", offset=(11.0, 13.0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econv1-2_C28_08.svg")


# =============================================================================
# 3. Figure 28.10: Monetary Policy in a Neoclassical Model (CNX_Econ3e_C28_009)
# =============================================================================

def gen_fig_28_10_neoclassical_mp() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="新古典模型中的货币政策",
        subtitle="在新古典主义视角下，扩张性货币政策使总需求右移（*AD*_{0} → *AD*_{1}），长期仅推高价格水平（*P*_{0} → *P*_{1}）而不改变产出",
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
        ylabel_pos="left", ylabel_offset_x=-56.0, xlabel_offset_y=42.0,
    )

    x_lras = 6.0
    p0 = 3.8
    p1 = 6.5

    def ad0(x: float) -> float:
        return p0 - 0.72 * (x - x_lras)

    def ad1(x: float) -> float:
        return p1 - 0.72 * (x - x_lras)

    # Horizontal dashed guides for P0 and P1
    ax.drop_lines(
        x_lras, p0, to_x=False, to_y=True,
        y_label="*P*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.55,
        y_label_offset=(-12.0, 0.0), font_size=13.5,
    )
    ax.drop_lines(
        x_lras, p1, to_x=False, to_y=True,
        y_label="*P*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.55,
        y_label_offset=(-12.0, 0.0), font_size=13.5,
    )

    # LRAS vertical line
    ax.plot_vline(
        x_lras, 0.0, 9.5,
        color=S.ACCENT_TEAL, width=2.8,
        label="LRAS", label_at="end", label_offset=(0.0, -13.0),
        label_anchor="middle", label_size=14.0,
    )

    # AD0 and AD1 lines
    ax.plot_function(
        ad0, 0.55, 9.1, n=60,
        color=S.DEMAND_BLUE_LIGHT, width=2.7,
        label="*AD*_{0}", label_at="end", label_offset=(10.0, 6.0),
        label_anchor="start", label_size=14.0, label_color=S.DEMAND_BLUE,
    )
    ax.plot_function(
        ad1, 1.3, 9.75, n=60,
        color=S.DEMAND_BLUE, width=3.0,
        label="*AD*_{1}", label_at="end", label_offset=(4.0, 14.0),
        label_anchor="middle", label_size=14.0,
    )

    # Two rightward shift arrows matching original diagram
    ax.shift_arrow(1.15, 7.85, 3.65, 7.85, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)
    ax.shift_arrow(6.75, 3.65, 9.15, 3.65, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2)

    # Equilibrium points
    ax.point(x_lras, p0, label="*E*_{0}", offset=(11.0, -12.0), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(x_lras, p1, label="*E*_{1}", offset=(11.0, -12.0), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    c.add_legend(
        118, 366,
        items=[
            {"label": "LRAS：长期总供给（潜在 GDP）", "kind": "line", "color": S.ACCENT_TEAL},
            {"label": "*AD*_{0} → *AD*_{1}：扩张性货币政策", "kind": "line", "color": S.DEMAND_BLUE},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C28_009.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_28_5_monetary_policy_interest_rates(),
        gen_fig_28_6_expansionary_contractionary_mp(),
        gen_fig_28_10_neoclassical_mp(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
