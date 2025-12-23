#!/usr/bin/python
# -*- coding: utf-8 -*-

from code.Const import ENTITY_SPEED, ENTITY_SHOT_DELAY, WIN_HEIGHT
from code.EnemyShot import EnemyShot
from code.Entity import Entity


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.shot_delay = ENTITY_SHOT_DELAY[self.name]
        self.vertical_direction = 1  # usado apenas no Enemy3

    def move(self):
        # Movimento horizontal padrão
        self.rect.centerx -= ENTITY_SPEED[self.name]

        # Movimento especial do Enemy3
        if self.name == 'Enemy3':
            self.rect.centery += ENTITY_SPEED[self.name] * self.vertical_direction

            # Bateu embaixo → sobe
            if self.rect.bottom >= WIN_HEIGHT:
                self.vertical_direction = -1

            # Bateu em cima → desce com velocidade dobrada
            if self.rect.top <= 0:
                self.vertical_direction = 2

    def shoot(self):
        self.shot_delay -= 1
        if self.shot_delay == 0:
            self.shot_delay = ENTITY_SHOT_DELAY[self.name]
            return EnemyShot(
                name=f'{self.name}Shot',
                position=(self.rect.centerx, self.rect.centery)
            )
