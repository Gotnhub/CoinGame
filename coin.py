# -*- coding: utf-8 -*-
"""
金币类
处理金币的生成和绘制
"""
import pygame
import random
from settings import *


class Coin:
    def __init__(self, player_rect=None, enemies=None):
        # 初始化金币
        # player_rect: 玩家位置，确保金币不会在玩家身上生成
        # enemies: 敌人列表，确保金币不会在敌人身上生成
        self.size = COIN_SIZE
        self.color = COIN_COLOR
        
        # 随机生成位置（确保不生成在玩家或敌人位置）
        while True:
            x = random.randint(0, SCREEN_WIDTH - self.size)
            y = random.randint(0, SCREEN_HEIGHT - self.size)
            self.rect = pygame.Rect(x, y, self.size, self.size)
            
            # 检查是否与玩家重叠
            player_collision = False
            if player_rect is not None and self.rect.colliderect(player_rect):
                player_collision = True
            
            # 检查是否与敌人重叠
            enemy_collision = False
            if enemies is not None:
                for enemy in enemies:
                    if self.rect.colliderect(enemy.rect):
                        enemy_collision = True
                        break
            
            # 如果没有重叠，就用这个位置
            if not player_collision and not enemy_collision:
                break
    
    def draw(self, screen):
        # 绘制金币（黄色圆形）
        pygame.draw.circle(
            screen,
            self.color,
            self.rect.center,
            self.size // 2
        )
        # 绘制金币边框
        pygame.draw.circle(
            screen,
            BLACK,
            self.rect.center,
            self.size // 2,
            2
        )
    
    def respawn(self, player_rect, enemies):
        # 金币被收集后重新生成
        self.__init__(player_rect, enemies)