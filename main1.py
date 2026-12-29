import pygame

pygame.init()

# Fenster
R = WIDTH, HEIGHT = (600, 600)
screen = pygame.display.set_mode(R)


# Game loop
while True:

    # Event handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()

