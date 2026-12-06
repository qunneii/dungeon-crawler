import pygame

class Player:
    def __init__(self, x_coord, y_coord, width, height, speed):
        self.x_coord = x_coord
        self.y_coord = y_coord
        self.width = width
        self.height = height
        self.speed = speed
        self.char_surface = pygame.Surface((self.width, self.height))
        self.char_rect = self.char_surface.get_rect(topleft = (self.x_coord, self.y_coord))

    def move(self):
        self.direction = pygame.math.Vector2(0, 0) #represents direction vector. 0,0 means that the player is stationary

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.char_rect.y -= self.speed
            self.direction.y -= 1 #1 is a constant value. +1 - goes down or right, -1 - goes left or up, 0 -stays still
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.char_rect.y += self.speed
            self.direction.y += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.char_rect.x -= self.speed
            self.direction.x -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.char_rect.x += self.speed
            self.direction.x += 1

        if self.direction.length_squared() > 0: #используем length_squared(), а не length() чтобы комп не делал лишних тяжелых вычислений
            self.direction = self.direction.normalize()