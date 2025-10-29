#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: terrain.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Heightmap terrain with simple deformation (craters on impact).
===========================================================================
"""
from __future__ import annotations

import random
from typing import Tuple

import pygame as pg

from . import settings as S


class Terrain:
    def __init__(self, width: int, height: int, seed: int | None = None) -> None:
        self.width = width
        self.height = height
        if seed is not None:
            random.seed(seed)
        self.heights = self._generate_heightmap()
        self.surface = pg.Surface((width, height), pg.SRCALPHA)
        self.mask = pg.Mask((width, height), fill=False)
        self.redraw()

    def _generate_heightmap(self) -> list[int]:
        # midpoint displacement / random walk hybrid for gentle hills
        heights = [self.height - 100]
        for x in range(1, self.width, S.TERRAIN_STEP):
            delta = random.uniform(-S.TERRAIN_AMPLITUDE, S.TERRAIN_AMPLITUDE) * S.TERRAIN_SMOOTHING
            heights.append(int(max(self.height * 0.35, min(self.height * 0.9, heights[-1] + delta))))
        # upsample to per-pixel heights
        dense = [0] * self.width
        for i in range(len(heights) - 1):
            x0 = i * S.TERRAIN_STEP
            x1 = (i + 1) * S.TERRAIN_STEP
            h0, h1 = heights[i], heights[i + 1]
            for x in range(x0, min(x1, self.width)):
                t = (x - x0) / max(1, (x1 - x0))
                dense[x] = int(h0 + (h1 - h0) * t)
        # fill the tail
        for x in range(x1, self.width):  # type: ignore[name-defined]
            dense[x] = heights[-1]
        return dense

    def redraw(self) -> None:
        self.surface.fill((0, 0, 0, 0))
        # draw terrain polygon
        points = [(0, self.height)] + [(x, self.heights[x]) for x in range(self.width)] + [(self.width, self.height)]
        pg.draw.polygon(self.surface, S.COLOR_TERRAIN, points)
        # rebuild mask
        self.mask = pg.mask.from_surface(self.surface)

    def ground_y(self, x: int) -> int:
        x = max(0, min(self.width - 1, x))
        return self.heights[x]

    def carve_crater(self, center: Tuple[int, int], radius: int) -> None:
        cx, cy = center
        # lower the heightmap where within radius
        r2 = radius * radius
        for x in range(max(0, cx - radius), min(self.width, cx + radius)):
            # find current ground and see how far crater affects
            gy = self.heights[x]
            # compute circle intersection depth (simple)
            dx = x - cx
            dymax = int((r2 - dx * dx) ** 0.5) if dx * dx < r2 else 0
            # only carve above current ground if the crater center is above ground
            target_y = min(self.height, cy + dymax)
            if target_y > gy:
                self.heights[x] = target_y
        self.redraw()
