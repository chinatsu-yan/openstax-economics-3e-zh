# -*- coding: utf-8 -*-
"""
Chapter 01 L2 Core Model Vector SVG Diagrams
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Generates:
  - media_zh/CNX_Econ2e_C01_002.svg  (Figure 1.7: The Circular Flow Diagram)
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


def gen_fig_1_7_circular_flow() -> Path:
    """
    Figure 1.7: The Circular Flow Diagram (CNX_Econ2e_C01_002.svg)
    Faithful to OpenStax 3e Fig 1.7:
      - Left node: 家庭 (Households)
      - Right node: 企业 (Firms)
      - Outer ring (Goods & Services Market, counterclockwise):
          Top arc (Firms -> Households): A：商品与服务
          Bottom arc (Households -> Firms): B：商品与服务支付
      - Inner ring (Labor Market, counterclockwise):
          Bottom arc (Households -> Firms): C：劳动服务
          Top arc (Firms -> Households): D：工资、薪金与福利
    """
    c = S.EconCanvas(
        width=800,
        height=510,
        title="循环流量图",
        subtitle="家庭与企业在商品与服务市场和劳动力市场中的互动",
    )

    cx, cy = 400.0, 258.0
    box_w, box_h = 166.0, 74.0
    left_cx = 165.0
    right_cx = 635.0
    half_h = box_h / 2.0

    # Concentric elliptical arcs connecting top/bottom edges of Households and Firms
    # Outer ring (Goods & Services Market): blue (#0072B2)
    # Inner ring (Labor Market): teal (#0F766E)
    # Exact counterclockwise directions matching OpenStax Fig 1.7:
    #   A (top outer): Firms top-right -> Households top-left
    #   B (bottom outer): Households bottom-left -> Firms bottom-right
    #   D (top inner): Firms top-left -> Households top-right
    #   C (bottom inner): Households bottom-right -> Firms bottom-left

    top_y = cy - half_h - 3.0
    bot_y = cy + half_h + 3.0

    # Outer top arc (A): Firms (right_cx + 30, top_y) -> Households (left_cx - 30, top_y)
    # Using SVG elliptical arc A rx ry 0 0 0 (counterclockwise top arch)
    rx_out, ry_out = 265.0, 148.0
    rx_in, ry_in = 205.0, 102.0

    # Draw clean circular-elliptical flow arcs with smooth cubic Beziers for exact arrow tangent control
    # Top Outer (A): Firms -> Households
    p_a_start = (right_cx + 26.0, top_y)
    p_a_end = (left_cx - 26.0, top_y - 4.0)
    c.add(
        "flow",
        f'<path d="M {p_a_start[0]:.1f},{p_a_start[1]:.1f} '
        f'C {right_cx + 12:.1f},{cy - 208:.1f} {left_cx - 12:.1f},{cy - 208:.1f} '
        f'{p_a_end[0]:.1f},{p_a_end[1]:.1f}" '
        f'fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="3.2" '
        f'stroke-linecap="round" marker-end="url(#arrow-lg-blue)"/>',
    )

    # Bottom Outer (B): Households -> Firms
    p_b_start = (left_cx - 26.0, bot_y)
    p_b_end = (right_cx + 26.0, bot_y + 4.0)
    c.add(
        "flow",
        f'<path d="M {p_b_start[0]:.1f},{p_b_start[1]:.1f} '
        f'C {left_cx - 12:.1f},{cy + 208:.1f} {right_cx + 12:.1f},{cy + 208:.1f} '
        f'{p_b_end[0]:.1f},{p_b_end[1]:.1f}" '
        f'fill="none" stroke="{S.DEMAND_BLUE}" stroke-width="3.2" '
        f'stroke-linecap="round" marker-end="url(#arrow-lg-blue)"/>',
    )

    # Top Inner (D): Firms -> Households
    p_d_start = (right_cx - 26.0, top_y)
    p_d_end = (left_cx + 26.0, top_y - 4.0)
    c.add(
        "flow",
        f'<path d="M {p_d_start[0]:.1f},{p_d_start[1]:.1f} '
        f'C {right_cx - 42:.1f},{cy - 134:.1f} {left_cx + 42:.1f},{cy - 134:.1f} '
        f'{p_d_end[0]:.1f},{p_d_end[1]:.1f}" '
        f'fill="none" stroke="{S.ACCENT_TEAL}" stroke-width="3.0" '
        f'stroke-linecap="round" marker-end="url(#arrow-lg-teal)"/>',
    )

    # Bottom Inner (C): Households -> Firms
    p_c_start = (left_cx + 26.0, bot_y)
    p_c_end = (right_cx - 26.0, bot_y + 4.0)
    c.add(
        "flow",
        f'<path d="M {p_c_start[0]:.1f},{p_c_start[1]:.1f} '
        f'C {left_cx + 42:.1f},{cy + 134:.1f} {right_cx - 42:.1f},{cy + 134:.1f} '
        f'{p_c_end[0]:.1f},{p_c_end[1]:.1f}" '
        f'fill="none" stroke="{S.ACCENT_TEAL}" stroke-width="3.0" '
        f'stroke-linecap="round" marker-end="url(#arrow-lg-teal)"/>',
    )

    # Pill badges right on top/bottom apex of each arc (cubic Bezier apex at t=0.5:
    # y_apex = 0.25*y0 + 0.75*y_ctrl)
    y_a_apex = 0.25 * top_y + 0.75 * (cy - 208.0)  # ~94.5
    y_d_apex = 0.25 * top_y + 0.75 * (cy - 134.0)  # ~150.0
    y_c_apex = 0.25 * bot_y + 0.75 * (cy + 134.0)  # ~366.0
    y_b_apex = 0.25 * bot_y + 0.75 * (cy + 208.0)  # ~421.5

    c.add_badge(
        cx, y_a_apex, "A：商品与服务",
        bg="#FFFFFF", border=S.DEMAND_BLUE, color=S.DEMAND_BLUE,
        font_size=13.5, pad_x=14.0, pad_y=6.0,
    )
    c.add_badge(
        cx, y_d_apex, "D：工资、薪金与福利",
        bg="#FFFFFF", border=S.ACCENT_TEAL, color=S.ACCENT_TEAL,
        font_size=13.5, pad_x=14.0, pad_y=6.0,
    )
    c.add_badge(
        cx, y_c_apex, "C：劳动服务",
        bg="#FFFFFF", border=S.ACCENT_TEAL, color=S.ACCENT_TEAL,
        font_size=13.5, pad_x=14.0, pad_y=6.0,
    )
    c.add_badge(
        cx, y_b_apex, "B：商品与服务支付",
        bg="#FFFFFF", border=S.DEMAND_BLUE, color=S.DEMAND_BLUE,
        font_size=13.5, pad_x=14.0, pad_y=6.0,
    )

    # Center subtle market guide badge
    c.add(
        "fills",
        f'<rect x="{cx - 108:.1f}" y="{cy - 34:.1f}" width="216" height="68" rx="10" '
        f'fill="{S.PALETTE["bg_plot"]}" stroke="{S.PALETTE["border"]}" stroke-width="1.2" stroke-dasharray="4,3"/>',
    )
    c.add_text(
        cx, cy - 13.0, "外环：商品与服务市场（A、B）",
        font_size=12.0, color=S.DEMAND_BLUE, weight="600", anchor="middle",
    )
    c.add_text(
        cx, cy + 13.0, "内环：劳动力市场（C、D）",
        font_size=12.0, color=S.ACCENT_TEAL, weight="600", anchor="middle",
    )

    # Entity Boxes: Households (left) and Firms (right)
    c.add_flow_box(
        left_cx, cy, box_w, box_h,
        title="家庭",
        subtitle="Households",
        fill=S.PALETTE["blue_pale"],
        stroke=S.PRIMARY_NAVY,
        header_fill=S.PRIMARY_NAVY,
        title_size=16.0,
        subtitle_size=12.0,
    )
    c.add_flow_box(
        right_cx, cy, box_w, box_h,
        title="企业",
        subtitle="Firms",
        fill=S.PALETTE["teal_pale"],
        stroke=S.PRIMARY_NAVY,
        header_fill=S.PRIMARY_NAVY,
        title_size=16.0,
        subtitle_size=12.0,
    )

    out_path = MEDIA_ZH / "CNX_Econ2e_C01_002.svg"
    return c.save(out_path)


def generate_all() -> List[Path]:
    paths = [gen_fig_1_7_circular_flow()]
    for p in paths:
        info = S.validate_svg_file(p)
        print(f"Generated {info['file']} ({info['bytes']} B, texts={info['text_elements']}, ok={info['ok']})")
        if not info["ok"]:
            print("  WARN out_of_bounds:", info["out_of_bounds"])
    return paths


if __name__ == "__main__":
    generate_all()
