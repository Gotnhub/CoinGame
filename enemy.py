# -*- coding: utf-8 -*-
"""
敌人类
处理敌人的生成、移动和绘制
"""
import pygame
import random
from settings import *


class Enemy:
    def __init__(self, player_rect=None, existing_enemies=None):
        # 初始化敌人
        # player_rect: 玩家位置，用于确保敌人不会在玩家附近生成
        # existing_enemies: 已存在的敌人列表，用于确保新敌人不与现有敌人重叠
        self.size = ENEMY_SIZE
        self.speed = ENEMY_SPEED
        self.color = ENEMY_COLOR
        
        # 随机生成位置（确保不生成在玩家位置且不与其他敌人重叠）
        while True:
            x = random.randint(0, SCREEN_WIDTH - self.size)
            y = random.randint(0, SCREEN_HEIGHT - self.size)
            self.rect = pygame.Rect(x, y, self.size, self.size)
            
            # 检查是否与玩家重叠
            player_collision = False
            if player_rect is not None and self.rect.colliderect(player_rect):
                player_collision = True
            
            # 检查是否与其他敌人重叠
            enemy_collision = False
            if existing_enemies is not None:
                for enemy in existing_enemies:
                    if self.rect.colliderect(enemy.rect):
                        enemy_collision = True
                        break
            
            # 如果没有重叠，就用这个位置
            if not player_collision and not enemy_collision:
                break
    
    def update(self, player_rect):
        # 敌人朝玩家移动
        # player_rect: 玩家的矩形区域
        # 计算玩家与玩家的方向向量
        dx = player_rect.centerx - self.rect.centerx
        dy = player_rect.centery - self.rect.centery
        
        # 计算距离
        distance = (dx ** 2 + dy ** 2) ** 0.5
        
        # 防止除以零
        if distance != 0:
            # 归一化方向向量并移动
            dx = dx / distance * self.speed
            dy = dy / distance * self.speed
            
            # 更新位置
            self.rect.x += dx
            self.rect.y += dy
    
    def draw(self, screen):
        # 绘制敌人（红色矩形）
        pygame.draw.rect(screen, self.color, self.rect)
        # 绘制敌人边框
        pygame.draw.rect(screen, BLACK, self.rect, 2)


def create_enemies(count, player_rect):
    # 创建多个敌人
    # count: 敌人数量
    # player_rect: 玩家位置
    enemies = []
    for _ in range(count):
        # 传入已存在的敌人列表，确保新敌人不重叠
        enemies.append(Enemy(player_rect, enemies))
    return enemies