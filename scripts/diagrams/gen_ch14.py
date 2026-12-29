# -*- coding: utf-8 -*-
"""
Chapter 14 (Labor Markets and Income)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 11 Chapter 14 theoretical diagrams under media_zh/:
  1.  CNX_Econ3e_C14_016.svg  (Figure 14.2: Marginal Product of Labor)
  2.  CNX_Econ3e_C14_017.svg  (Figure 14.3: Value of the Marginal Product of Labor)
  3.  CNX_Econ3e_C14_018.svg  (Figure 14.4: Equilibrium Employment in Competitive Labor Market)
  4.  CNX_Econ3e_C14_019.svg  (Figure 14.5: Marginal Revenue Product)
  5.  CNX_Econ3e_C14_020.svg  (Figure 14.6: Equilibrium Employment for Firms with Market Power)
  6.  CNX_Econ3e_C14_021.svg  (Figure 14.7: The Market Wage Rate)
  7.  CNX_Econ3e_C14_022.svg  (Figure 14.8: The Marginal Cost of Labor)
  8.  CNX_Econ3e_C14_023.svg  (Figure 14.9: Labor Market Outcomes Under Monopsony)
  9.  CNX_Econ3e_C14_024.svg  (Figure 14.10: Monopsony vs. Perfect Competition)
  10. CNX_Econ3e_C15_004.svg  (Figure 14.12: Union Wage Negotiations)
  11. CNX_Econ3e_C14_026.svg  (Figure 14.14: Bilateral Monopoly)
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


def _solve_x(f1, f2, lo: float = 0.2, hi: float = 9.5) -> float:
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if f1(mid) < f2(mid):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


# Shared monopsony curves (exact consistent geometry across Figs 14.8, 14.9, 14.10, 14.14)
def _mono_sl(x: float) -> float:
    return 1.2 + 0.90 * (x - 0.8)


def _mono_mcl(x: float) -> float:
    return 1.2 + 1.80 * (x - 0.8)


def _mono_dl(x: float) -> float:
    return 10.6 - 1.05 * x


# =============================================================================
# 1. Figure 14.2: Marginal Product of Labor (CNX_Econ3e_C14_016)
# =============================================================================

def gen_fig_14_2_mpl() -> Path:
    c = S.EconCanvas(
        width=740,
        height=500,
        title="劳动的边际产量",
        subtitle="在资本固定不变的条件下，随着雇佣工人人数增加，劳动的边际产量（*MP*_{L}）不断递减",
    )
    ax = c.add_axes(
        98, 86, 580, 344,
        xlim=(0, 6.0),
        ylim=(0, 5.6),
        xlabel="劳动（*L*）",
        ylabel="边际产量（*MP*_{L}）",
    )
    ax.draw_axes(
        x_ticks=[0, 1, 2, 3, 4],
        y_ticks=[1, 2, 3, 4],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-52.0,
        xlabel_offset_y=40.0,
        tick_font_size=12.0,
    )

    pts = [(1, 4), (2, 3), (3, 2), (4, 1)]
    for x, y in pts:
        ax.drop_lines(x, y, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    ax.plot_curve(
        [0.0, 5.0], [5.0, 0.0],
        color=S.DEMAND_BLUE, width=2.9,
        label="*MP*_{L}", label_at="end", label_offset=(8, -14), label_anchor="start", label_size=14.0,
    )
    for x, y in pts:
        ax.point(x, y, color=S.DEMAND_BLUE, radius=4.6)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_016.svg")


# =============================================================================
# 2. Figure 14.3: Value of the Marginal Product of Labor (CNX_Econ3e_C14_017)
# =============================================================================

def gen_fig_14_3_vmpl() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="劳动边际产值（*VMP*_{L}）",
        subtitle="在完全竞争产出市场中，产出价格固定为 $4，随着劳动雇佣量增加，*VMP*_{L} = *MP*_{L} × *P* 不断递减",
    )
    ax = c.add_axes(
        112, 86, 588, 352,
        xlim=(0, 6.8),
        ylim=(0, 18.8),
        xlabel="劳动（*L*）",
        ylabel="劳动边际产值（*VMP*_{L}，美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 1, 2, 3, 4],
        y_ticks=[4, 8, 12, 16],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-62.0,
        xlabel_offset_y=40.0,
        tick_font_size=12.0,
    )

    pts = [(1, 16), (2, 12), (3, 8), (4, 4)]
    for x, y in pts:
        ax.drop_lines(x, y, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    ax.plot_curve(
        [0.55, 5.0], [17.8, 0.0],
        color=S.DEMAND_BLUE, width=2.8, dash="8,5",
    )
    for x, y in pts:
        ax.point(x, y, color=S.DEMAND_BLUE, radius=4.6)

    ax.text(
        4.65, 4.3, "*VMP*_{L} = *MP*_{L} × *P*",
        font_size=13.5, color=S.DEMAND_BLUE, weight="700", anchor="start",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_017.svg")


# =============================================================================
# 3. Figure 14.4: Equilibrium Employment in Competitive Labor Market
# (CNX_Econ3e_C14_018)
# =============================================================================

def gen_fig_14_4_comp_employment() -> Path:
    c = S.EconCanvas(
        width=760,
        height=500,
        title="竞争性劳动力市场中的企业均衡就业量",
        subtitle="完全竞争劳动力市场中的企业按现行市场工资 *W*_{mkt} 雇佣工人，直至 *W*_{mkt} = *VMP*_{L}（就业量为 *L*_{1}）",
    )
    ax = c.add_axes(
        104, 86, 594, 344,
        xlim=(0, 10.2),
        ylim=(0, 10.2),
        xlabel="劳动（*L*）",
        ylabel="工资（*W*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-58.0, xlabel_offset_y=44.0,
    )

    def d_fn(x: float) -> float:
        return 10.6 - 1.55 * x

    wmkt = 5.4
    l1 = (10.6 - wmkt) / 1.55  # 3.355

    ax.drop_lines(
        l1, wmkt, to_x=True, to_y=True,
        x_label="*L*_{1}", y_label="*W*_{mkt}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.55, font_size=13.0,
    )

    # Horizontal labor supply curve S_L
    ax.plot_hline(
        wmkt, x_min=0.0, x_max=8.2,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{L}", label_at="end", label_offset=(10, 0), label_size=14.5,
    )
    # Downward labor demand curve VMP_L = D_L
    ax.plot_curve(
        [0.8, 6.84], [d_fn(0.8), 0.0],
        color=S.DEMAND_BLUE, width=2.9,
    )
    ax.text(
        6.55, 1.55, "*VMP*_{L} = *D*_{L}",
        font_size=14.0, color=S.DEMAND_BLUE, weight="700", anchor="start",
    )
    ax.point(l1, wmkt, color=S.PRIMARY_NAVY, radius=5.4)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_018.svg")


# =============================================================================
# 4. Figure 14.5: Marginal Revenue Product (CNX_Econ3e_C14_019)
# =============================================================================

def gen_fig_14_5_mrpl() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="劳动边际收益产品（*MRP*_{L}）",
        subtitle="对于在产出市场中拥有市场势力的企业，随雇佣量增加 *MP*_{L} 与 *MR* 均递减，故 *MRP*_{L} = *MP*_{L} × *MR* 递减",
    )
    ax = c.add_axes(
        118, 86, 582, 352,
        xlim=(0, 7.0),
        ylim=(0, 18.8),
        xlabel="劳动（*L*）",
        ylabel="劳动边际收益产品（*MRP*_{L}，美元）",
    )
    ax.draw_axes(
        x_ticks=[0, 1, 2, 3, 4],
        y_ticks=[4, 8, 12, 16],
        x_fmt=lambda v: f"{int(v)}",
        y_fmt=lambda v: f"{int(v)}",
        grid=True,
        origin_label=None,
        ylabel_pos="left",
        ylabel_offset_x=-66.0,
        xlabel_offset_y=40.0,
        tick_font_size=12.0,
    )

    # Exact original figure coordinates (matching translated_zh footnote explanation)
    pts = [(1, 16), (2, 12), (3, 8), (4, 4)]
    for x, y in pts:
        ax.drop_lines(x, y, to_x=True, to_y=True, color=S.ACCENT_PURPLE, dash="5,4", width=1.4)

    ax.plot_curve(
        [0.55, 5.0], [17.8, 0.0],
        color=S.ACCENT_TEAL, width=2.8, dash="8,5",
    )
    for x, y in pts:
        ax.point(x, y, color=S.ACCENT_TEAL, radius=4.6)

    ax.text(
        4.60, 4.3, "*MRP*_{L} = *MP*_{L} × *MR*",
        font_size=13.5, color=S.ACCENT_TEAL, weight="700", anchor="start",
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_019.svg")


# =============================================================================
# 5. Figure 14.6: Equilibrium Employment for Firms with Market Power
# (CNX_Econ3e_C14_020)
# =============================================================================

def gen_fig_14_6_market_power_employment() -> Path:
    c = S.EconCanvas(
        width=760,
        height=500,
        title="拥有市场势力的企业的均衡就业水平",
        subtitle="因不完全竞争企业的边际收益低于价格（*MR* < *P*），*MRP*_{L} 位于 *VMP*_{L} 左侧，均衡就业量 *L*_{2} < *L*_{1}",
    )
    ax = c.add_axes(
        104, 86, 594, 344,
        xlim=(0, 10.2),
        ylim=(0, 10.2),
        xlabel="劳动（*L*）",
        ylabel="工资（*W*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-58.0, xlabel_offset_y=44.0,
    )

    def vmpl_fn(x: float) -> float:
        return 11.2 - 1.45 * x

    def mrpl_fn(x: float) -> float:
        return 11.8 - 2.90 * x

    wmkt = 5.4
    l1 = (11.2 - wmkt) / 1.45  # 4.00
    l2 = (11.8 - wmkt) / 2.90  # 2.21

    ax.drop_lines(
        l1, wmkt, to_x=True, to_y=True,
        x_label="*L*_{1}", y_label="*W*_{mkt}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5, font_size=13.0,
    )
    ax.drop_lines(
        l2, wmkt, to_x=True, to_y=False,
        x_label="*L*_{2}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5, font_size=13.0,
    )

    # Horizontal labor supply S_L
    ax.plot_hline(
        wmkt, x_min=0.0, x_max=8.2,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*_{L}", label_at="end", label_offset=(10, 0), label_size=14.5,
    )

    # VMP_L (competitive benchmark) and MRP_L = D_L (firm with market power)
    ax.plot_curve(
        [1.15, 7.35], [vmpl_fn(1.15), vmpl_fn(7.35)],
        color=S.DEMAND_BLUE_LIGHT, width=2.7,
        label="*VMP*_{L}", label_at="end", label_offset=(10, -2), label_size=13.5,
    )
    ax.plot_curve(
        [0.75, 3.70], [mrpl_fn(0.75), mrpl_fn(3.70)],
        color=S.DEMAND_BLUE, width=2.9,
    )
    ax.text(
        1.15, 1.35, "*MRP*_{L} = *D*_{L}",
        font_size=13.5, color=S.DEMAND_BLUE, weight="700", anchor="middle",
    )

    ax.point(l1, wmkt, color=S.DEMAND_BLUE_LIGHT, radius=5.0)
    ax.point(l2, wmkt, color=S.DEMAND_BLUE, radius=5.3)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_020.svg")


# =============================================================================
# 6. Figure 14.7: The Market Wage Rate (CNX_Econ3e_C14_021)
# =============================================================================

def gen_fig_14_7_market_wage() -> Path:
    c = S.EconCanvas(
        width=760,
        height=500,
        title="竞争性劳动力市场的市场工资率",
        subtitle="均衡工资 *W*_{market} 与均衡就业量 *L*_{market} 由市场劳动需求曲线 *D*_{L} 与市场劳动供给曲线 *S*_{L} 的交点决定",
    )
    ax = c.add_axes(
        110, 86, 588, 344,
        xlim=(0, 10.4),
        ylim=(0, 10.4),
        xlabel="劳动（*L*）",
        ylabel="工资（*W*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-66.0, xlabel_offset_y=44.0,
    )

    def s_fn(x: float) -> float:
        return 1.0 + 0.92 * x

    def d_fn(x: float) -> float:
        return 10.2 - 0.92 * x

    lm = 5.0
    wm = s_fn(lm)  # 5.6

    ax.drop_lines(
        lm, wm, to_x=True, to_y=True,
        x_label="*L*_{market}", y_label="*W*_{market}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5, font_size=13.0,
    )

    ax.plot_curve(
        [1.1, 8.6], [s_fn(1.1), s_fn(8.6)],
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="市场劳动供给\n*S*_{L}", label_at="end", label_offset=(10, -4), label_size=12.5,
    )
    ax.plot_curve(
        [1.4, 8.2], [d_fn(1.4), d_fn(8.2)],
        color=S.DEMAND_BLUE, width=2.9,
        label="市场劳动需求\n*D*_{L}", label_at="end", label_offset=(10, -4), label_size=12.5,
    )

    ax.point(lm, wm, color=S.PRIMARY_NAVY, radius=5.4)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_021.svg")


# =============================================================================
# 7. Figure 14.8: The Marginal Cost of Labor (CNX_Econ3e_C14_022)
# =============================================================================

def gen_fig_14_8_mcl() -> Path:
    c = S.EconCanvas(
        width=760,
        height=500,
        title="买方垄断下的劳动边际成本（*MC*_{L}）",
        subtitle="买方垄断企业多雇佣工人须提高全体员工工资，因此劳动边际成本曲线 *MC*_{L} 始终位于市场劳动供给曲线 *S*_{L} 上方",
    )
    ax = c.add_axes(
        98, 86, 594, 344,
        xlim=(0, 10.6),
        ylim=(0, 10.6),
        xlabel="劳动（*L*）",
        ylabel="工资（*W*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-48.0, xlabel_offset_y=40.0,
    )

    ax.plot_curve(
        [0.8, 8.5], [_mono_sl(0.8), _mono_sl(8.5)],
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="市场劳动供给\n*S*_{L}", label_at="end", label_offset=(10, -2), label_size=12.5,
    )
    ax.plot_curve(
        [0.8, 5.45], [_mono_mcl(0.8), _mono_mcl(5.45)],
        color=S.ACCENT_TEAL, width=2.9,
        label="劳动边际成本\n*MC*_{L}", label_at="end", label_offset=(10, -4), label_size=12.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_022.svg")


# =============================================================================
# 8. Figure 14.9: Labor Market Outcomes Under Monopsony (CNX_Econ3e_C14_023)
# =============================================================================

def gen_fig_14_9_monopsony() -> Path:
    c = S.EconCanvas(
        width=760,
        height=500,
        title="买方垄断下的劳动力市场结果",
        subtitle="买方垄断企业在 *D*_{L} = *MC*_{L} 处决定雇佣量 *L*_{m}，并按市场劳动供给曲线 *S*_{L} 支付较低工资 *W*_{m}",
    )
    ax = c.add_axes(
        98, 86, 594, 344,
        xlim=(0, 10.6),
        ylim=(0, 10.6),
        xlabel="劳动（*L*）",
        ylabel="工资（*W*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-52.0, xlabel_offset_y=42.0,
    )

    lm = _solve_x(_mono_mcl, _mono_dl)   # 3.8035
    ym_mc = _mono_mcl(lm)                # 6.606
    wm = _mono_sl(lm)                    # 3.903

    # Vertical dashed guide from (Lm, MC=D) down to X-axis, horizontal guide from (Lm, Wm) to Y-axis
    ax.drop_lines(
        lm, ym_mc, to_x=True, to_y=False,
        x_label="*L*_{m}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5, font_size=13.0,
    )
    ax.drop_lines(
        lm, wm, to_x=False, to_y=True,
        y_label="*W*_{m}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5, font_size=13.0,
    )

    ax.plot_curve(
        [0.8, 8.5], [_mono_sl(0.8), _mono_sl(8.5)],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="市场劳动供给\n*S*_{L}", label_at="end", label_offset=(10, -2), label_size=12.0,
    )
    ax.plot_curve(
        [0.8, 5.45], [_mono_mcl(0.8), _mono_mcl(5.45)],
        color=S.ACCENT_TEAL, width=2.9,
        label="*MC*_{L}", label_at="end", label_offset=(8, -6), label_size=13.5,
    )
    ax.plot_curve(
        [1.2, 9.0], [_mono_dl(1.2), _mono_dl(9.0)],
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{L}", label_at="end", label_offset=(10, 0), label_size=14.0,
    )

    ax.point(lm, ym_mc, color=S.ACCENT_TEAL, radius=4.8)
    ax.point(lm, wm, color=S.PRIMARY_NAVY, radius=5.2)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_023.svg")


# =============================================================================
# 9. Figure 14.10: Monopsony vs. Perfect Competition (CNX_Econ3e_C14_024)
# =============================================================================

def gen_fig_14_10_monopsony_vs_comp() -> Path:
    c = S.EconCanvas(
        width=760,
        height=500,
        title="劳动力市场结果对比：买方垄断与完全竞争",
        subtitle="与完全竞争均衡（*L*_{c}, *W*_{c}）相比，买方垄断雇佣的工人更少（*L*_{m} < *L*_{c}）且支付的工资更低（*W*_{m} < *W*_{c}）",
    )
    ax = c.add_axes(
        98, 86, 594, 344,
        xlim=(0, 10.6),
        ylim=(0, 10.6),
        xlabel="劳动（*L*）",
        ylabel="工资（*W*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-52.0, xlabel_offset_y=42.0,
    )

    lm = _solve_x(_mono_mcl, _mono_dl)  # 3.8035
    ym_mc = _mono_mcl(lm)               # 6.606
    wm = _mono_sl(lm)                   # 3.903

    lc = _solve_x(_mono_sl, _mono_dl)   # 5.1897
    wc = _mono_sl(lc)                   # 5.151

    # Guides for monopsony (Lm, Wm)
    ax.drop_lines(
        lm, ym_mc, to_x=True, to_y=False,
        x_label="*L*_{m}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )
    ax.drop_lines(
        lm, wm, to_x=False, to_y=True,
        y_label="*W*_{m}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )

    # Guides for competitive equilibrium (Lc, Wc)
    ax.drop_lines(
        lc, wc, to_x=True, to_y=True,
        x_label="*L*_{c}", y_label="*W*_{c}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )

    ax.plot_curve(
        [0.8, 8.5], [_mono_sl(0.8), _mono_sl(8.5)],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="市场劳动供给\n*S*_{L}", label_at="end", label_offset=(10, -2), label_size=12.0,
    )
    ax.plot_curve(
        [0.8, 5.45], [_mono_mcl(0.8), _mono_mcl(5.45)],
        color=S.ACCENT_TEAL, width=2.9,
        label="*MC*_{L}", label_at="end", label_offset=(8, -6), label_size=13.5,
    )
    ax.plot_curve(
        [1.2, 9.0], [_mono_dl(1.2), _mono_dl(9.0)],
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{L}", label_at="end", label_offset=(10, 0), label_size=14.0,
    )

    ax.point(lm, ym_mc, color=S.ACCENT_TEAL, radius=4.6)
    ax.point(lm, wm, color=S.HIGHLIGHT_AMBER, radius=5.2)
    ax.point(lc, wc, color=S.PRIMARY_NAVY, radius=5.2)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_024.svg")


# =============================================================================
# 10. Figure 14.12: Union Wage Negotiations (CNX_Econ3e_C15_004)
# =============================================================================

def gen_fig_14_12_union_wages() -> Path:
    c = S.EconCanvas(
        width=760,
        height=510,
        title="工会工资谈判与超额劳动供给",
        subtitle="工会将工资提高至高于竞争均衡 *W*_{e} 的水平 *W*_{u}，使劳动供给量 *Q*_{s} 超过企业需求量 *Q*_{d}，形成超额劳动供给",
    )
    ax = c.add_axes(
        96, 86, 600, 354,
        xlim=(0, 10.4),
        ylim=(0, 10.4),
        xlabel="劳动数量",
        ylabel="工资",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-50.0, xlabel_offset_y=42.0,
    )

    def d_fn(x: float) -> float:
        return 10.8 - 1.38 * x + 0.048 * (x ** 2)

    def s_fn(x: float) -> float:
        return 1.2 + 0.42 * x + 0.068 * (x ** 2)

    qe = _solve_x(s_fn, d_fn, lo=1.0, hi=9.0)
    we = s_fn(qe)
    wu = we + 1.48
    qd = _solve_x(lambda x: wu, d_fn, lo=0.5, hi=qe)
    qs = _solve_x(s_fn, lambda x: wu, lo=qe, hi=9.5)

    # Dashed guides
    ax.drop_lines(
        qe, we, to_x=True, to_y=True,
        x_label="*Q*_{e}", y_label="*W*_{e}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )
    ax.drop_lines(
        qs, wu, to_x=True, to_y=True,
        x_label="*Q*_{s}", y_label="*W*_{u}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )
    ax.drop_lines(
        qd, wu, to_x=True, to_y=False,
        x_label="*Q*_{d}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45, font_size=13.0,
    )

    # Curves
    ax.plot_function(
        d_fn, 1.2, 8.9,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*", label_at="end", label_offset=(10, 0), label_size=14.5,
    )
    ax.plot_function(
        s_fn, 1.5, 7.6,
        color=S.SUPPLY_CRIMSON, width=2.9,
        label="*S*", label_at="end", label_offset=(8, -8), label_size=14.5,
    )

    # Points
    ax.point(qe, we, label="*E*", offset=(14, 0), anchor="start", color=S.PRIMARY_NAVY, radius=5.4, font_size=14.0)
    ax.point(qd, wu, color=S.DEMAND_BLUE, radius=4.8)
    ax.point(qs, wu, color=S.SUPPLY_CRIMSON, radius=4.8)

    # Curly brace for excess supply of labor (Qd .. Qs) above Wu
    p1 = ax.pt(qd + 0.06, wu + 0.28)
    p2 = ax.pt(qs - 0.06, wu + 0.28)
    c.add(
        "annotations",
        f'<path d="{_curly_brace_path(p1, p2, height=13.0, side=-1.0)}" '
        f'fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="2.2"/>',
    )
    c.add_text(
        (p1[0] + p2[0]) / 2.0, p1[1] - 28.0,
        "超额劳动供给",
        font_size=13.0, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle", halo=True,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C15_004.svg")


# =============================================================================
# 11. Figure 14.14: Bilateral Monopoly (CNX_Econ3e_C14_026)
# =============================================================================

def gen_fig_14_14_bilateral_monopoly() -> Path:
    c = S.EconCanvas(
        width=760,
        height=500,
        title="双边垄断下的劳动力市场结果",
        subtitle="就业量 *L*^{*} 低于完全竞争水平；均衡工资无法唯一确定，落在工会偏好工资 *W*_{u} 与买方垄断偏好工资 *W*_{m} 之间",
    )
    ax = c.add_axes(
        98, 86, 594, 344,
        xlim=(0, 10.6),
        ylim=(0, 10.6),
        xlabel="劳动（*L*）",
        ylabel="工资（*W*）",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-52.0, xlabel_offset_y=42.0,
    )

    l_star = _solve_x(_mono_mcl, _mono_dl)  # 3.8035
    wu = _mono_mcl(l_star)                  # 6.606 (upper wage bound along DL/MCL)
    wm = _mono_sl(l_star)                   # 3.903 (lower wage bound along SL)

    # Dashed guides for L*, Wu, Wm
    ax.drop_lines(
        l_star, wu, to_x=True, to_y=True,
        x_label="*L*^{*}", y_label="*W*_{u}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5, font_size=13.0,
    )
    ax.drop_lines(
        l_star, wm, to_x=False, to_y=True,
        y_label="*W*_{m}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5, font_size=13.0,
    )

    # Highlight bargaining wage range in wide-open left space between Wm and Wu
    ax.double_arrow(
        0.65, wm + 0.12, 0.65, wu - 0.12,
        color=S.HIGHLIGHT_AMBER, arrow_key="amber", width=1.9,
        label="谈判工资区间", label_offset=(8, 0), anchor="start", font_size=11.5,
    )

    ax.plot_curve(
        [0.8, 8.5], [_mono_sl(0.8), _mono_sl(8.5)],
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="市场劳动供给\n*S*_{L}", label_at="end", label_offset=(10, -2), label_size=12.0,
    )
    ax.plot_curve(
        [0.8, 5.45], [_mono_mcl(0.8), _mono_mcl(5.45)],
        color=S.ACCENT_TEAL, width=2.9,
        label="*MC*_{L}", label_at="end", label_offset=(8, -6), label_size=13.5,
    )
    ax.plot_curve(
        [1.2, 9.0], [_mono_dl(1.2), _mono_dl(9.0)],
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{L}", label_at="end", label_offset=(10, 0), label_size=14.0,
    )

    ax.point(l_star, wu, color=S.ACCENT_TEAL, radius=5.0)
    ax.point(l_star, wm, color=S.SUPPLY_CRIMSON, radius=5.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C14_026.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_14_2_mpl(),
        gen_fig_14_3_vmpl(),
        gen_fig_14_4_comp_employment(),
        gen_fig_14_5_mrpl(),
        gen_fig_14_6_market_power_employment(),
        gen_fig_14_7_market_wage(),
        gen_fig_14_8_mcl(),
        gen_fig_14_9_monopsony(),
        gen_fig_14_10_monopsony_vs_comp(),
        gen_fig_14_12_union_wages(),
        gen_fig_14_14_bilateral_monopoly(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
