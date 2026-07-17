import pygame
from constants import *


class WallManager:

    def __init__(self):
        self.walls = []

    def add_wall(self, cell_x, cell_y):

        if (cell_x, cell_y) not in self.walls:
            self.walls.append((cell_x, cell_y))

    def remove_wall(self, cell_x, cell_y):

        if (cell_x, cell_y) in self.walls:
            self.walls.remove((cell_x, cell_y))

    def get_walls(self):
        return self.walls

    def draw(self, screen, camera):

        for wall in self.walls:

            world_x = wall[0] * GRID_SIZE
            world_y = wall[1] * GRID_SIZE

            screen_x, screen_y = camera.world_to_screen(
                world_x,
                world_y
            )

            screen_y += TOOLBAR_HEIGHT

            size = max(
                2,
                int(GRID_SIZE * camera.zoom)
            )

            pygame.draw.rect(
                screen,
                BLACK,
                (
                    int(screen_x),
                    int(screen_y),
                    size,
                    size
                )
            )