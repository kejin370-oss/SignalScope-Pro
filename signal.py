import pygame
import math
from constants import *

class SignalEngine:

    def __init__(self):
        self.font = pygame.font.SysFont("Arial", FONT_SIZE)

    def calculate_strength(self, distance, wall_count):

        strength = 100
        strength -= distance * 8
        strength -= wall_count * 20

        return max(0, strength)

    def get_color(self, strength):

        if strength >= 80:
            return (0, 220, 0)

        elif strength >= 60:
            return (120, 220, 0)

        elif strength >= 40:
            return (255, 255, 0)

        elif strength >= 20:
            return (255, 165, 0)

        elif strength > 0:
            return (255, 0, 0)

        return WHITE

    def draw(self, screen, routers, walls):

        if len(routers) == 0:
            return

        mouse_x, mouse_y = pygame.mouse.get_pos()
        hover_strength = 0

        for row in range(ROWS):

            for col in range(COLS):

                best_strength = 0

                # Check every router
                for rx, ry in routers:

                    distance = math.sqrt(
                        (col - rx) ** 2 +
                        (row - ry) ** 2
                    )

                    wall_count = 0

                    for wx, wy in walls:

                        if min(rx, col) <= wx <= max(rx, col) and \
                           min(ry, row) <= wy <= max(ry, row):

                            wall_count += 1

                    strength = self.calculate_strength(
                        distance,
                        wall_count
                    )

                    if strength > best_strength:
                        best_strength = strength

                color = self.get_color(best_strength)

                pygame.draw.rect(
                    screen,
                    color,
                    (
                        col * GRID_SIZE,
                        row * GRID_SIZE,
                        GRID_SIZE,
                        GRID_SIZE
                    )
                )

                if mouse_x // GRID_SIZE == col and mouse_y // GRID_SIZE == row:
                    hover_strength = best_strength

        text = self.font.render(
            f"Signal: {hover_strength:.0f} %",
            True,
            BLACK
        )

        screen.blit(text, (10, 55))