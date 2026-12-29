# -*- coding: utf-8 -*-
"""
Chapter 21 (Unemployment)
L2 Core Model Vector SVG Diagrams for OpenStax *Principles of Economics 3e*
(Simplified Chinese Edition).

Generates all 4 Chapter 21 theoretical diagrams under media_zh/:
  1. CNX_Econ3e_C21_006.svg  (Figure 21.5: The Unemployment and Equilibrium in the Labor Market)
  2. CNX_Econ3e_C21_013.svg  (Figure 21.6: Sticky Wages in the Labor Market)
  3. CNX_Econ3e_C21_014.svg  (Figure 21.7: Rising Wage and Low Unemployment)
  4. CNX_Econ3e_C21_015.svg  (Figure 21.8: Unexpected Productivity Changes and Unemployment)
"""

from __future__ import annotations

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
    lo: float = 0.2,
    hi: float = 9.8,
) -> float:
    """Bisection solver assuming f1(lo) > f2(lo) and f1(hi) < f2(hi) or vice versa."""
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


def _solve_y(
    fn: Callable[[float], float],
    target_y: float,
    lo: float = 0.2,
    hi: float = 9.8,
) -> float:
    return _solve_x(fn, lambda _: target_y, lo=lo, hi=hi)


# Shared smooth labor demand & supply templates (gently curved as in OpenStax Ch 21)
def _labor_supply(x: float) -> float:
    return 1.55 + 0.48 * (x - 1.5) + 0.082 * ((x - 1.5) ** 2)


def _labor_demand(x: float, shift: float = 0.0) -> float:
    u = x - shift
    return 9.10 - 1.52 * (u - 2.0) + 0.072 * ((u - 2.0) ** 2)


# =============================================================================
# 1. Figure 21.5: Unemployment and Equilibrium in the Labor Market
# (CNX_Econ3e_C21_006)
# =============================================================================

def gen_fig_21_5_labor_equilibrium() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="劳动力市场的失业与均衡",
        subtitle="在工资富有弹性的劳动力市场中，均衡工资 *W*_{e} 与均衡劳动量 *Q*_{e} 使求职人数（*S*）等于岗位数量（*D*）",
    )
    ax = c.add_axes(
        104, 86, 616, 344,
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.2),
        xlabel="劳动数量",
        ylabel="工资率",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-56.0, xlabel_offset_y=46.0,
    )

    qe = _solve_x(_labor_demand, _labor_supply, 2.0, 8.0)
    we = _labor_supply(qe)

    ax.drop_lines(
        qe, we, to_x=True, to_y=True,
        x_label="*Q*_{e}", y_label="*W*_{e}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.5,
    )

    ax.plot_function(
        _labor_supply, 1.8, 8.35, n=120,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="*S*", label_at="end", label_offset=(10.0, 2.0), label_size=14.5,
    )
    ax.plot_function(
        _labor_demand, 2.1, 8.5, n=120,
        color=S.DEMAND_BLUE, width=3.0,
        label="*D*", label_at="end", label_offset=(10.0, 4.0), label_size=14.5,
    )

    ax.point(qe, we, color=S.PRIMARY_NAVY, radius=5.4)

    c.add_legend(
        122, 98,
        items=[
            {"label": "*S*：劳动供给曲线", "kind": "line", "color": S.SUPPLY_CRIMSON},
            {"label": "*D*：劳动需求曲线", "kind": "line", "color": S.DEMAND_BLUE},
        ],
        font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C21_006.svg")


# =============================================================================
# 2. Figure 21.6: Sticky Wages in the Labor Market (CNX_Econ3e_C21_013)
# =============================================================================

def gen_fig_21_6_sticky_wages() -> Path:
    c = S.EconCanvas(
        width=780,
        height=520,
        title="劳动力市场中的黏性工资",
        subtitle="当工资率滞留在均衡工资 *W*_{e} 之上的 *W* 时，求职者数量（*Q*_{s}）大于岗位数量（*Q*_{d}），由此产生失业",
    )
    ax = c.add_axes(
        104, 86, 616, 344,
        xlim=(0.0, 10.0),
        ylim=(0.0, 10.2),
        xlabel="劳动数量",
        ylabel="工资率",
    )
    ax.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-56.0, xlabel_offset_y=46.0,
    )

    qe = _solve_x(_labor_demand, _labor_supply, 2.0, 8.0)
    we = _labor_supply(qe)
    w_sticky = we + 2.35
    qd = _solve_y(_labor_demand, w_sticky, 1.5, qe)
    qs = _solve_y(_labor_supply, w_sticky, qe, 9.0)

    # Dashed guides for equilibrium (Qe, We)
    ax.drop_lines(
        qe, we, to_x=True, to_y=True,
        x_label="*Q*_{e}", y_label="*W*_{e}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.0,
    )
    # Dashed horizontal line at sticky wage W up to Qs, and vertical drops at Qd and Qs
    ax.drop_lines(
        qs, w_sticky, to_x=True, to_y=True,
        x_label="*Q*_{s}", y_label="*W*",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0), y_label_offset=(-12.0, 0.0),
        font_size=13.0,
    )
    ax.drop_lines(
        qd, w_sticky, to_x=True, to_y=False,
        x_label="*Q*_{d}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.5,
        x_label_offset=(0.0, 18.0),
        font_size=13.0,
    )

    ax.plot_function(
        _labor_supply, 1.8, 8.35, n=120,
        color=S.SUPPLY_CRIMSON, width=3.0,
        label="*S*", label_at="end", label_offset=(10.0, 2.0), label_size=14.5,
    )
    ax.plot_function(
        _labor_demand, 2.1, 8.5, n=120,
        color=S.DEMAND_BLUE, width=3.0,
        label="*D*", label_at="end", label_offset=(10.0, 4.0), label_size=14.5,
    )

    # Highlight unemployment gap bracket above W
    ax.bracket_x(
        qd, qs, w_sticky + 0.16,
        label="失业（*Q*_{s} − *Q*_{d}）",
        direction="up", depth_px=10.0,
        color=S.HIGHLIGHT_AMBER, font_size=12.5,
    )

    ax.point(qe, we, color=S.PRIMARY_NAVY, radius=5.2)
    ax.point(qd, w_sticky, color=S.DEMAND_BLUE, radius=4.6)
    ax.point(qs, w_sticky, color=S.SUPPLY_CRIMSON, radius=4.6)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C21_013.svg")


