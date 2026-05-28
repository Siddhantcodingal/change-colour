import pygame
import random

pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Custom Event & Sprites Demo")


CHANGE_COLOR_EVENT = pygame.USEREVENT + 1


pygame.time.set_timer(CHANGE_COLOR_EVENT, 2000)

class CustomSprite(pygame.sprite.Sprite):
    """A simple square sprite that can change its color."""
    def __init__(self, x, y, width, height):
        super().__init__()
        self.width = width
        self.height = height
        
        
        self.image = pygame.Surface((self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        
        self.change_color()

    def change_color(self):
        """Generates a random RGB color and fills the sprite's surface."""
        random_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.image.fill(random_color)



sprite1 = CustomSprite(300, 300, 100, 100)
sprite2 = CustomSprite(500, 300, 100, 100)


all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1)
all_sprites.add(sprite2)


clock = pygame.time.Clock()
running = True

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
    
        elif event.type == CHANGE_COLOR_EVENT:
            print("Custom Event Triggered: Changing Sprite Colors!")
            for sprite in all_sprites:
                sprite.change_color()

    
    all_sprites.update()

    
    screen.fill((30, 30, 30))  

    
    all_sprites.draw(screen)
    
    pygame.display.flip()
    
    
    clock.tick(60)

pygame.quit()