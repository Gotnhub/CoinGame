# enemy.py
# 敌人类定义

import pygame
import math
import random
from settings import ENEMY_SIZE, ENEMY_SPEED, ENEMY_COLOR, SCREEN_WIDTH, SCREEN_HEIGHT, BLACK


class Enemy:
    """敌人类，会追踪玩家移动"""
    
    def __init__(self, x, y):
        """
        初始化敌人
        
        参数:
            x: 初始X坐标
            y: 初始Y坐标
        """
        self.rect = pygame.Rect(x, y, ENEMY_SIZE, ENEMY_SIZE)
        self.speed = ENEMY_SPEED
        self.color = ENEMY_COLOR
        
        # 添加一些随机性，让敌人速度略有不同
        self.speed += random.uniform(-0.5, 0.5)
    
    def move_towards_player(self, player_rect):
        """
        向玩家移动
        
        参数:
            player_rect: 玩家的矩形对象
        """
        # 计算指向玩家的方向向量
        dx = player_rect.centerx - self.rect.centerx
        dy = player_rect.centery - self.rect.centery
        
        # 计算距离
        distance = math.sqrt(dx * dx + dy * dy)
        
        # 避免除零错误
        if distance == 0:
            return
        
        # 归一化方向向量并乘以速度
        dx = (dx / distance) * self.speed
        dy = (dy / distance) * self.speed
        
        # 移动敌人
        self.rect.x += dx
        self.rect.y += dy
        
        # 边界检测，确保敌人不会跑出屏幕
        self._keep_in_bounds()
    
    def _keep_in_bounds(self):
        """确保敌人在屏幕边界内"""
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
    
    def draw(self, screen):
        """
        绘制敌人
        
        参数:
            screen: pygame屏幕对象
        """
        # 绘制敌人主体（红色矩形）
        pygame.draw.rect(screen, self.color, self.rect)
        
        # 绘制边框
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        
        # 绘制一个X标记，让敌人看起来更有威胁感
        pygame.draw.line(screen, BLACK, 
                        (self.rect.left + 5, self.rect.top + 5),
                        (self.rect.right - 5, self.rect.bottom - 5), 2)
        pygame.draw.line(screen, BLACK,
                        (self.rect.right - 5, self.rect.top + 5),
                        (self.rect.left + 5, self.rect.bottom - 5), 2)
    
    def reset(self, x, y):
        """
        重置敌人位置
        
        参数:
            x: 新的X坐标
            y: 新的Y坐标
        """
        self.rect.x = x
        self.rect.y = y


class EnemyManager:
    """敌人管理类，管理所有敌人的生成和更新"""
    
    def __init__(self, count):
        """
        初始化敌人管理器
        
        参数:
            count: 敌人数量
        """
        self.enemies = []
        self.count = count
        self.spawn_distance_min = 200  # 敌人生成时与玩家的最小距离
    
    def spawn_enemies(self, player_rect):
        """
        生成所有敌人
        
        参数:
            player_rect: 玩家的矩形对象，用于确保敌人生成在远处
        """
        self.enemies = []
        for _ in range(self.count):
            x, y = self._get_spawn_position(player_rect)
            self.enemies.append(Enemy(x, y))
    
    def _get_spawn_position(self, player_rect):
        """
        获取一个合适的生成位置（距离玩家足够远，且不与其他敌人重叠）
        
        参数:
            player_rect: 玩家的矩形对象
            
        返回:
            tuple: (x, y) 坐标
        """
        max_attempts = 100
        for _ in range(max_attempts):
            x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
            y = random.randint(0, SCREEN_HEIGHT - ENEMY_SIZE)
            
            # 计算与玩家的距离
            dx = x - player_rect.centerx
            dy = y - player_rect.centery
            distance = math.sqrt(dx * dx + dy * dy)
            
            # 如果距离玩家不够远，跳过
            if distance < self.spawn_distance_min:
                continue
            
            # 检查是否与其他已生成的敌人重叠
            new_rect = pygame.Rect(x, y, ENEMY_SIZE, ENEMY_SIZE)
            overlap = False
            for enemy in self.enemies:
                if new_rect.colliderect(enemy.rect):
                    overlap = True
                    break
            
            # 如果没有重叠，返回这个位置
            if not overlap:
                return x, y
        
        # 如果找不到合适位置，随机返回一个位置
        return random.randint(0, SCREEN_WIDTH - ENEMY_SIZE), random.randint(0, SCREEN_HEIGHT - ENEMY_SIZE)
    
    def update(self, player_rect):
        """
        更新所有敌人
        
        参数:
            player_rect: 玩家的矩形对象
        """
        # 先让所有敌人计算移动
        for enemy in self.enemies:
            enemy.move_towards_player(player_rect)
        
        # 处理敌人之间的碰撞（防止重叠）
        self._resolve_enemy_collisions()
    
    def _resolve_enemy_collisions(self):
        """处理敌人之间的碰撞，让它们相互推开"""
        for i in range(len(self.enemies)):
            for j in range(i + 1, len(self.enemies)):
                enemy1 = self.enemies[i]
                enemy2 = self.enemies[j]
                
                # 检查是否碰撞
                if enemy1.rect.colliderect(enemy2.rect):
                    # 计算推开方向
                    dx = enemy2.rect.centerx - enemy1.rect.centerx
                    dy = enemy2.rect.centery - enemy1.rect.centery
                    distance = math.sqrt(dx * dx + dy * dy)
                    
                    if distance == 0:
                        # 如果完全重叠，随机推开
                        dx = random.choice([-1, 1])
                        dy = random.choice([-1, 1])
                        distance = 1
                    
                    # 归一化并设置推开距离
                    push_distance = 2  # 推开距离
                    dx = (dx / distance) * push_distance
                    dy = (dy / distance) * push_distance
                    
                    # 推开两个敌人
                    enemy1.rect.x -= dx
                    enemy1.rect.y -= dy
                    enemy2.rect.x += dx
                    enemy2.rect.y += dy
                    
                    # 确保不超出边界
                    enemy1._keep_in_bounds()
                    enemy2._keep_in_bounds()
    
    def draw(self, screen):
        """
        绘制所有敌人
        
        参数:
            screen: pygame屏幕对象
        """
        for enemy in self.enemies:
            enemy.draw(screen)
    
    def check_collision_with_player(self, player_rect):
        """
        检查是否有敌人与玩家碰撞
        
        参数:
            player_rect: 玩家的矩形对象
            
        返回:
            bool: 是否发生碰撞
        """
        for enemy in self.enemies:
            if enemy.rect.colliderect(player_rect):
                return True
        return False
    
    def reset(self, player_rect):
        """
        重置所有敌人
        
        参数:
            player_rect: 玩家的矩形对象
        """
        self.spawn_enemies(player_rect)
