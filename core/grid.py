import pygame
from constants import *


def draw_grid(screen, camera):

    # Vertical lines
    x = 0

    while x <= WIDTH:

        screen_x = x * camera.zoom + camera.offset_x

        if 0 <= screen_x <= WIDTH:

            pygame.draw.line(
                screen,
                GRAY,
                (screen_x, TOOLBAR_HEIGHT),
                (screen_x, HEIGHT - STATUSBAR_HEIGHT)
            )

        x += GRID_SIZE

    # Horizontal lines
    y = 0

    while y <= HEIGHT:

        screen_y = (
            y * camera.zoom
            + camera.offset_y
            + TOOLBAR_HEIGHT
        )

        if TOOLBAR_HEIGHT <= screen_y <= HEIGHT - STATUSBAR_HEIGHT:

            pygame.draw.line(
                screen,
                GRAY,
                (0, screen_y),
                (WIDTH, screen_y)
            )

        y += GRID_SIZE