#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: assets.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Procedural minimalist assets (no external files required).
===========================================================================
"""
from __future__ import annotations

import pygame as pg

from . import settings as S


def make_tank_surface(color: tuple[int, int, int]) -> pg.Surface:
    surf = pg.Surface((S.TANK_BASE_WIDTH, S.TANK_BASE_HEIGHT), pg.SRCALPHA)
    pg.draw.rect(surf, color, (0, 4, S.TANK_BASE_WIDTH, S.TANK_BASE_HEIGHT - 4), border_radius=4)
    pg.draw.rect(surf, (0, 0, 0, 60), (0, 4, S.TANK_BASE_WIDTH, S.TANK_BASE_HEIGHT - 4), width=1, border_radius=4)
    # tracks
    pg.draw.rect(surf, (20, 20, 20), (2, S.TANK_BASE_HEIGHT - 6, S.TANK_BASE_WIDTH - 4, 4), border_radius=2)
    return surf


def make_shell_surface() -> pg.Surface:
    r = S.SHELL_RADIUS
    surf = pg.Surface((r * 2 + 2, r * 2 + 2), pg.SRCALPHA)
    pg.draw.circle(surf, S.COLOR_SHELL, (r + 1, r + 1), r)
    pg.draw.circle(surf, (0, 0, 0, 70), (r + 1, r + 1), r, 1)
    return surf


def make_explosion_surface(radius: int = 18) -> pg.Surface:
    surf = pg.Surface((radius * 2 + 2, radius * 2 + 2), pg.SRCALPHA)
    center = (radius + 1, radius + 1)
    pg.draw.circle(surf, (255, 210, 120), center, radius)
    pg.draw.circle(surf, (255, 150, 70), center, int(radius * 0.7))
    pg.draw.circle(surf, (255, 90, 60), center, int(radius * 0.4))
    return surf
