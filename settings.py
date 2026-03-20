# -*- coding: utf-8 -*-
"""
游戏配置常量
集中管理所有游戏参数，便于调整和维护
"""

# 窗口设置
SCREEN_WIDTH = 800    # 窗口宽度
SCREEN_HEIGHT = 600   # 窗口高度
FPS = 60              # 游戏帧率

# 颜色定义 (RGB格式)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (100, 100, 100)

# 玩家设置
PLAYER_SIZE = 40       # 玩家大小
PLAYER_SPEED = 5       # 玩家移动速度
PLAYER_MAX_HP = 100    # 玩家最大血量
PLAYER_COLOR = BLUE    # 玩家颜色

# 敌人设置
ENEMY_SIZE = 35        # 敌人大小
ENEMY_SPEED = 2        # 敌人移动速度
ENEMY_COUNT = 5        # 敌人数量（不少于3个）
ENEMY_COLOR = RED      # 敌人颜色
ENEMY_DAMAGE = 10      # 敌人碰撞伤害

# 金币设置
COIN_SIZE = 25         # 金币大小
COIN_COLOR = YELLOW    # 金币颜色
COIN_SCORE = 10        # 每个金币的分数

# 界面设置
FONT_SIZE = 36         # 字体大小
UI_PADDING = 20        # UI边距