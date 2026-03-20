# -*- coding: utf-8 -*-
"""
游戏管理模块
管理游戏状态、界面和主要逻辑
"""

import pygame
import sys
import config
from player import Player
from enemy import EnemyManager
from coin import Coin


class GameState:
    """游戏状态枚举"""
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2


class Game:
    """
    游戏主类
    管理游戏循环、状态切换和渲染
    """
    
    def __init__(self):
        """初始化游戏"""
        pygame.init()
        
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pygame.display.set_caption("金币收集游戏 - Coin Game")
        
        self.clock = pygame.time.Clock()
        
        try:
            self.font_large = pygame.font.SysFont("simhei", config.FONT_SIZE_LARGE)
            self.font_medium = pygame.font.SysFont("simhei", config.FONT_SIZE_MEDIUM)
            self.font_small = pygame.font.SysFont("simhei", config.FONT_SIZE_SMALL)
        except:
            self.font_large = pygame.font.Font(None, config.FONT_SIZE_LARGE)
            self.font_medium = pygame.font.Font(None, config.FONT_SIZE_MEDIUM)
            self.font_small = pygame.font.Font(None, config.FONT_SIZE_SMALL)
        
        self.state = GameState.MENU
        self.score = 0
        self.high_score = 0
        
        self.player = Player()
        self.enemy_manager = EnemyManager()
        self.coin = Coin()
    
    def reset_game(self):
        """重置游戏状态"""
        self.score = 0
        self.player.reset()
        self.enemy_manager.reset()
        self.coin.spawn()
        self.state = GameState.PLAYING
    
    def handle_events(self):
        """处理游戏事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if self.state == GameState.MENU:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.reset_game()
                
                elif self.state == GameState.GAME_OVER:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
        
        return True
    
    def update(self):
        """更新游戏逻辑"""
        if self.state != GameState.PLAYING:
            return
        
        keys = pygame.key.get_pressed()
        self.player.update(keys)
        
        self.enemy_manager.update(self.player)
        
        if self.coin.check_collision(self.player):
            self.score += self.coin.score
            self.coin.respawn()
        
        if self.enemy_manager.check_collision(self.player):
            if self.player.take_damage():
                pass
        
        if not self.player.is_alive():
            if self.score > self.high_score:
                self.high_score = self.score
            self.state = GameState.GAME_OVER
    
    def draw_menu(self):
        """绘制开始菜单"""
        self.screen.fill(config.COLOR_DARK_GRAY)
        
        title = self.font_large.render("金币收集游戏", True, config.COLOR_YELLOW)
        title_rect = title.get_rect(center=(config.WINDOW_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        instructions = [
            "游戏说明:",
            "使用 方向键 或 WASD 移动角色",
            "收集金币获得分数",
            "躲避红色敌人",
            "碰到敌人会掉血，血量为0时游戏结束",
            "",
            "按 空格键 或 回车键 开始游戏"
        ]
        
        y_offset = 250
        for line in instructions:
            text = self.font_small.render(line, True, config.COLOR_WHITE)
            text_rect = text.get_rect(center=(config.WINDOW_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 35
        
        if self.high_score > 0:
            high_score_text = self.font_medium.render(
                f"最高分: {self.high_score}", True, config.COLOR_GREEN)
            high_score_rect = high_score_text.get_rect(
                center=(config.WINDOW_WIDTH // 2, 500))
            self.screen.blit(high_score_text, high_score_rect)
    
    def draw_game(self):
        """绘制游戏画面"""
        self.screen.fill(config.COLOR_GRAY)
        
        self.coin.draw(self.screen)
        self.enemy_manager.draw(self.screen)
        self.player.draw(self.screen)
        
        self.draw_hud()
    
    def draw_hud(self):
        """绘制游戏界面信息（分数和生命值）"""
        score_text = self.font_small.render(f"分数: {self.score}", True, config.COLOR_WHITE)
        self.screen.blit(score_text, (10, 10))
        
        health_text = self.font_small.render("生命: ", True, config.COLOR_WHITE)
        self.screen.blit(health_text, (10, 40))
        
        for i in range(self.player.max_health):
            x = 70 + i * 25
            if i < self.player.health:
                pygame.draw.rect(self.screen, config.COLOR_RED, (x, 42, 20, 20))
            else:
                pygame.draw.rect(self.screen, config.COLOR_DARK_GRAY, (x, 42, 20, 20))
            pygame.draw.rect(self.screen, config.COLOR_WHITE, (x, 42, 20, 20), 1)
    
    def draw_game_over(self):
        """绘制游戏结束画面"""
        self.screen.fill(config.COLOR_DARK_GRAY)
        
        title = self.font_large.render("游戏结束", True, config.COLOR_RED)
        title_rect = title.get_rect(center=(config.WINDOW_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        score_text = self.font_medium.render(f"最终得分: {self.score}", True, config.COLOR_YELLOW)
        score_rect = score_text.get_rect(center=(config.WINDOW_WIDTH // 2, 250))
        self.screen.blit(score_text, score_rect)
        
        if self.score >= self.high_score and self.score > 0:
            new_record = self.font_small.render("新纪录!", True, config.COLOR_GREEN)
            new_record_rect = new_record.get_rect(center=(config.WINDOW_WIDTH // 2, 300))
            self.screen.blit(new_record, new_record_rect)
        
        high_score_text = self.font_small.render(
            f"最高分: {self.high_score}", True, config.COLOR_WHITE)
        high_score_rect = high_score_text.get_rect(
            center=(config.WINDOW_WIDTH // 2, 350))
        self.screen.blit(high_score_text, high_score_rect)
        
        restart_text = self.font_small.render(
            "按 空格键 或 回车键 重新开始", True, config.COLOR_WHITE)
        restart_rect = restart_text.get_rect(
            center=(config.WINDOW_WIDTH // 2, 450))
        self.screen.blit(restart_text, restart_rect)
        
        menu_text = self.font_small.render(
            "按 ESC 返回主菜单", True, config.COLOR_WHITE)
        menu_rect = menu_text.get_rect(
            center=(config.WINDOW_WIDTH // 2, 490))
        self.screen.blit(menu_text, menu_rect)
    
    def draw(self):
        """根据游戏状态绘制画面"""
        if self.state == GameState.MENU:
            self.draw_menu()
        elif self.state == GameState.PLAYING:
            self.draw_game()
        elif self.state == GameState.GAME_OVER:
            self.draw_game_over()
        
        pygame.display.flip()
    
    def run(self):
        """运行游戏主循环"""
        running = True
        
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(config.FPS)
        
        pygame.quit()
        sys.exit()
