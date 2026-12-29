import pygame

pygame.init()

# Fenster
R = WIDTH, HEIGHT = (600, 600)
screen = pygame.display.set_mode(R)

# Player
player = pygame.Rect(300, 300, 100, 100)

# Game loop
while True:

    # Event handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    screen.fill((255, 0, 2))
    pygame.draw.rect(screen, (0, 255, 255), player)
    pygame.display.flip()