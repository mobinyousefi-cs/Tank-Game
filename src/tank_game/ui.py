#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: ui.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

HUD and simple pause/quit overlay.
===========================================================================
"""
from __future__ import annotations

import pygame as pg

from . import settings as S


class HUD:
    def __init__(self) -> None:
        self.font = pg.font.Font(S.FONT_NAME, S.FONT_SIZE_HUD)

    def draw(self, screen: pg.Surface, *, angle: float, power: float, wind: float, p_hp: int, e_hp: int, turn_is_player: bool) -> None:
        txt = self.font.render(
            f"Angle: {angle:05.1f}°   Power: {power:05.1f}   Wind: {wind:+05.1f}   Player HP: {p_hp:3d}   Enemy HP: {e_hp:3d}   Turn: {'YOU' if turn_is_player else 'CPU'}",
            True,
            S.COLOR_UI,
        )
        screen.blit(txt, (16, 12))

    def draw_pause(self, screen: pg.Surface) -> None:
        overlay = pg.Surface(screen.get_size(), pg.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        screen.blit(overlay, (0, 0))
        big = pg.font.Font(S.FONT_NAME, 42)
        msg = big.render("Paused — ESC to resume, Q to quit", True, S.COLOR_UI)
        r = msg.get_rect(center=(S.WIDTH // 2, S.HEIGHT // 2))
        screen.blit(msg, r)
