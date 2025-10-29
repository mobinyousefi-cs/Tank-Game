#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===========================================================================
Project: Tank Game in Python (Pygame)
File: entities.py
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs)
Created: 2025-10-29
Updated: 2025-10-29
License: MIT License (see LICENSE file for details)
===========================================================================

Game entities: Tank, Shell, Explosion.
===========================================================================
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Optional

import pygame as pg

from . import assets, physics, settings as S, terrain as T
from .utils import clamp, to_int_tuple


@dataclass
class Tank:
    x: float
    color: tuple[int, int, int]
    is_player: bool
    angle_deg: float = 45.0
    power: float = (S.POWER_MIN + S.POWER_MAX) * 0.5
    health: int = S.TANK_HEALTH

    def rect(self) -> pg.Rect:
        return pg.Rect(int(self.x - S.TANK_BASE_WIDTH // 2), 0, S.TANK_BASE_WIDTH, S.TANK_BASE_HEIGHT)

    def base_pos(self, terr: T.Terrain) -> pg.Vector2:
        r = self.rect()
        gy = terr.ground_y(int(self.x))
        return pg.Vector2(r.centerx, gy - S.TANK_BASE_HEIGHT // 2)

    def turret_tip(self, terr: T.Terrain) -> pg.Vector2:
        base = self.base_pos(terr)
        rad = math.radians(self.angle_deg)
        dx = math.cos(rad) * S.TANK_TURRET_LENGTH
        dy = -math.sin(rad) * S.TANK_TURRET_LENGTH
        return pg.Vector2(base.x + dx, base.y + dy)

    def move(self, dir_sign: int, dt: float, terr: T.Terrain) -> None:
        self.x += dir_sign * S.TANK_SPEED * dt
        self.x = clamp(self.x, S.TANK_BASE_WIDTH // 2, S.WIDTH - S.TANK_BASE_WIDTH // 2)
        # clamp to terrain slope (simple: stop if too steep)
        left = terr.ground_y(int(self.x - 1))
        right = terr.ground_y(int(self.x + 1))
        slope = (right - left) / 2.0
        if abs(slope) > S.MAX_SLOPE * 10:  # tune factor to gameplay feel
            self.x -= dir_sign * S.TANK_SPEED * dt

    def aim(self, delta_deg: float) -> None:
        self.angle_deg = clamp(self.angle_deg + delta_deg, 0.0, 180.0)

    def adjust_power(self, delta: float) -> None:
        self.power = clamp(self.power + delta, S.POWER_MIN, S.POWER_MAX)

    def take_damage(self, dmg: int) -> None:
        self.health = max(0, self.health - dmg)

    def is_dead(self) -> bool:
        return self.health <= 0


@dataclass
class Shell:
    proj: physics.Projectile
    sprite: pg.Surface

    def update(self, dt: float, wind_acc: float) -> None:
        self.proj.update(dt, wind_acc)

    def pos_int(self) -> tuple[int, int]:
        return to_int_tuple(self.proj.pos.x, self.proj.pos.y)


@dataclass
class Explosion:
    pos: pg.Vector2
    sprite: pg.Surface
    ttl: float = 0.35  # seconds

    def update(self, dt: float) -> None:
        self.ttl -= dt

    def alive(self) -> bool:
        return self.ttl > 0


class World:
    def __init__(self) -> None:
        self.terrain = T.Terrain(S.WIDTH, S.HEIGHT, S.SEED)
        self.player = Tank(x=S.WIDTH * 0.2, color=S.COLOR_PLAYER, is_player=True)
        self.enemy = Tank(x=S.WIDTH * 0.8, color=S.COLOR_ENEMY, is_player=False, angle_deg=135)
        self.wind_acc = 0.0
        self.shell: Optional[Shell] = None
        self.explosions: list[Explosion] = []
        self.surf_player = assets.make_tank_surface(S.COLOR_PLAYER)
        self.surf_enemy = assets.make_tank_surface(S.COLOR_ENEMY)
        self.surf_shell = assets.make_shell_surface()
        self.surf_explosion = assets.make_explosion_surface()
        self.turn_is_player: bool = True
        self.cooldown: float = 0.0

    def reset_wind(self) -> None:
        import random
        self.wind_acc = random.uniform(S.WIND_MIN, S.WIND_MAX)

    def update(self, dt: float) -> None:
        # cooldown
        self.cooldown = max(0.0, self.cooldown - dt)
        # shell physics
        if self.shell:
            self.shell.update(dt, self.wind_acc)
            cx, cy = self.shell.pos_int()
            # out of bounds
            if cx < 0 or cx >= S.WIDTH or cy >= S.HEIGHT:
                self.shell = None
                self.turn_is_player = not self.turn_is_player
                self.reset_wind()
            else:
                # collision with terrain
                if physics.circle_vs_mask((cx, cy), S.SHELL_RADIUS, self.terrain.mask):
                    self.terrain.carve_crater((cx, cy), S.CRATER_RADIUS)
                    self._explode(pg.Vector2(cx, cy))
                else:
                    # check hit tanks
                    for tank in (self.player, self.enemy):
                        base = tank.base_pos(self.terrain)
                        if pg.Vector2(cx, cy).distance_to(base) < S.CRATER_RADIUS:
                            self._explode(pg.Vector2(cx, cy))
                            break
        # explosions
        self.explosions[:] = [e for e in self.explosions if e.alive()]
        for e in self.explosions:
            e.update(dt)

    def _explode(self, pos: pg.Vector2) -> None:
        # apply damage
        for tank in (self.player, self.enemy):
            base = tank.base_pos(self.terrain)
            dmg = physics.apply_blast_damage(pos, base, S.BLAST_DAMAGE, S.CRATER_RADIUS * 1.8)
            if dmg:
                tank.take_damage(dmg)
        self.explosions.append(Explosion(pos=pos, sprite=self.surf_explosion.copy()))
        self.shell = None
        self.turn_is_player = not self.turn_is_player
        self.reset_wind()

    def can_fire(self) -> bool:
        return self.shell is None and self.cooldown <= 0.0

    def fire(self, shooter: Tank) -> None:
        if not self.can_fire():
            return
        tip = shooter.turret_tip(self.terrain)
        rad = math.radians(shooter.angle_deg)
        vel = pg.Vector2(math.cos(rad), -math.sin(rad)) * shooter.power
        self.shell = Shell(proj=physics.Projectile(pos=tip, vel=vel), sprite=self.surf_shell)
        self.cooldown = S.SHELL_COOLDOWN

    # --- AI ---
    def enemy_act(self, dt: float) -> None:
        # very simple AI: nudge angle toward player and fire occasionally
        if self.turn_is_player:
            return
        target = self.player.base_pos(self.terrain)
        base = self.enemy.base_pos(self.terrain)
        vec = target - base
        # naive ballistic aiming (ignore wind + gravity for simplicity)
        desired = math.degrees(math.atan2(-vec.y, vec.x))
        # clamp to 10..170 to avoid degenerate
        desired = max(10, min(170, desired))
        # smooth adjust
        if desired > self.enemy.angle_deg:
            self.enemy.aim(+20 * dt)
        else:
            self.enemy.aim(-20 * dt)
        # power heuristic
        self.enemy.power = max(S.POWER_MIN, min(S.POWER_MAX, vec.length() * 1.2))
        # fire when roughly aligned
        if abs(self.enemy.angle_deg - desired) < 3 and self.can_fire():
            self.fire(self.enemy)

    # --- Drawing helpers ---
    def draw_tank(self, screen: pg.Surface, tank: Tank) -> None:
        base = tank.base_pos(self.terrain)
        sprite = self.surf_player if tank.is_player else self.surf_enemy
        rect = sprite.get_rect(center=(int(base.x), int(base.y)))
        screen.blit(sprite, rect)
        # turret
        tip = tank.turret_tip(self.terrain)
        pg.draw.line(screen, tank.color, (base.x, base.y - 6), (tip.x, tip.y), 4)

    def draw(self, screen: pg.Surface) -> None:
        screen.blit(self.terrain.surface, (0, 0))
        self.draw_tank(screen, self.player)
        self.draw_tank(screen, self.enemy)
        if self.shell:
            cx, cy = self.shell.pos_int()
            screen.blit(self.surf_shell, self.shell.sprite.get_rect(center=(cx, cy)))
        for e in self.explosions:
            screen.blit(e.sprite, e.sprite.get_rect(center=(int(e.pos.x), int(e.pos.y))))
