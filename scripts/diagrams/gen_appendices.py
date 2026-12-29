# -*- coding: utf-8 -*-
"""
Unified Wave 3 Appendices (A-E) L2 Core Model Vector SVG Generator
for OpenStax *Principles of Economics 3e* (Simplified Chinese Edition).

Coverage per progress/media_catalog.json (19 L2 core model SVGs total):
  - Appendix A (appA_m63990, ch 101): 2 L2 SVGs  -> gen_appA.py
  - Appendix B (appB_m63992, ch 102): 6 L2 SVGs  -> gen_appB.py
  - Appendix C (appC_m63993, ch 103): 0 figures  (text/tables/formulas only)
  - Appendix D (appD_m64270, ch 104): 11 L2 SVGs -> gen_appD.py
  - Appendix E (appE_m00001, ch 105): 0 L2 SVGs  (2 L1 balance-sheet tables/charts)
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import List

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import gen_appA
import gen_appB
import gen_appD


def generate_all() -> List[Path]:
    paths: List[Path] = []
    print("=== Appendix A (2 L2 SVGs) ===")
    paths.extend(gen_appA.generate_all())
    print("\n=== Appendix B (6 L2 SVGs) ===")
    paths.extend(gen_appB.generate_all())
    print("\n=== Appendix D (11 L2 SVGs) ===")
    paths.extend(gen_appD.generate_all())
    print(f"\nTotal Appendices A-E L2 SVGs generated: {len(paths)}")
    return paths


if __name__ == "__main__":
    generate_all()
