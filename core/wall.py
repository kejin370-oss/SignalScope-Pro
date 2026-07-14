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

    def draw(self, screen):

        for wall in self.walls:

            pygame.draw.rect(
                screen,
                BLACK,
                (
                    wall[0] * GRID_SIZE,
                    wall[1] * GRID_SIZE + TOOLBAR_HEIGHT,
                    GRID_SIZE,
                    GRID_SIZE
                )
            )