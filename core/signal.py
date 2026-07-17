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

    def draw(self, screen, routers, walls, camera):

        if not routers:
            return

        heatmap = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        mouse_x, mouse_y = pygame.mouse.get_pos()

        world_mouse_x, world_mouse_y = camera.screen_to_world(
            mouse_x,
            mouse_y - TOOLBAR_HEIGHT
        )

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

                    best_strength = max(best_strength, strength)

                color = self.get_color(best_strength)

                if color is not None:

                    screen_x, screen_y = camera.world_to_screen(
                        col * GRID_SIZE,
                        row * GRID_SIZE
                    )

                    screen_y += TOOLBAR_HEIGHT

                    size = max(
                        2,
                        int(GRID_SIZE * camera.zoom)
                    )

                    pygame.draw.rect(
                        heatmap,
                        (*color, 90),
                        (
                            int(screen_x),
                            int(screen_y),
                            size,
                            size
                        )
                    )

                mouse_col = int(world_mouse_x // GRID_SIZE)
                mouse_row = int(world_mouse_y // GRID_SIZE)

                if mouse_col == col and mouse_row == row:
                    hover_strength = best_strength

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