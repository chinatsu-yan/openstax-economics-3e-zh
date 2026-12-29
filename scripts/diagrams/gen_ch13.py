# -*- coding: utf-8 -*-
"""
Chapter 13 (Positive Externalities and Public Goods)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates both Chapter 13 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C13_002.svg  (Figure 13.2: Positive Externalities and Technology)
  2. CNX_Econ3e_C13_004.svg  (Figure 13.3: The Market for Flu Shots with Spillover Benefits)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import List, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
MEDIA_ZH = PROJECT_ROOT / "media_zh"
sys.path.insert(0, str(SCRIPT_DIR))

import style as S


def _curly_brace_path(
    p1: Tuple[float, float],
    p2: Tuple[float, float],
    height: float = 12.0,
    side: float = 1.0,
) -> str:
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return ""
    ux, uy = dx / L, dy / L
    nx, ny = -uy * side, ux * side

    def pt(t: float, n: float) -> Tuple[float, float]:
        return (x1 + dx * t + nx * n, y1 + dy * t + ny * n)

    a0 = pt(0.0, 0.0)
    a1 = pt(0.06, height * 0.45)
    a2 = pt(0.18, height * 0.45)
    m1 = pt(0.42, height * 0.48)
    tip = pt(0.50, height)
    m2 = pt(0.58, height * 0.48)
    b2 = pt(0.82, height * 0.45)
    b1 = pt(0.94, height * 0.45)
    b0 = pt(1.0, 0.0)
    return (
        f"M {a0[0]:.1f},{a0[1]:.1f} "
        f"Q {a1[0]:.1f},{a1[1]:.1f} {a2[0]:.1f},{a2[1]:.1f} "
        f"L {m1[0]:.1f},{m1[1]:.1f} "
        f"Q {pt(0.49, height * 0.50)[0]:.1f},{pt(0.49, height * 0.50)[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} "
        f"Q {pt(0.51, height * 0.50)[0]:.1f},{pt(0.51, height * 0.50)[1]:.1f} {m2[0]:.1f},{m2[1]:.1f} "
        f"L {b2[0]:.1f},{b2[1]:.1f} "
        f"Q {b1[0]:.1f},{b1[1]:.1f} {b0[0]:.1f},{b0[1]:.1f}"
    )


# =============================================================================
# 1. Figure 13.2: Positive Externalities and Technology (CNX_Econ3e_C13_002)
# =============================================================================

def gen_fig_13_2_tech_externalities() -> Path:
    c = S.EconCanvas(
        width=820,
        height=520,
        title="正外部性与技术创新",
        subtitle="当借贷利率为 8% 时，仅计入私人收益的研发投资为 3,000 万美元（*E*_{0}）；计入社会溢出收益后最优投资为 5,200 万美元（*E*_{1}）",
    )
    ax = c.add_axes(
        96, 86, 668, 360,
        xlim=(0, 98),
        ylim=(0, 12.2),
        xlabel="金融资本数量（百万美元）",
        ylabel="收益率",
    )
    ax.draw_axes(
        x_ticks=[15, 30, 45, 60, 75, 90],
        y_ticks=[2, 4, 6, 8, 10],
        x_fmt=lambda v: f"${int(v)}",
        y_fmt=lambda v: f"{int(v)}%",
        grid=True,
        origin_label="0",
        ylabel_pos="left",
        ylabel_offset_x=-54.0,
        xlabel_offset_y=42.0,
        tick_font_size=11.0,
    )

    # Exact Table 13.1 data points
    d_priv_pts = [(26, 10), (30, 8), (38, 6), (52, 4), (72, 2)]
    d_soc_pts = [(44, 10), (52, 8), (62, 6), (72, 4), (84, 2)]

    # Extended curves for smooth textbook ends
    d_priv_ext = [(24.5, 10.9)] + d_priv_pts + [(78, 1.5)]
    d_soc_ext = [(40.5, 10.9)] + d_soc_pts + [(88.5, 1.4)]

    # Horizontal supply line S at 8% borrowing cost
    ax.plot_hline(
        8.0, x_min=0.0, x_max=66.0,
        color=S.SUPPLY_CRIMSON, width=2.7,
        label="*S*", label_at="end", label_offset=(10, 0), label_size=14.5,
    )

    # Dashed equilibrium drop lines for E0 ($30M) and E1 ($52M)
    ax.drop_lines(30, 8, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.5)
    ax.drop_lines(
        52, 8, to_x=True, to_y=False,
        x_label="$52",
        color=S.ACCENT_PURPLE,
        label_color=S.PRIMARY_NAVY,
        dash="5,4",
        width=1.5,
        font_size=11.5,
        pill_bg=True,
    )

    # Demand curves
    ax.plot_curve(
        [p[0] for p in d_priv_ext], [p[1] for p in d_priv_ext],
        color=S.DEMAND_BLUE_LIGHT, width=2.7, smooth=True,
        label="*D*_{Private}", label_at="end", label_offset=(-2, 16), label_anchor="middle", label_size=13.5,
    )
    ax.plot_curve(
        [p[0] for p in d_soc_ext], [p[1] for p in d_soc_ext],
        color=S.DEMAND_BLUE, width=2.9, smooth=True,
        label="*D*_{Social}", label_at="end", label_offset=(8, 4), label_anchor="start", label_size=13.5,
    )

    # Shift arrow showing spillover benefit shifting D_Private -> D_Social
    ax.shift_arrow(41.0, 5.7, 58.5, 5.7, color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.1)

    # Data dots
    for q, r in d_priv_pts:
        if (q, r) != (30, 8):
            ax.point(q, r, color=S.DEMAND_BLUE_LIGHT, radius=4.3)
    for q, r in d_soc_pts:
        if (q, r) != (52, 8):
            ax.point(q, r, color=S.DEMAND_BLUE, radius=4.3)

    # Equilibria E0 and E1
    ax.point(30, 8, label="*E*_{0}", offset=(8, -14), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=13.5)
    ax.point(52, 8, label="*E*_{1}", offset=(8, -14), anchor="start", color=S.DEMAND_BLUE, radius=5.4, font_size=13.5)

    # Legend in upper-right open area
    c.add_legend(
        562, 98,
        items=[
            {"label": "*D*_{Private}：私人资本需求", "kind": "line", "color": S.DEMAND_BLUE_LIGHT},
            {"label": "*D*_{Social}：社会资本需求", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "*S*：借贷成本（8%）", "kind": "line", "color": S.SUPPLY_CRIMSON},
        ],
        font_size=11.0,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C13_002.svg")


# =============================================================================
# 2. Figure 13.3: Market for Flu Shots with Spillover Benefits (CNX_Econ3e_C13_004)
# =============================================================================

def gen_fig_13_3_flu_shots() -> Path:
    c = S.EconCanvas(
        width=820,
        height=520,
        title="存在溢出收益（正外部性）的流感疫苗市场",
        subtitle="市场均衡 *Q*_{Market} 低于社会最优接种量 *Q*_{Social}；提供等于每剂外部收益的政府补贴可实现最优供给",
    )
    ax = c.add_axes(
        112, 86, 650, 356,
        xlim=(0, 11.2),
        ylim=(0, 10.6),
        xlabel="流感疫苗数量",
        ylabel="每剂疫苗价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-68.0, xlabel_offset_y=46.0,
    )

    # Linear schedules:
    # S (MPC):         P = 0.8 + 0.95 * Q
    # D_Market (MPB):  P = 7.4 - 0.95 * Q
    # D_Social (MSB):  P = 10.6 - 0.95 * Q
    def s_fn(q: float) -> float:
        return 0.8 + 0.95 * q

    def dm_fn(q: float) -> float:
        return 7.4 - 0.95 * q

    def ds_fn(q: float) -> float:
        return 10.6 - 0.95 * q

    q_mkt = (7.4 - 0.8) / 1.9   # 3.4737
    p_mkt = s_fn(q_mkt)         # 4.10
    q_soc = (10.6 - 0.8) / 1.9  # 5.1579
    p_soc = s_fn(q_soc)         # 5.70
    p_sub = dm_fn(q_soc)        # 2.50

    # Dashed guides
    ax.drop_lines(
        q_mkt, p_mkt, to_x=True, to_y=True,
        x_label="*Q*_{Market}", y_label="*P*_{Market}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=12.5,
    )
    ax.drop_lines(
        q_soc, p_soc, to_x=True, to_y=True,
        x_label="*Q*_{Social}", y_label="*P*_{Social}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=12.5,
    )
    ax.drop_lines(
        q_soc, p_sub, to_x=False, to_y=True,
        y_label="*P*_{Subsidy}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=12.5,
    )

    # Curves
    ax.plot_curve(
        [0.0, 7.2], [s_fn(0.0), s_fn(7.2)],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S* (*MPC*)", label_at="end", label_offset=(-4, -14), label_anchor="middle", label_size=13.5,
    )
    ax.plot_curve(
        [0.0, 7.6], [dm_fn(0.0), dm_fn(7.6)],
        color=S.DEMAND_BLUE_LIGHT, width=2.7,
        label="*D*_{Market} (*MPB*)", label_at="end", label_offset=(6, -12), label_size=13.0,
    )
    ax.plot_curve(
        [0.7, 9.8], [ds_fn(0.7), ds_fn(9.8)],
        color=S.DEMAND_BLUE, width=2.9,
    )
    ax.text(9.0, 2.55, "*D*_{Social} (*MSB*)", font_size=13.0, color=S.DEMAND_BLUE, weight="700", anchor="start")

    # Key points
    ax.point(q_mkt, p_mkt, color=S.PRIMARY_NAVY, radius=4.8)
    ax.point(q_soc, p_soc, color=S.DEMAND_BLUE, radius=5.2)
    ax.point(q_soc, p_sub, color=S.HIGHLIGHT_AMBER, radius=4.8)

    # Curly brace indicating Subsidy wedge between P_Social and P_Subsidy at Q_Social
    p_top = ax.pt(q_soc + 0.14, p_soc - 0.05)
    p_bot = ax.pt(q_soc + 0.14, p_sub + 0.05)
    c.add(
        "annotations",
        f'<path d="{_curly_brace_path(p_top, p_bot, height=13.0, side=-1.0)}" '
        f'fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>',
    )
    tip_px = (p_top[0] + 15.0, (p_top[1] + p_bot[1]) / 2.0)
    lbl_px = (tip_px[0] + 58.0, tip_px[1] - 32.0)
    c.add(
        "annotations",
        f'<line x1="{tip_px[0]:.1f}" y1="{tip_px[1]:.1f}" x2="{lbl_px[0] - 6:.1f}" y2="{lbl_px[1] + 4:.1f}" '
        f'stroke="{S.HIGHLIGHT_AMBER}" stroke-width="1.8" marker-end="url(#arrow-sm-amber)"/>',
    )
    c.add_text(
        lbl_px[0], lbl_px[1],
        "政府补贴\n(*Subsidy*)",
        font_size=12.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="start", halo=True,
    )

    # Compact Chinese term legend in upper-right corner (cleanly separated from S curve)
    c.add_legend(
        588, 96,
        items=[
            {"label": "*MPC*：边际私人成本", "kind": "line", "color": S.SUPPLY_CRIMSON},
            {"label": "*MPB*：边际私人收益", "kind": "line", "color": S.DEMAND_BLUE_LIGHT},
            {"label": "*MSB*：边际社会收益", "kind": "line", "color": S.DEMAND_BLUE},
        ],
        font_size=10.8,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C13_004.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_13_2_tech_externalities(),
        gen_fig_13_3_flu_shots(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
