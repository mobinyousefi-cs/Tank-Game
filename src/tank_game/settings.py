#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: settings.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Centralized configuration for gameplay and rendering.
===========================================================================
"""
from __future__ import annotations

# Window
WIDTH: int = 1000
HEIGHT: int = 600
FPS: int = 60
FULLSCREEN: bool = False
WINDOW_TITLE: str = "Tank Game — Pygame"

# World/Physics
GRAVITY: float = 200.0  # px/s^2
WIND_MIN: float = -80.0  # px/s^2 horizontal acceleration
WIND_MAX: float = 80.0
TERRAIN_STEP: int = 4  # horizontal resolution of heightmap
TERRAIN_AMPLITUDE: int = 90
TERRAIN_SMOOTHING: float = 0.55
CRATER_RADIUS: int = 24

# Tanks
TANK_SPEED: float = 120.0  # px/s
TANK_BASE_WIDTH: int = 40
TANK_BASE_HEIGHT: int = 16
TANK_TURRET_LENGTH: int = 26
TANK_HEALTH: int = 100
MAX_SLOPE: float = 0.9  # max climbable slope

# Shells
POWER_MIN: float = 200.0
POWER_MAX: float = 600.0
SHELL_RADIUS: int = 4
SHELL_COOLDOWN: float = 0.8  # seconds between shots (turn-gated anyway)
BLAST_DAMAGE: int = 34

# Colors (RGB)
COLOR_BG = (18, 18, 24)
COLOR_TERRAIN = (70, 120, 70)
COLOR_PLAYER = (90, 180, 255)
COLOR_ENEMY = (255, 120, 120)
COLOR_SHELL = (255, 240, 120)
COLOR_UI = (230, 230, 235)
COLOR_HUD_ACCENT = (140, 200, 255)

# Fonts
FONT_NAME = "freesansbold.ttf"
FONT_SIZE_HUD = 18

# Misc
SEED: int | None = None  # set to an int for deterministic terrain
