# -*- coding: utf-8 -*-
"""
游戏主逻辑类
管理游戏状态、更新和渲染
"""
import pygame
from settings import *
from player import Player
from enemy import Enemy, create_enemies
from coin import Coin


class Game:
    def __init__(self, screen):
        # 初始化游戏
        self.screen = screen  # 游戏窗口
        self.clock = pygame.time.Clock()  # 游戏时钟
        # 初始化字体 - 使用支持中文的字体
        import os
        windows_font_path = os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Fonts')
        
        # 优先直接加载字体文件（更可靠）
        font_loaded = False
        font_files_to_try = [
            ("msyh.ttc", None, "微软雅黑"),
            ("simsun.ttc", None, "宋体"),
            ("simhei.ttf", None, "黑体"),
        ]
        
        for font_file, index, font_name in font_files_to_try:
            try:
                font_path = os.path.join(windows_font_path, font_file)
                if index is not None:
                    self.font = pygame.font.Font(font_path, FONT_SIZE, index=index)
                    self.small_font = pygame.font.Font(font_path, FONT_SIZE - 8, index=index)
                else:
                    self.font = pygame.font.Font(font_path, FONT_SIZE)
                    self.small_font = pygame.font.Font(font_path, FONT_SIZE - 8)
                font_loaded = True
                break
            except Exception as e:
                continue
        
        # 如果字体文件加载失败，尝试使用SysFont
        if not font_loaded:
            try:
                self.font = pygame.font.SysFont("microsoftyahei", FONT_SIZE)
                self.small_font = pygame.font.SysFont("microsoftyahei", FONT_SIZE - 8)
            except:
                try:
                    self.font = pygame.font.SysFont("simsun", FONT_SIZE)
                    self.small_font = pygame.font.SysFont("simsun", FONT_SIZE - 8)
                except:
                    # 最后使用默认字体（可能不支持中文）
                    self.font = pygame.font.Font(None, FONT_SIZE)
                    self.small_font = pygame.font.Font(None, FONT_SIZE - 8)
        
        # 游戏状态
        self.state = "start"  # start: 开始界面, playing: 游戏中, game_over: 结束界面
        self.running = True  # 游戏是否运行
        
        # 游戏对象（在reset中初始化）
        self.player = None
        self.enemies = []
        self.coin = None
        self.damage_cooldown = {}  # 敌人伤害冷却
    
    def reset(self):
        # 重置游戏状态（用于重新开始）
        self.player = Player()
        self.enemies = create_enemies(ENEMY_COUNT, self.player.rect)
        self.coin = Coin(self.player.rect, self.enemies)
        self.damage_cooldown = {}
        self.state = "playing"
    
    def handle_events(self):
        # 处理事件
        for event in pygame.event.get():
            # 退出游戏
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                exit()
            
            # 按键按下事件
            if event.type == pygame.KEYDOWN:
                # 开始界面按任意键开始
                if self.state == "start":
                    self.reset()
                # 游戏结束按R重新开始
                elif self.state == "game_over":
                    if event.key == pygame.K_r:
                        self.reset()
    
    def update(self):
        # 更新游戏状态
        if self.state != "playing":
            return
        
        # 获取按键状态
        keys = pygame.key.get_pressed()
        
        # 移动玩家
        self.player.move(keys)
        
        # 更新敌人位置
        for enemy in self.enemies:
            enemy.update(self.player.rect)
        
        # 检测碰撞
        self.check_collisions()
    
    def check_collisions(self):
        # 检测碰撞
        # 玩家与金币碰撞
        if self.player.rect.colliderect(self.coin.rect):
            # 加分
            self.player.add_score(COIN_SCORE)
            # 重新生成金币
            self.coin.respawn(self.player.rect, self.enemies)
        
        # 玩家与敌人碰撞
        for i, enemy in enumerate(self.enemies):
            if self.player.rect.colliderect(enemy.rect):
                # 检查伤害冷却
                if i not in self.damage_cooldown or self.damage_cooldown[i] <= 0:
                    # 掉血
                    self.player.take_damage(ENEMY_DAMAGE)
                    # 设置伤害冷却（防止连续掉血）
                    self.damage_cooldown[i] = 60  # 1秒
                else:
                    # 减少冷却时间
                    self.damage_cooldown[i] -= 1
        
        # 检查玩家是否死亡
        if not self.player.is_alive():
            self.state = "game_over"
    
    def draw(self):
        # 绘制
        # 清空屏幕
        self.screen.fill(WHITE)
        
        if self.state == "start":
            self.draw_start_screen()
        elif self.state == "playing":
            self.draw_game()
        elif self.state == "game_over":
            self.draw_game_over()
        
        # 更新显示
        pygame.display.flip()
    
    def draw_start_screen(self):
        # 绘制开始界面
        # 标题
        title_text = self.font.render("金币大作战", True, BLACK)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title_text, title_rect)
        
        # 提示
        hint_text = self.font.render("按任意键开始游戏", True, GRAY)
        hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(hint_text, hint_rect)
        
        # 操作说明
        help_text = self.font.render("使用方向键移动，收集金币，躲避敌人", True, GRAY)
        help_rect = help_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        self.screen.blit(help_text, help_rect)
    
    def draw_game(self):
        # 绘制游戏画面
        # 绘制金币
        self.coin.draw(self.screen)
        
        # 绘制敌人
        for enemy in self.enemies:
            enemy.draw(self.screen)
        
        # 绘制玩家
        self.player.draw(self.screen)
        
        # 绘制UI
        self.draw_ui()
    
    def draw_game_over(self):
        # 绘制游戏结束界面
        # 先绘制最后的游戏画面
        self.draw_game()
        
        # 半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)  # 透明度
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # 游戏结束文字
        game_over_text = self.font.render("游戏结束", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(game_over_text, game_over_rect)
        
        # 最终分数
        score_text = self.font.render(f"最终得分: {self.player.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        # 重新开始提示
        restart_text = self.font.render("按 R 键重新开始", True, GRAY)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        self.screen.blit(restart_text, restart_rect)
    
    def draw_ui(self):
        # 绘制UI：分数和血量
        # 分数
        score_text = self.font.render(f"分数: {self.player.score}", True, BLACK)
        score_rect = score_text.get_rect(topleft=(UI_PADDING, UI_PADDING))
        self.screen.blit(score_text, score_rect)
        
        # 血量背景
        hp_background = pygame.Rect(
            UI_PADDING,
            UI_PADDING + FONT_SIZE,
            200,
            25
        )
        pygame.draw.rect(self.screen, GRAY, hp_background)
        
        # 血量条
        hp_width = int(200 * (self.player.hp / self.player.max_hp))
        hp_rect = pygame.Rect(
            UI_PADDING,
            UI_PADDING + FONT_SIZE,
            hp_width,
            25
        )
        pygame.draw.rect(self.screen, RED if hp_width < 60 else GREEN, hp_rect)
        
        # 血量文字
        hp_text = self.small_font.render(f"HP: {self.player.hp}/{self.player.max_hp}", True, BLACK)
        hp_text_rect = hp_text.get_rect(
            topleft=(UI_PADDING + 210, UI_PADDING + FONT_SIZE - 5)
        )
        self.screen.blit(hp_text, hp_text_rect)
    
    def run(self):
        # 游戏主循环
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)