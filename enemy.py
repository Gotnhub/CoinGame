# -*- coding: utf-8 -*-
"""
敌人模块
定义敌人类，敌人会追踪玩家
"""

import pygame
import math
import random
import config


class Enemy:
    """
    敌人类
    会持续朝玩家移动，红色矩形表示
    """
    
    def __init__(self):
        """初始化敌人"""
        self.size = config.ENEMY_SIZE
        self.speed = config.ENEMY_SPEED
        self.spawn()
    
    def spawn(self):
        """在地图边缘随机生成敌人位置"""
        side = random.randint(0, 3)
        
        if side == 0:
            self.x = random.randint(0, config.WINDOW_WIDTH - self.size)
            self.y = -self.size
        elif side == 1:
            self.x = config.WINDOW_WIDTH
            self.y = random.randint(0, config.WINDOW_HEIGHT - self.size)
        elif side == 2:
            self.x = random.randint(0, config.WINDOW_WIDTH - self.size)
            self.y = config.WINDOW_HEIGHT
        else:
            self.x = -self.size
            self.y = random.randint(0, config.WINDOW_HEIGHT - self.size)
    
    @property
    def rect(self):
        """获取敌人的碰撞矩形"""
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def update(self, player_x, player_y):
        """
        更新敌人位置，朝玩家移动
        player_x, player_y: 玩家的中心坐标
        """
        enemy_center_x = self.x + self.size // 2
        enemy_center_y = self.y + self.size // 2
        
        dx = player_x - enemy_center_x
        dy = player_y - enemy_center_y
        
        distance = math.sqrt(dx * dx + dy * dy)
        
        if distance > 0:
            dx = dx / distance
            dy = dy / distance
            
            self.x += dx * self.speed
            self.y += dy * self.speed
    
    def separate_from(self, other_enemy, separation_force=1.5):
        """
        与其他敌人分离，防止重叠
        other_enemy: 另一个敌人对象
        separation_force: 分离力度
        """
        if self.rect.colliderect(other_enemy.rect):
            my_center_x = self.x + self.size // 2
            my_center_y = self.y + self.size // 2
            other_center_x = other_enemy.x + other_enemy.size // 2
            other_center_y = other_enemy.y + other_enemy.size // 2
            
            dx = my_center_x - other_center_x
            dy = my_center_y - other_center_y
            
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance > 0:
                dx = dx / distance
                dy = dy / distance
                
                self.x += dx * separation_force
                self.y += dy * separation_force
    
    def draw(self, screen):
        """绘制敌人"""
        pygame.draw.rect(screen, config.COLOR_RED, self.rect)
        pygame.draw.rect(screen, config.COLOR_BLACK, self.rect, 2)
        
        eye_size = 4
        eye_y = self.y + 8
        left_eye_x = self.x + 6
        right_eye_x = self.x + self.size - 10
        
        pygame.draw.rect(screen, config.COLOR_WHITE, 
                        (left_eye_x, eye_y, eye_size, eye_size))
        pygame.draw.rect(screen, config.COLOR_WHITE, 
                        (right_eye_x, eye_y, eye_size, eye_size))


class EnemyManager:
    """
    敌人管理器
    管理多个敌人的生成和更新
    """
    
    def __init__(self):
        """初始化敌人管理器"""
        self.enemies = []
        self.spawn_enemies()
    
    def spawn_enemies(self):
        """生成所有敌人"""
        self.enemies = []
        for _ in range(config.ENEMY_COUNT):
            self.enemies.append(Enemy())
    
    def reset(self):
        """重置所有敌人"""
        self.spawn_enemies()
    
    def update(self, player):
        """更新所有敌人"""
        player_center_x = player.x + player.size // 2
        player_center_y = player.y + player.size // 2
        
        for enemy in self.enemies:
            enemy.update(player_center_x, player_center_y)
        
        for i, enemy1 in enumerate(self.enemies):
            for enemy2 in self.enemies[i + 1:]:
                enemy1.separate_from(enemy2)
                enemy2.separate_from(enemy1)
    
    def draw(self, screen):
        """绘制所有敌人"""
        for enemy in self.enemies:
            enemy.draw(screen)
    
    def check_collision(self, player):
        """
        检查玩家是否与任何敌人碰撞
        返回是否发生碰撞
        """
        for enemy in self.enemies:
            if player.rect.colliderect(enemy.rect):
                return True
        return False
