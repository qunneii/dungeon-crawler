import pygame
from sys import exit
from entities.player import Player

SCREEN_W = 1000 #use SCREAMING_SNAKE_CASE for constant values
SCREEN_H = 800

class Game:
    def __init__(self):

        pygame.display.set_caption('Dungeon Crawler')

        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        self.clock = pygame.time.Clock()
        self.player = Player(0, 0, 50, 50, 5)
        self.running = True

    def handling_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False


    def draw(self):
        self.screen.fill('white')
        self.screen.blit(self.player.char_surface, (self.player.x_coord, self.player.y_coord))

    def run(self):
        while self.running:
            self.handling_events()
            self.draw()
            pygame.display.update()
            self.clock.tick(60)
        pygame.quit()
        exit()
            