# -*- coding: utf-8 -*-
"""
金币收集游戏 - Coin Game
主入口文件

作者: CoinGame
描述: 一个简单的 2D 金币收集游戏
      使用方向键控制角色移动，收集金币获得分数，躲避敌人

运行方式:
    python main.py

依赖安装:
    pip install pygame
"""

from game import Game


def main():
    """程序入口"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
