# game.py
# 游戏逻辑管理

import pygame
import random
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, 
    ENEMY_COUNT, STATE_MENU, STATE_PLAYING, STATE_GAME_OVER
)
from player import Player
from enemy import EnemyManager
from coin import Coin


class Game:
    """游戏主类，管理游戏状态和逻辑"""
    
    def __init__(self):
        """初始化游戏"""
        # 初始化pygame
        pygame.init()
        
        # 创建游戏窗口
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("金币大作战")
        
        # 创建时钟对象，用于控制帧率
        self.clock = pygame.time.Clock()
        
        # 字体对象（用于显示文字）
        # 尝试使用系统自带的中文字体，如果没有则使用默认字体
        self.font = self._get_font(36)
        self.big_font = self._get_font(72)
        
        # 初始化游戏状态和对象
        self._init_game_state()
    
    def _get_font(self, size):
        """
        获取支持中文的字体
        
        参数:
            size: 字体大小
            
        返回:
            Font: pygame字体对象
        """
        # 尝试使用常见的中文字体
        chinese_fonts = [
            "microsoftyahei",  # 微软雅黑
            "microsoftyaheiui",
            "simhei",          # 黑体
            "simsun",          # 宋体
            "nsimsun",
            "simkai",          # 楷体
            "simfang",         # 仿宋
        ]
        
        available_fonts = pygame.font.get_fonts()
        
        for font_name in chinese_fonts:
            if font_name in available_fonts:
                try:
                    return pygame.font.SysFont(font_name, size)
                except:
                    pass
        
        # 如果没有找到中文字体，使用默认字体
        # 默认字体不支持中文，会显示方框
        return pygame.font.Font(None, size)
    
    def _init_game_state(self):
        """初始化游戏状态和对象"""
        # 游戏状态
        self.state = STATE_MENU
        self.score = 0
        
        # 游戏对象
        self.player = None
        self.enemy_manager = None
        self.coin = None
        
        # 初始化游戏对象
        self._init_game_objects()
    
    def _init_game_objects(self):
        """初始化游戏对象"""
        # 创建玩家（放在屏幕中央）
        player_x = SCREEN_WIDTH // 2 - 20
        player_y = SCREEN_HEIGHT // 2 - 20
        self.player = Player(player_x, player_y)
        
        # 创建敌人管理器
        self.enemy_manager = EnemyManager(ENEMY_COUNT)
        
        # 创建金币
        self.coin = Coin(100, 100)
    
    def start_game(self):
        """开始新游戏"""
        self.state = STATE_PLAYING
        self.score = 0
        
        # 重置玩家
        player_x = SCREEN_WIDTH // 2 - 20
        player_y = SCREEN_HEIGHT // 2 - 20
        self.player.reset(player_x, player_y)
        
        # 重新生成敌人
        self.enemy_manager.reset(self.player.rect)
        
        # 重新生成金币
        self.coin.respawn(self.player.rect, self.enemy_manager)
    
    def game_over(self):
        """游戏结束"""
        self.state = STATE_GAME_OVER
    
    def update(self):
        """更新游戏逻辑（每帧调用）"""
        if self.state != STATE_PLAYING:
            return
        
        # 获取按键状态
        keys = pygame.key.get_pressed()
        
        # 更新玩家
        self.player.move(keys)
        self.player.update()
        
        # 更新敌人
        self.enemy_manager.update(self.player.rect)
        
        # 更新金币动画
        self.coin.update()
        
        # 检查玩家与金币的碰撞
        if self.coin.check_collision(self.player.rect):
            self.score += self.coin.score_value
            self.coin.respawn(self.player.rect, self.enemy_manager)
        
        # 检查玩家与敌人的碰撞
        if self.enemy_manager.check_collision_with_player(self.player.rect):
            if self.player.take_damage():
                # 如果玩家死亡
                if not self.player.is_alive():
                    self.game_over()
    
    def draw(self):
        """绘制游戏画面"""
        # 填充背景色
        self.screen.fill((240, 240, 240))
        
        if self.state == STATE_MENU:
            self._draw_menu()
        elif self.state == STATE_PLAYING:
            self._draw_playing()
        elif self.state == STATE_GAME_OVER:
            self._draw_game_over()
        
        # 更新显示
        pygame.display.flip()
    
    def _draw_menu(self):
        """绘制开始菜单"""
        # 绘制标题
        title = self.big_font.render("金币大作战", True, (0, 0, 128))
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title, title_rect)
        
        # 绘制说明文字
        instructions = [
            "使用方向键或WASD移动",
            "收集金币得分",
            "躲避红色敌人",
            "血量为0时游戏结束"
        ]
        
        y_offset = SCREEN_HEIGHT // 2
        for instruction in instructions:
            text = self.font.render(instruction, True, (64, 64, 64))
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 40
        
        # 绘制开始提示
        start_text = self.font.render("按空格键开始游戏", True, (0, 128, 0))
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4))
        self.screen.blit(start_text, start_rect)
    
    def _draw_playing(self):
        """绘制游戏进行中画面"""
        # 绘制游戏对象
        self.coin.draw(self.screen)
        self.enemy_manager.draw(self.screen)
        self.player.draw(self.screen)
        
        # 绘制分数
        score_text = self.font.render(f"分数: {self.score}", True, (0, 0, 0))
        self.screen.blit(score_text, (10, 10))
        
        # 绘制生命值
        health_text = self.font.render(f"生命: {self.player.health}/{self.player.max_health}", True, (255, 0, 0))
        self.screen.blit(health_text, (10, 50))
    
    def _draw_game_over(self):
        """绘制游戏结束画面"""
        # 先绘制游戏画面（作为背景）
        self.coin.draw(self.screen)
        self.enemy_manager.draw(self.screen)
        self.player.draw(self.screen)
        
        # 绘制半透明遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # 绘制游戏结束文字
        over_text = self.big_font.render("游戏结束", True, (255, 0, 0))
        over_rect = over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(over_text, over_rect)
        
        # 绘制最终分数
        score_text = self.font.render(f"最终分数: {self.score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        # 绘制重新开始提示
        restart_text = self.font.render("按空格键重新开始", True, (0, 255, 0))
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        self.screen.blit(restart_text, restart_rect)
    
    def handle_event(self, event):
        """
        处理游戏事件
        
        参数:
            event: pygame事件对象
            
        返回:
            bool: 是否继续运行游戏
        """
        if event.type == pygame.QUIT:
            return False
        
        if event.type == pygame.KEYDOWN:
            # 空格键用于开始游戏或重新开始
            if event.key == pygame.K_SPACE:
                if self.state == STATE_MENU:
                    self.start_game()
                elif self.state == STATE_GAME_OVER:
                    self.start_game()
            
            # ESC键用于退出
            if event.key == pygame.K_ESCAPE:
                return False
        
        return True
    
    def run(self):
        """游戏主循环"""
        running = True
        
        while running:
            # 处理事件
            for event in pygame.event.get():
                running = self.handle_event(event)
            
            # 更新游戏逻辑
            self.update()
            
            # 绘制画面
            self.draw()
            
            # 控制帧率
            self.clock.tick(60)
        
        # 退出pygame
        pygame.quit()
