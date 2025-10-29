#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: utils.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Small helpers.
===========================================================================
"""
from __future__ import annotations

from typing import Tuple


def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def sign(v: float) -> int:
    return -1 if v < 0 else (1 if v > 0 else 0)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def to_int_tuple(x: float, y: float) -> Tuple[int, int]:
    return int(round(x)), int(round(y))
