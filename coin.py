# -*- coding: utf-8 -*-
"""
金币模块
定义金币类，玩家收集金币获得分数
"""

import pygame
import random
import config


class Coin:
    """
    金币类
    玩家碰到金币后获得分数，金币会在新位置重新生成
    """
    
    def __init__(self):
        """初始化金币"""
        self.size = config.COIN_SIZE
        self.score = config.COIN_SCORE
        self.spawn()
    
    def spawn(self):
        """在地图内随机位置生成金币"""
        margin = 50
        self.x = random.randint(margin, config.WINDOW_WIDTH - margin - self.size)
        self.y = random.randint(margin, config.WINDOW_HEIGHT - margin - self.size)
    
    @property
    def rect(self):
        """获取金币的碰撞矩形"""
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def respawn(self):
        """重新生成金币位置"""
        self.spawn()
    
    def draw(self, screen):
        """绘制金币（黄色圆形）"""
        center_x = self.x + self.size // 2
        center_y = self.y + self.size // 2
        radius = self.size // 2
        
        pygame.draw.circle(screen, config.COLOR_YELLOW, (center_x, center_y), radius)
        pygame.draw.circle(screen, config.COLOR_BLACK, (center_x, center_y), radius, 2)
        
        font = pygame.font.Font(None, 16)
        text = font.render("$", True, config.COLOR_BLACK)
        text_rect = text.get_rect(center=(center_x, center_y))
        screen.blit(text, text_rect)
    
    def check_collision(self, player):
        """
        检查玩家是否碰到金币
        返回是否发生碰撞
        """
        return player.rect.colliderect(self.rect)
