#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: physics.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Physics helpers: projectile motion, collisions, and damage.
===========================================================================
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import pygame as pg

from . import settings as S


@dataclass
class Projectile:
    pos: pg.Vector2
    vel: pg.Vector2
    alive: bool = True

    def update(self, dt: float, wind_acc: float) -> None:
        # wind acts as horizontal acceleration, gravity vertical
        self.vel.x += wind_acc * dt
        self.vel.y += S.GRAVITY * dt
        self.pos += self.vel * dt


def circle_vs_mask(circle_center: tuple[int, int], radius: int, mask: pg.Mask) -> bool:
    cx, cy = circle_center
    # quick bounds check
    if cx < 0 or cy < 0 or cx >= mask.get_size()[0] or cy >= mask.get_size()[1]:
        return False
    # iterate a small square around circle center for collision
    r = radius
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                if 0 <= x < mask.get_size()[0] and 0 <= y < mask.get_size()[1]:
                    if mask.get_at((x, y)):
                        return True
    return False


def apply_blast_damage(center: pg.Vector2, target_pos: pg.Vector2, base_damage: int, falloff_radius: int) -> int:
    d = center.distance_to(target_pos)
    if d >= falloff_radius:
        return 0
    # linear falloff
    return max(0, int(base_damage * (1.0 - d / falloff_radius)))
