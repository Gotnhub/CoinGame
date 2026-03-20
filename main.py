# -*- coding: utf-8 -*-
"""
程序入口
初始化Pygame并启动游戏
"""
import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT
from game import Game


def main():
    # 初始化Pygame
    pygame.init()
    
    # 设置窗口标题
    pygame.display.set_caption("金币大作战")
    
    # 创建窗口
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # 创建游戏对象
    game = Game(screen)
    
    # 运行游戏
    game.run()
    
    # 退出Pygame
    pygame.quit()


if __name__ == "__main__":
    main()