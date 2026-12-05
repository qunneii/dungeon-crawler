import pygame

class Player():
    def __init__(self, x_coord, y_coord, width, height, velocity):
        self.x_coord = x_coord
        self.y_coord = y_coord
        self.width = width
        self.height = height
        self.velocity = velocity
        self.char_surface = pygame.Surface((self.width, self.height))
        self.char_rect = self.char_surface.get_rect(topleft = (self.x_coord, self.y_coord))