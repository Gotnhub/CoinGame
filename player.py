# -*- coding: utf-8 -*-
"""
玩家类
处理玩家的移动、绘制和状态管理
"""
import pygame
from settings import *


class Player:
    def __init__(self):
        # 初始化玩家
        # 设置玩家初始位置在屏幕中央
        self.rect = pygame.Rect(
            SCREEN_WIDTH // 2 - PLAYER_SIZE // 2,
            SCREEN_HEIGHT // 2 - PLAYER_SIZE // 2,
            PLAYER_SIZE,
            PLAYER_SIZE
        )
        self.speed = PLAYER_SPEED  # 移动速度
        self.hp = PLAYER_MAX_HP  # 当前血量
        self.max_hp = PLAYER_MAX_HP  # 最大血量
        self.score = 0  # 分数
    
    def move(self, keys):
        # 根据按键移动玩家
        # keys: pygame.key.get_pressed() 的结果
        # 方向键上下左右
        if keys[pygame.K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.x < SCREEN_WIDTH - PLAYER_SIZE:
            self.rect.x += self.speed
        if keys[pygame.K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.y < SCREEN_HEIGHT - PLAYER_SIZE:
            self.rect.y += self.speed
    
    def draw(self, screen):
        # 绘制玩家（蓝色矩形）
        pygame.draw.rect(screen, PLAYER_COLOR, self.rect)
        # 绘制玩家边框
        pygame.draw.rect(screen, BLACK, self.rect, 2)
    
    def take_damage(self, damage):
        # 受伤
        self.hp -= damage
        # 确保血量不低于0
        if self.hp < 0:
            self.hp = 0
    
    def add_score(self, points):
        # 增加分数
        self.score += points
    
    def is_alive(self):
        # 检查玩家是否还活着
        return self.hp > 0
    
    def reset(self):
        # 重置玩家状态（用于重新开始游戏）
        self.__init__()