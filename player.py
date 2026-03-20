# player.py
# 玩家类定义

import pygame
from settings import PLAYER_SIZE, PLAYER_SPEED, PLAYER_MAX_HEALTH, PLAYER_COLOR, SCREEN_WIDTH, SCREEN_HEIGHT


class Player:
    """玩家类，控制角色的移动和状态"""
    
    def __init__(self, x, y):
        """
        初始化玩家
        
        参数:
            x: 初始X坐标
            y: 初始Y坐标
        """
        self.rect = pygame.Rect(x, y, PLAYER_SIZE, PLAYER_SIZE)
        self.speed = PLAYER_SPEED
        self.max_health = PLAYER_MAX_HEALTH
        self.health = PLAYER_MAX_HEALTH
        self.color = PLAYER_COLOR
        
        # 无敌时间（受伤后的短暂保护期）
        self.invincible_time = 0
        self.invincible_duration = 60  # 1秒（60帧）
    
    def move(self, keys):
        """
        根据按键移动玩家
        
        参数:
            keys: pygame.key.get_pressed()返回的按键状态
        """
        # 保存当前位置，用于碰撞检测后的恢复
        old_x = self.rect.x
        old_y = self.rect.y
        
        # 根据方向键移动
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        
        # 边界检测，防止玩家跑出屏幕
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
    
    def take_damage(self):
        """
        玩家受到伤害
        
        返回:
            bool: 是否成功造成伤害（考虑无敌时间）
        """
        # 如果处于无敌状态，不受伤
        if self.invincible_time > 0:
            return False
        
        self.health -= 1
        self.invincible_time = self.invincible_duration
        return True
    
    def update(self):
        """更新玩家状态（每帧调用）"""
        # 减少无敌时间
        if self.invincible_time > 0:
            self.invincible_time -= 1
    
    def draw(self, screen):
        """
        绘制玩家
        
        参数:
            screen: pygame屏幕对象
        """
        # 无敌时闪烁效果
        if self.invincible_time > 0 and self.invincible_time % 10 < 5:
            # 闪烁时显示半透明或不同颜色
            flash_color = (200, 200, 255)
            pygame.draw.rect(screen, flash_color, self.rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
        
        # 绘制边框
        pygame.draw.rect(screen, BLACK, self.rect, 2)
    
    def is_alive(self):
        """
        检查玩家是否存活
        
        返回:
            bool: 生命值是否大于0
        """
        return self.health > 0
    
    def reset(self, x, y):
        """
        重置玩家状态
        
        参数:
            x: 重置后的X坐标
            y: 重置后的Y坐标
        """
        self.rect.x = x
        self.rect.y = y
        self.health = self.max_health
        self.invincible_time = 0


# 导入BLACK用于绘制边框
from settings import BLACK