# =============================================================================
# 3. Figure 21.7: Rising Wage and Low Unemployment (CNX_Econ3e_C21_014)
# =============================================================================

def gen_fig_21_7_rising_vs_sticky() -> Path:
    c = S.EconCanvas(
        width=1020,
        height=556,
        title="工资上涨与低失业：供求图中的失业在哪里？",
        subtitle="工资能够顺利上涨时，劳动需求增加同时推高工资与就业（a）；工资向下具有黏性时，需求下降引发失业（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=36,
        margin_top=104, margin_bottom=108,
        h_gap=92,
    )

    def s_fn(x: float) -> float:
        return 1.35 + 0.50 * (x - 1.2) + 0.085 * ((x - 1.2) ** 2)

    def d_left(x: float) -> float:
        return 9.10 - 1.55 * (x - 1.6) + 0.075 * ((x - 1.6) ** 2)

    def d_right(x: float) -> float:
        return d_left(x - 1.75)

    # --- Panel (a): Rising demand for labor, wages rise ---
    ax1 = c.add_axes(
        *boxes[0], xlim=(0.0, 10.0), ylim=(0.0, 10.2),
        xlabel="劳动数量", ylabel="工资率",
        panel_title="(a) 劳动需求上升，工资上涨",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-48.0, xlabel_offset_y=78.0,
    )

    q0_a = _solve_x(d_left, s_fn, 1.5, 8.5)
    w0_a = s_fn(q0_a)
    q1_a = _solve_x(d_right, s_fn, 2.5, 9.0)
    w1_a = s_fn(q1_a)

    ax1.drop_lines(
        q0_a, w0_a, to_x=True, to_y=True,
        x_label="*Q*_{0}", y_label="*W*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax1.drop_lines(
        q1_a, w1_a, to_x=True, to_y=True,
        x_label="*Q*_{1}", y_label="*W*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )

    ax1.plot_function(
        s_fn, 1.6, 8.2, n=110,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(8.0, 2.0), label_size=13.5,
    )
    ax1.plot_function(
        d_left, 1.8, 7.6, n=110,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(4.0, 12.0), label_anchor="middle",
        label_size=13.0, label_color=S.DEMAND_BLUE,
    )
    ax1.plot_function(
        d_right, 3.55, 9.25, n=110,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(4.0, 12.0), label_anchor="middle",
        label_size=13.0,
    )

    ax1.shift_arrow(7.45, 0.75, 8.95, 0.75, color=S.DEMAND_BLUE, arrow_key="blue", width=2.0)
    ax1.point(q0_a, w0_a, color=S.PRIMARY_NAVY, radius=4.8)
    ax1.point(q1_a, w1_a, color=S.DEMAND_BLUE, radius=5.0)

    # --- Panel (b): Falling demand for labor, sticky wages, and unemployment ---
    ax2 = c.add_axes(
        *boxes[1], xlim=(0.0, 10.0), ylim=(0.0, 10.2),
        xlabel="劳动数量", ylabel="工资率",
        panel_title="(b) 劳动需求下降、黏性工资与失业",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-48.0, xlabel_offset_y=78.0,
    )

    # Initial equilibrium on D0 (right curve) is (Q0, W0); new equilibrium on D1 (left curve) is (Q1, W1)
    q0_b = q1_a
    w0_b = w1_a
    q1_b = q0_a
    w1_b = w0_a
    # At sticky wage W0, quantity demanded on D1 is Q2
    q2_b = _solve_y(d_left, w0_b, 1.5, q1_b)

    ax2.drop_lines(
        q0_b, w0_b, to_x=True, to_y=True,
        x_label="*Q*_{0}", y_label="*W*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(2.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax2.drop_lines(
        q1_b, w1_b, to_x=True, to_y=True,
        x_label="*Q*_{1}", y_label="*W*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax2.drop_lines(
        q2_b, w0_b, to_x=True, to_y=False,
        x_label="*Q*_{2}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.4,
        x_label_offset=(-2.0, 18.0),
        font_size=12.5,
    )

    ax2.plot_function(
        s_fn, 1.6, 8.2, n=110,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(8.0, 2.0), label_size=13.5,
    )
    ax2.plot_function(
        d_right, 3.55, 9.25, n=110,
        color=S.DEMAND_BLUE_LIGHT, width=2.6,
        label="*D*_{0}", label_at="end", label_offset=(4.0, 12.0), label_anchor="middle",
        label_size=13.0, label_color=S.DEMAND_BLUE,
    )
    ax2.plot_function(
        d_left, 1.8, 7.6, n=110,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(4.0, 12.0), label_anchor="middle",
        label_size=13.0,
    )

    # Shift arrow D0 -> D1 pointing left
    ax2.shift_arrow(8.95, 0.75, 7.45, 0.75, color=S.DEMAND_BLUE, arrow_key="blue", width=2.0)

    # Unemployment bracket below Q2..Q0 (matching original Figure 21.7(b))
    p1x, py_base = ax2.pt(q2_b, 0.0)
    p2x, _ = ax2.pt(q0_b, 0.0)
    by = py_base + 30.0
    mx = (p1x + p2x) / 2.0
    c.add(
        "annotations",
        f'<path d="M {p1x:.1f},{by:.1f} L {p1x:.1f},{by + 7.5:.1f} '
        f'L {p2x:.1f},{by + 7.5:.1f} L {p2x:.1f},{by:.1f}" '
        f'fill="none" stroke="{S.HIGHLIGHT_AMBER}" stroke-width="1.8" stroke-linejoin="round"/>',
    )
    c.add_text(
        mx, by + 21.0, "失业（*Q*_{0} − *Q*_{2}）",
        font_size=11.5, color=S.HIGHLIGHT_AMBER, weight="700", anchor="middle",
    )

    ax2.point(q0_b, w0_b, color=S.PRIMARY_NAVY, radius=4.8)
    ax2.point(q1_b, w1_b, color=S.PRIMARY_NAVY, radius=4.5)
    ax2.point(q2_b, w0_b, color=S.DEMAND_BLUE, radius=5.0)

    return c.save(MEDIA_ZH / "CNX_Econ3e_C21_014.svg")


# =============================================================================
# 4. Figure 21.8: Unexpected Productivity Changes and Unemployment
# (CNX_Econ3e_C21_015)
# =============================================================================

def gen_fig_21_8_productivity_shocks() -> Path:
    c = S.EconCanvas(
        width=1040,
        height=550,
        title="意外的生产率变动与失业",
        subtitle="生产率停止上升而工资仍按惯性上涨会造成失业（a）；生产率意外提高而工资滞后调整则带来岗位充裕与低失业（b）",
    )
    boxes = c.add_panel_grid(
        rows=1, cols=2,
        margin_left=82, margin_right=36,
        margin_top=104, margin_bottom=78,
        h_gap=92,
    )

    # --- Panel (a): Productivity rises, and then stops rising ---
    ax1 = c.add_axes(
        *boxes[0], xlim=(0.0, 10.0), ylim=(0.0, 10.6),
        xlabel="劳动数量", ylabel="工资率",
        panel_title="(a) 生产率上升后突然停止增长",
        panel_title_offset_y=-24.0,
    )
    ax1.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-48.0, xlabel_offset_y=48.0,
    )

    def sa(x: float) -> float:
        return 2.40 + 1.85 * (x - 3.65)

    def da(x: float, shift: float) -> float:
        u = x - shift
        return 8.50 - 1.32 * (u - 2.60) + 0.048 * ((u - 2.60) ** 2)

    d0 = lambda x: da(x, -4.40)
    d1 = lambda x: da(x, -2.20)
    d2 = lambda x: da(x, 0.0)

    q0 = _solve_x(d0, sa, 1.0, 9.0)
    w0 = sa(q0)
    q1 = _solve_x(d1, sa, 2.0, 9.5)
    w1 = sa(q1)
    q2 = _solve_x(d2, sa, 2.5, 9.8)
    w2 = sa(q2)

    dw = (w2 - w0) / 2.0  # Constant expected wage-growth step!
    w3 = w2 + dw
    w4 = w2 + 2.0 * dw
    q3_s = _solve_y(sa, w3, 1.0, 9.8)
    q4_s = _solve_y(sa, w4, 1.0, 9.8)
    q4_d = _solve_y(d2, w4, 0.5, q2)
    assert q0 - q4_d >= 0.72, f"q0 - q4_d too tight: {q0 - q4_d:.2f}"
    assert q1 - q0 >= 0.65, f"q1 - q0 too tight: {q1 - q0:.2f}"
    assert q2 - q1 >= 0.65, f"q2 - q1 too tight: {q2 - q1:.2f}"

    # Drop lines for W0..W2, Q0..Q2
    for qv, wv, ql, wl in [
        (q0, w0, "*Q*_{0}", "*W*_{0}"),
        (q1, w1, "*Q*_{1}", "*W*_{1}"),
        (q2, w2, "*Q*_{2}", "*W*_{2}"),
    ]:
        ax1.drop_lines(
            qv, wv, to_x=True, to_y=True,
            x_label=ql, y_label=wl,
            color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
            dash="5,4", width=1.35,
            x_label_offset=(0.0, 18.0), y_label_offset=(-10.0, 0.0),
            font_size=12.0,
        )

    # Horizontal dashed line at W3 up to S
    ax1.drop_lines(
        q3_s, w3, to_x=False, to_y=True,
        y_label="*W*_{3}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.35,
        y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )
    # Horizontal dashed line at W4 across D2 to S, and vertical drop from D2 to Q4
    ax1.drop_lines(
        q4_s, w4, to_x=False, to_y=True,
        y_label="*W*_{4}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        y_label_offset=(-10.0, 0.0),
        font_size=12.0,
    )
    ax1.drop_lines(
        q4_d, w4, to_x=True, to_y=False,
        x_label="*Q*_{4}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(-2.0, 18.0),
        font_size=12.0,
    )

    # Curves
    ax1.plot_function(
        sa, 2.75, 7.65, n=80,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(7.0, 0.0), label_size=13.5,
    )
    ax1.plot_function(
        d0, 0.65, 6.25, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.3,
        label="*D*_{0}", label_at="end", label_offset=(7.0, 2.0), label_size=12.5,
        label_color=S.DEMAND_BLUE,
    )
    ax1.plot_function(
        d1, 1.30, 7.80, n=100,
        color=S.DEMAND_BLUE, width=2.5, opacity=0.82,
        label="*D*_{1}", label_at="end", label_offset=(7.0, 2.0), label_size=12.5,
    )
    ax1.plot_function(
        d2, 2.25, 9.10, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{2}", label_at="end", label_offset=(7.0, 2.0), label_size=12.5,
    )

    # Shift arrows along demand shifts (D0 -> D1 -> D2) placed in clean gaps
    ax1.shift_arrow(0.95, 6.45, 1.85, 7.00, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.55)
    ax1.shift_arrow(1.65, 8.20, 2.50, 8.75, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.55)
    ax1.shift_arrow(5.55, 2.05, 6.40, 2.60, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.55)
    ax1.shift_arrow(6.85, 3.25, 7.70, 3.80, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.55)

    # Unemployment bracket above W4 between Q4_d and Q4_s
    ax1.bracket_x(
        q4_d, q4_s, w4 + 0.16,
        label="失业",
        direction="up", depth_px=9.5,
        color=S.HIGHLIGHT_AMBER, font_size=12.5,
    )

    # Points
    ax1.point(q0, w0, color=S.PRIMARY_NAVY, radius=4.6)
    ax1.point(q1, w1, color=S.PRIMARY_NAVY, radius=4.6)
    ax1.point(q2, w2, color=S.PRIMARY_NAVY, radius=4.8)
    ax1.point(q4_d, w4, color=S.DEMAND_BLUE, radius=4.8)
    ax1.point(q4_s, w4, color=S.SUPPLY_CRIMSON, radius=4.8)

    # --- Panel (b): Productivity doesn't change, and then rises ---
    ax2 = c.add_axes(
        *boxes[1], xlim=(0.0, 10.0), ylim=(0.0, 10.6),
        xlabel="劳动数量", ylabel="工资率",
        panel_title="(b) 生产率停滞后意外上升",
        panel_title_offset_y=-24.0,
    )
    ax2.draw_axes(
        x_ticks=None, y_ticks=None, grid=False, origin_label=None,
        ylabel_pos="left", ylabel_offset_x=-48.0, xlabel_offset_y=48.0,
    )

    def sb(x: float) -> float:
        return 1.0 + 1.35 * (x - 2.3)

    def d0b(x: float) -> float:
        return 6.80 - 1.32 * (x - 1.8) + 0.085 * ((x - 1.8) ** 2)

    def d1b(x: float) -> float:
        return d0b(x - 1.85)

    q0_b = _solve_x(d0b, sb, 2.0, 8.0)
    w_b = sb(q0_b)
    q1_b = _solve_y(d1b, w_b, q0_b, 9.2)

    # Horizontal dashed line at wage W extending slightly past Q1
    ax2.drop_lines(
        q1_b + 1.35, w_b, to_x=False, to_y=True,
        y_label="*W*",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        y_label_offset=(-10.0, 0.0),
        font_size=12.5,
    )
    ax2.drop_lines(
        q0_b, w_b, to_x=True, to_y=False,
        x_label="*Q*_{0}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0),
        font_size=12.5,
    )
    ax2.drop_lines(
        q1_b, w_b, to_x=True, to_y=False,
        x_label="*Q*_{1}",
        color=S.ACCENT_PURPLE, label_color=S.PRIMARY_NAVY,
        dash="5,4", width=1.45,
        x_label_offset=(0.0, 18.0),
        font_size=12.5,
    )

    ax2.plot_function(
        sb, 2.5, 8.2, n=80,
        color=S.SUPPLY_CRIMSON, width=2.8,
        label="*S*", label_at="end", label_offset=(8.0, 0.0), label_size=13.5,
    )
    ax2.plot_function(
        d0b, 1.9, 7.2, n=100,
        color=S.DEMAND_BLUE_LIGHT, width=2.5,
        label="*D*_{0}", label_at="end", label_offset=(8.0, 2.0), label_size=13.0,
        label_color=S.DEMAND_BLUE,
    )
    ax2.plot_function(
        d1b, 3.2, 8.6, n=100,
        color=S.DEMAND_BLUE, width=2.9,
        label="*D*_{1}", label_at="end", label_offset=(8.0, 2.0), label_size=13.0,
    )

    # Shift arrows D0 -> D1
    ax2.shift_arrow(2.70, 5.75, 3.55, 6.40, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.6)
    ax2.shift_arrow(6.55, 2.30, 7.40, 2.95, color=S.PRIMARY_NAVY, arrow_key="navy", width=1.6)

    ax2.point(q0_b, w_b, label="*E*", offset=(-14.0, -14.0), anchor="end", color=S.PRIMARY_NAVY, radius=5.0, font_size=13.5)
    ax2.point(q1_b, w_b, color=S.DEMAND_BLUE, radius=5.0)

    # Clean teal bracket just above X-axis in open whitespace showing excess demand / low unemployment
    ax2.bracket_x(
        q0_b, q1_b, 1.15,
        label="岗位充裕（低失业）",
        direction="up", depth_px=7.5,
        color=S.ACCENT_TEAL, font_size=11.5,
    )

    return c.save(MEDIA_ZH / "CNX_Econ3e_C21_015.svg")


def generate_all() -> List[Path]:
    paths = [
        gen_fig_21_5_labor_equilibrium(),
        gen_fig_21_6_sticky_wages(),
        gen_fig_21_7_rising_vs_sticky(),
        gen_fig_21_8_productivity_shocks(),
    ]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
