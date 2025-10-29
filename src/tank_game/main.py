#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: main.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Game entry-point and loop.
===========================================================================
"""
from __future__ import annotations

import sys
from typing import Tuple

import pygame as pg

from . import settings as S
from .entities import World
from .ui import HUD


class Game:
    def __init__(self) -> None:
        pg.init()
        flags = pg.FULLSCREEN if S.FULLSCREEN else 0
        self.screen = pg.display.set_mode((S.WIDTH, S.HEIGHT), flags)
        pg.display.set_caption(S.WINDOW_TITLE)
        self.clock = pg.time.Clock()
        self.world = World()
        self.hud = HUD()
        self.running = True
        self.paused = False
        self.world.reset_wind()

    def handle_input(self, dt: float) -> None:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False
            elif event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                self.paused = not self.paused
            elif event.type == pg.KEYDOWN and self.paused:
                if event.key == pg.K_q:
                    self.running = False
        if self.paused:
            return
        keys = pg.key.get_pressed()
        # movement only on player's turn
        if self.world.turn_is_player:
            if keys[pg.K_LEFT]:
                self.world.player.move(-1, dt, self.world.terrain)
            if keys[pg.K_RIGHT]:
                self.world.player.move(+1, dt, self.world.terrain)
            if keys[pg.K_UP]:
                self.world.player.aim(+60 * dt)
            if keys[pg.K_DOWN]:
                self.world.player.aim(-60 * dt)
            if keys[pg.K_a]:
                self.world.player.adjust_power(-200 * dt)
            if keys[pg.K_d]:
                self.world.player.adjust_power(+200 * dt)
            if keys[pg.K_SPACE]:
                self.world.fire(self.world.player)
        else:
            # enemy AI controls itself
            pass

    def update(self, dt: float) -> None:
        if self.paused:
            return
        self.world.update(dt)
        self.world.enemy_act(dt)

    def render(self) -> None:
        self.screen.fill(S.COLOR_BG)
        self.world.draw(self.screen)
        self.hud.draw(
            self.screen,
            angle=self.world.player.angle_deg,
            power=self.world.player.power,
            wind=self.world.wind_acc,
            p_hp=self.world.player.health,
            e_hp=self.world.enemy.health,
            turn_is_player=self.world.turn_is_player,
        )
        if self.paused:
            self.hud.draw_pause(self.screen)
        pg.display.flip()

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(S.FPS) / 1000.0
            self.handle_input(dt)
            self.update(dt)
            self.render()
        pg.quit()
        sys.exit(0)


def main() -> None:
    Game().run()


if __name__ == "__main__":
    main()
