import pygame
import sys

pygame.init()

screen_w = 1000
screen_h = 800


screen = pygame.display.set_mode((screen_w, screen_h))
pygame.display.set_caption('Dungeon Crawler')

char_test = pygame.Surface((50, 50))
char_test.fill('navyblue')
char_rect = pygame.Surface.get_rect(char_test)

clock = pygame.time.Clock()

def main():
    running = True
    while running == True:
        screen.fill('white')

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.blit(char_test, (char_rect.x, char_rect.y))
        pygame.display.update()
        clock.tick(60)
    pygame.quit()
    sys.exit()

if __name__ == "__main__": #means run only if this file was started directly, not imported
    main()