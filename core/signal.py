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

        return None

    def draw(self, screen, routers, walls):

        if not routers:
            return

        # Transparent layer for the heatmap
        heatmap = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        mouse_x, mouse_y = pygame.mouse.get_pos()
        hover_strength = 0

        for row in range(ROWS):

            for col in range(COLS):

                best_strength = 0

                for rx, ry in routers:

                    distance = math.sqrt(
                        (col - rx) ** 2 +
                        (row - ry) ** 2
                    )

                    wall_count = 0

                    for wx, wy in walls:

                        if (
                            min(rx, col) <= wx <= max(rx, col)
                            and
                            min(ry, row) <= wy <= max(ry, row)
                        ):
                            wall_count += 1

                    strength = self.calculate_strength(
                        distance,
                        wall_count
                    )

                    if strength > best_strength:
                        best_strength = strength

                color = self.get_color(best_strength)

                if color is not None:

                    r, g, b = color

                    pygame.draw.rect(
                        heatmap,
                        (r, g, b, 90),   # Transparency
                        (
                            col * GRID_SIZE,
                            row * GRID_SIZE + TOOLBAR_HEIGHT,
                            GRID_SIZE,
                            GRID_SIZE
                        )
                    )

                if (
                    mouse_x // GRID_SIZE == col
                    and
                    (mouse_y - TOOLBAR_HEIGHT) // GRID_SIZE == row
                ):
                    hover_strength = best_strength

        # Draw transparent heatmap
        screen.blit(heatmap, (0, 0))

        text = self.font.render(
            f"Signal: {hover_strength:.0f} %",
            True,
            BLACK
        )

        screen.blit(
            text,
            (10, HEIGHT - STATUSBAR_HEIGHT + 10)
        )