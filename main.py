import pygame
from src.game import Game

pygame.init()

def main():
    game = Game()
    game.run()

if __name__ == '__main__': #means run only if this file was started directly, not imported
    main()