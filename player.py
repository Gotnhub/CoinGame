# -*- coding: utf-8 -*-
"""
玩家模块
定义玩家类，处理玩家的移动和渲染
"""

import pygame
import config


class Player:
    """
    玩家类
    使用方向键控制移动，蓝色矩形表示
    """
    
    def __init__(self):
        """初始化玩家"""
        self.size = config.PLAYER_SIZE
        self.speed = config.PLAYER_SPEED
        self.max_health = config.PLAYER_MAX_HEALTH
        self.reset()
    
    def reset(self):
        """重置玩家状态"""
        self.x = config.WINDOW_WIDTH // 2 - self.size // 2
        self.y = config.WINDOW_HEIGHT // 2 - self.size // 2
        self.health = self.max_health
        self.invincible_timer = 0
    
    @property
    def rect(self):
        """获取玩家的碰撞矩形"""
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def take_damage(self):
        """
        玩家受到伤害
        返回是否成功受到伤害（无敌时间内不受伤）
        """
        if self.invincible_timer <= 0:
            self.health -= 1
            self.invincible_timer = 60
            return True
        return False
    
    def update(self, keys):
        """
        更新玩家状态
        keys: 按键状态字典
        """
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
        
        if self.x < 0:
            self.x = 0
        if self.x > config.WINDOW_WIDTH - self.size:
            self.x = config.WINDOW_WIDTH - self.size
        if self.y < 0:
            self.y = 0
        if self.y > config.WINDOW_HEIGHT - self.size:
            self.y = config.WINDOW_HEIGHT - self.size
    
    def draw(self, screen):
        """
        绘制玩家
        无敌时间内闪烁效果
        """
        if self.invincible_timer > 0 and (self.invincible_timer // 5) % 2 == 0:
            color = config.COLOR_WHITE
        else:
            color = config.COLOR_BLUE
        
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, config.COLOR_BLACK, self.rect, 2)
    
    def is_alive(self):
        """检查玩家是否存活"""
        return self.health > 0
