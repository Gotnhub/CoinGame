# coin.py
# 金币类定义

import pygame
import random
import math
from settings import COIN_SIZE, COIN_COLOR, COIN_SCORE, SCREEN_WIDTH, SCREEN_HEIGHT, BLACK


class Coin:
    """金币类，玩家收集后得分"""
    
    def __init__(self, x, y):
        """
        初始化金币
        
        参数:
            x: 初始X坐标
            y: 初始Y坐标
        """
        self.rect = pygame.Rect(x, y, COIN_SIZE, COIN_SIZE)
        self.color = COIN_COLOR
        self.score_value = COIN_SCORE
        
        # 动画效果
        self.animation_offset = 0
        self.animation_speed = 0.2
        self.animation_time = 0
    
    def update(self):
        """更新金币动画"""
        self.animation_time += self.animation_speed
        self.animation_offset = int(3 * math.sin(self.animation_time))
    
    def draw(self, screen):
        """
        绘制金币
        
        参数:
            screen: pygame屏幕对象
        """
        # 计算动画后的位置
        draw_rect = self.rect.copy()
        draw_rect.y += self.animation_offset
        
        # 绘制金币主体（圆形）
        center = draw_rect.center
        radius = COIN_SIZE // 2
        pygame.draw.circle(screen, self.color, center, radius)
        
        # 绘制边框
        pygame.draw.circle(screen, BLACK, center, radius, 2)
        
        # 绘制内部高光，让金币看起来更有立体感
        highlight_offset = radius // 3
        highlight_radius = radius // 3
        highlight_pos = (center[0] - highlight_offset, center[1] - highlight_offset)
        pygame.draw.circle(screen, WHITE, highlight_pos, highlight_radius)
    
    def respawn(self, player_rect, enemy_manager):
        """
        在随机位置重新生成金币
        
        参数:
            player_rect: 玩家的矩形对象
            enemy_manager: 敌人管理器，避免金币生成在敌人身上
        """
        max_attempts = 100
        for _ in range(max_attempts):
            x = random.randint(COIN_SIZE, SCREEN_WIDTH - COIN_SIZE * 2)
            y = random.randint(COIN_SIZE, SCREEN_HEIGHT - COIN_SIZE * 2)
            
            new_rect = pygame.Rect(x, y, COIN_SIZE, COIN_SIZE)
            
            # 检查是否与玩家重叠
            if new_rect.colliderect(player_rect):
                continue
            
            # 检查是否与任何敌人重叠
            collision_with_enemy = False
            for enemy in enemy_manager.enemies:
                if new_rect.colliderect(enemy.rect):
                    collision_with_enemy = True
                    break
            
            if not collision_with_enemy:
                self.rect.x = x
                self.rect.y = y
                return
        
        # 如果找不到完美位置，就随机生成
        self.rect.x = random.randint(COIN_SIZE, SCREEN_WIDTH - COIN_SIZE * 2)
        self.rect.y = random.randint(COIN_SIZE, SCREEN_HEIGHT - COIN_SIZE * 2)
    
    def check_collision(self, player_rect):
        """
        检查是否与玩家碰撞
        
        参数:
            player_rect: 玩家的矩形对象
            
        返回:
            bool: 是否发生碰撞
        """
        return self.rect.colliderect(player_rect)


# 导入WHITE用于高光
from settings import WHITE
