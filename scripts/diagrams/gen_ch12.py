# -*- coding: utf-8 -*-
"""
Chapter 12 (Environmental Protection and Negative Externalities)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 4 Chapter 12 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C12_001.svg  (Figure 12.2: Taking Social Costs into Account: A Supply Shift)
  2. CNX_Econ3e_C12_002.svg  (Figure 12.3: A Pollution Charge)
  3. CNX_Econ3e_C12_003.svg  (Figure 12.4: Marginal Costs and Marginal Benefits of Environmental Protection)
  4. CNX_Econ3e_C12_004.svg  (Figure 12.5: The Tradeoff between Economic Output and Environmental Protection)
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


def _solve_x(f1, f2, lo: float = 0.5, hi: float = 9.5) -> float:
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if f1(mid) < f2(mid):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


# =============================================================================
# 1. Figure 12.2: Taking Social Costs into Account (CNX_Econ3e_C12_001)
# =============================================================================

def gen_fig_12_2_social_costs() -> Path:
    c = S.EconCanvas(
        width=820,
        height=540,
        title="计入社会成本：供给曲线的移动",
        subtitle="若企业将每台冰箱 $100 的额外外部成本计入成本，供给曲线由 *S*_{private} 上移至 *S*_{social}，均衡由 *E*_{0} 移至 *E*_{1}",
    )
    ax = c.add_axes(
        96, 86, 668, 370,
        xlim=(0, 76000),
        ylim=(470, 985),
        xlabel="冰箱数量（台）",
        ylabel="价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[10000, 20000, 30000, 40000, 50000, 60000, 70000],
        y_ticks=[550, 600, 650, 700, 750, 800, 850, 900, 950],
        x_fmt=lambda v: f"{int(v):,}",
        y_fmt=lambda v: f"${int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-60.0,
        xlabel_offset_y=40.0,
        tick_font_size=11.0,
    )
    ax.draw_axis_break("y", frac=0.085)

    # Exact Table 12.2 schedules:
    # D:         P = 1100 - 0.01 * Q
    # S_private: P =  200 + 0.01 * Q
    # S_social:  P =  300 + 0.01 * Q
    d_pts = [(20000, 900), (25000, 850), (30000, 800), (35000, 750), (40000, 700), (45000, 650), (50000, 600)]
    sp_pts = [(40000, 600), (45000, 650), (50000, 700), (55000, 750), (60000, 800), (65000, 850), (70000, 900)]
    ss_pts = [(30000, 600), (35000, 650), (40000, 700), (45000, 750), (50000, 800), (55000, 850), (60000, 900)]

    # Dashed equilibrium drop lines
    ax.drop_lines(40000, 700, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)
    ax.drop_lines(45000, 650, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.45)

    # Curves (extended slightly past extreme dots like original)
    ax.plot_curve(
        [16500, 53500], [935, 565],
        color=S.DEMAND_BLUE, width=2.8,
        label="*D*", label_at="end", label_offset=(8, 4), label_size=14.5,
    )
    ax.plot_curve(
        [37500, 73500], [575, 935],
        color=S.SUPPLY_CRIMSON_LIGHT, width=2.6,
        label="*S*_{private}", label_at="end", label_offset=(-4, -15), label_anchor="middle", label_size=13.5,
    )
    ax.plot_curve(
        [27500, 63500], [575, 935],
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*_{social}", label_at="end", label_offset=(-12, -15), label_anchor="middle", label_size=13.5,
    )

    # Subtle shift arrow indicating $100 external cost upward/leftward shift
    ax.shift_arrow(
        64000, 850, 56400, 850,
        color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=2.2,
    )

    # Data points along curves
    for q, p in d_pts:
        if (q, p) not in ((40000, 700), (45000, 650)):
            ax.point(q, p, color=S.DEMAND_BLUE, radius=4.1)
    for q, p in sp_pts:
        if (q, p) != (45000, 650):
            ax.point(q, p, color=S.SUPPLY_CRIMSON_LIGHT, radius=4.1)
    for q, p in ss_pts:
        if (q, p) != (40000, 700):
            ax.point(q, p, color=S.SUPPLY_CRIMSON, radius=4.1)

    # Equilibria E0 and E1
    ax.point(45000, 650, label="*E*_{0} (45,000, $650)", offset=(14, 0), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=12.5)
    ax.point(40000, 700, color=S.SUPPLY_CRIMSON, radius=5.4)

    # E1 label with clean angled leader matching original
    p_e1 = ax.pt(40000, 700)
    p_lbl = ax.pt(27500, 728)
    c.add(
        "annotations",
        f'<path d="M {p_lbl[0] + 6:.1f},{p_lbl[1]:.1f} L {p_e1[0] - 26:.1f},{p_lbl[1]:.1f} L {p_e1[0] - 8:.1f},{p_e1[1] - 4:.1f}" '
        f'fill="none" stroke="{S.PRIMARY_NAVY}" stroke-width="1.4" marker-end="url(#arrow-sm-navy)"/>',
    )
    c.add_text(
        p_lbl[0], p_lbl[1],
        "(40,000, $700) *E*_{1}",
        font_size=12.5, color=S.SUPPLY_CRIMSON, weight="700", anchor="end", halo=True,
    )

    # Compact legend in bottom-left open space (leaves all D points including (20k, $900) unobstructed)
    c.add_legend(
        108, 366,
        items=[
            {"label": "*D*：需求曲线", "kind": "line", "color": S.DEMAND_BLUE},
            {"label": "*S*_{private}：私人供给曲线", "kind": "line", "color": S.SUPPLY_CRIMSON_LIGHT},
            {"label": "*S*_{social}：社会供给曲线（+$100/台）", "kind": "line", "color": S.SUPPLY_CRIMSON},
        ],
        font_size=10.8,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C12_001.svg")


# =============================================================================
# 2. Figure 12.3: A Pollution Charge (CNX_Econ3e_C12_002)
# =============================================================================

def gen_fig_12_3_pollution_charge() -> Path:
    c = S.EconCanvas(
        width=820,
        height=520,
        title="排污费与企业减排决策",
        subtitle="当排污费为每 10 磅 $1,000 时，企业将减排 30 磅（第 3 个 10 磅的减排边际成本 $900 仍低于 $1,000 排污费）",
    )
    ax = c.add_axes(
        104, 86, 656, 362,
        xlim=(0, 56),
        ylim=(0, 2900),
        xlabel="颗粒物减排量（磅）",
        ylabel="成本或价格（美元）",
    )
    ax.draw_axes(
        x_ticks=[10, 20, 30, 40, 50],
        y_ticks=[300, 500, 1000, 1500, 2000, 2500],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"${int(v):,}",
        grid=True,
        origin_label="0",
        ylabel_pos="left",
        ylabel_offset_x=-68.0,
        xlabel_offset_y=40.0,
        tick_font_size=11.0,
    )

    # Extra tick mark & slightly nudged label for $900 so it never collides with $1,000
    py900 = ax.ty(900)
    c.add("grid", f'<line x1="{ax.x0 - 5:.1f}" y1="{py900:.1f}" x2="{ax.x0:.1f}" y2="{py900:.1f}" stroke="{S.PRIMARY_NAVY}" stroke-width="1.2"/>')
    c.add_text(ax.x0 - 10.0, py900 + 6.5, "$900", font_size=10.5, color=S.ACCENT_PURPLE, weight="600", anchor="end")

    # Horizontal dashed pollution charge line at $1,000
    ax.plot_hline(1000, x_min=0.0, x_max=39.5, color=S.HIGHLIGHT_AMBER, width=2.4, dash="7,4")
    ax.text(
        40.6, 1000, "排污费（$1,000）",
        font_size=13.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="start",
    )

    # Subtle guide lines for the 30-lb abatement decision point (30, 900)
    ax.drop_lines(30, 900, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="4,4", width=1.2)

    # Exact marginal cost of reducing particle emissions points
    mc_curve_pts = [(4, 248), (10, 300), (20, 500), (30, 900), (40, 1500), (50, 2500), (52.0, 2760)]
    ax.plot_curve(
        [p[0] for p in mc_curve_pts],
        [p[1] for p in mc_curve_pts],
        color=S.SUPPLY_CRIMSON, width=2.9, smooth=True,
    )

    # Exact data points
    data_pts = [(10, 300), (20, 500), (30, 900), (40, 1500), (50, 2500)]
    for q, cost in data_pts:
        is_opt = (q == 30)
        ax.point(
            q, cost,
            color=S.PRIMARY_NAVY if is_opt else S.SUPPLY_CRIMSON,
            radius=5.2 if is_opt else 4.6,
        )

    # Curve label matching original position
    ax.text(
        33.5, 2480,
        "减少颗粒物排放的\n边际成本（美元）",
        font_size=13.0, color=S.SUPPLY_CRIMSON, weight="700", anchor="start",
    )

    # Concise point callout cleanly in open area to lower-right of (30, 900)
    ax.text(31.8, 560, "减排 30 磅：\n边际成本 $900 < $1,000", font_size=11.2, color=S.PRIMARY_NAVY, weight="600", anchor="start")

    return c.save(MEDIA_ZH / "CNX_Econ3e_C12_002.svg")


# =============================================================================
# 3. Figure 12.4: Marginal Costs and Marginal Benefits of Environmental Protection
# (CNX_Econ3e_C12_003)
# =============================================================================

def gen_fig_12_4_mc_mb() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="环境保护的边际成本与边际利益",
        subtitle="在 *Q*_{a} 处边际利益大于边际成本，在 *Q*_{c} 处边际成本大于边际利益；*Q*_{b} 处实现配置效率（*MB* = *MC*）",
    )
    ax = c.add_axes(
        92, 86, 616, 354,
        xlim=(0, 10.5),
        ylim=(0, 10.2),
        xlabel="环境保护水平",
        ylabel="价格",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=44.0,
    )

    def mb_fn(x: float) -> float:
        return 2.6 + 8.6 * math.exp(-0.36 * x)

    def mc_fn(x: float) -> float:
        return 0.75 + 0.14 * x + 0.0085 * (x ** 3.15)

    qa = 2.65
    qb = _solve_x(mc_fn, mb_fn, lo=1.0, hi=8.5)
    yb = mc_fn(qb)
    qc = qb + 1.05

    # Vertical purple dashed reference lines at Qa, Qb, Qc (matching original)
    for xv, lbl in [(qa, "*Q*_{a}"), (qb, "*Q*_{b}"), (qc, "*Q*_{c}")]:
        ax.drop_lines(
            xv, 9.2,
            to_x=True, to_y=False,
            x_label=lbl,
            color=S.ACCENT_PURPLE,
            label_color=S.PRIMARY_NAVY,
            dash="5,4",
            width=1.5,
            font_size=13.5,
        )

    # Plot MB and MC curves
    ax.plot_function(
        mb_fn, 0.75, 8.2,
        color=S.DEMAND_BLUE, width=2.9,
        label="边际利益（*MB*）", label_at="end", label_offset=(10, 0), label_size=13.5,
    )
    ax.plot_function(
        mc_fn, 0.9, 8.05,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="边际成本（*MC*）", label_at="end", label_offset=(-8, -18), label_anchor="middle", label_size=13.5,
    )

    # Highlight intersection point at Qb
    ax.point(qb, yb, color=S.PRIMARY_NAVY, radius=5.2)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C12_003.svg")


# =============================================================================
# 4. Figure 12.5: Tradeoff between Economic Output and Environmental Protection
# (CNX_Econ3e_C12_004)
# =============================================================================

def gen_fig_12_5_ppf_tradeoff() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="经济产出与环境保护之间的权衡取舍",
        subtitle="生产可能性边界上的 *P*、*Q*、*R*、*S*、*T* 均具生产效率；内部点 *M* 缺乏效率，可同时提高产出与环保水平",
    )
    ax = c.add_axes(
        92, 86, 610, 354,
        xlim=(0, 10.2),
        ylim=(0, 10.2),
        xlabel="环境保护",
        ylabel="经济产出",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-44.0, xlabel_offset_y=38.0,
    )

    # Smooth concave PPF: (x / a)^p + (y / b)^p = 1
    a, b, p_exp = 8.4, 8.8, 2.05

    def ppf_y(x: float) -> float:
        ratio = max(0.0, 1.0 - (x / a) ** p_exp)
        return b * (ratio ** (1.0 / p_exp))

    def ppf_x(y: float) -> float:
        ratio = max(0.0, 1.0 - (y / b) ** p_exp)
        return a * (ratio ** (1.0 / p_exp))

    xp = 2.25
    xq = 4.95
    xr = 6.20
    ym = 3.55
    xs = ppf_x(ym)
    xt = 8.10

    yp = ppf_y(xp)
    yq = ppf_y(xq)
    yr = ppf_y(xr)
    ys = ym
    yt = ppf_y(xt)

    # Dashed guides connecting Q -> M -> X-axis and Y-axis -> M -> S
    ax.drop_lines(xq, yq, to_x=True, to_y=False, color=S.ACCENT_PURPLE, dash="5,4", width=1.55)
    ax.drop_lines(xs, ys, to_x=False, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.55)

    # PPF curve
    xs_curve = [a * (i / 140.0) for i in range(141)]
    ys_curve = [ppf_y(x) for x in xs_curve]
    ax.plot_curve(xs_curve, ys_curve, color=S.DEMAND_BLUE, width=3.0)

    # Subtle PPF label
    ax.text(8.65, 1.0, "生产可能性边界\n（*PPF*）", font_size=11.5, color=S.DEMAND_BLUE, weight="600", anchor="start")

    # Frontier points P, Q, R, S, T
    ax.point(xp, yp, label="*P*", offset=(0, -16), anchor="middle", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax.point(xq, yq, label="*Q*", offset=(6, -16), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax.point(xr, yr, label="*R*", offset=(12, -10), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax.point(xs, ys, label="*S*", offset=(14, -2), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)
    ax.point(xt, yt, label="*T*", offset=(14, 0), anchor="start", color=S.DEMAND_BLUE, radius=5.0, font_size=14.0)

    # Interior inefficient point M
    ax.point(xq, ym, label="*M*（缺乏生产效率）", offset=(12, -14), anchor="start", color=S.HIGHLIGHT_AMBER, radius=5.4, font_size=12.5)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C12_004.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_12_2_social_costs(),
        gen_fig_12_3_pollution_charge(),
        gen_fig_12_4_mc_mb(),
        gen_fig_12_5_ppf_tradeoff(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
