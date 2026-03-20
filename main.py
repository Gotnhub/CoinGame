# main.py
# 游戏入口文件
# 运行此文件启动游戏

from game import Game


def main():
    """
    游戏主函数
    创建游戏实例并运行游戏循环
    """
    # 创建游戏实例
    game = Game()
    
    # 运行游戏
    game.run()


if __name__ == "__main__":
    # 当直接运行此文件时执行main函数
    main()
