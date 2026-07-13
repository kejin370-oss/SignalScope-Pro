import pygame
from constants import *

def draw_grid(screen):

    # Vertical lines
    for x in range(0, WIDTH, GRID_SIZE):

        pygame.draw.line(
            screen,
            GRAY,
            (x, TOOLBAR_HEIGHT),
            (x, HEIGHT - STATUSBAR_HEIGHT)
        )

    # Horizontal lines
    for y in range(
        TOOLBAR_HEIGHT,
        HEIGHT - STATUSBAR_HEIGHT,
        GRID_SIZE
    ):

        pygame.draw.line(
            screen,
            GRAY,
            (0, y),
            (WIDTH, y)
        )