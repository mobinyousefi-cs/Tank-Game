#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: tests/test_basic.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Very small smoke tests.
===========================================================================
"""
from __future__ import annotations

import pygame as pg

from tank_game import settings as S
from tank_game.terrain import Terrain


def test_settings_ranges():
    assert S.POWER_MIN < S.POWER_MAX
    assert S.WIDTH > 100 and S.HEIGHT > 100


def test_terrain_mask():
    pg.init()
    terr = Terrain(320, 200)
    assert terr.mask is not None
    pg.quit()
