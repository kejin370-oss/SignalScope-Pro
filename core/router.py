import pygame
from constants import *

class RouterManager:

    def __init__(self):
        self.routers = []

    def place_router(self, cell_x, cell_y):
        if (cell_x, cell_y) not in self.routers:
            self.routers.append((cell_x, cell_y))

    def remove_router(self, cell_x, cell_y):
        if (cell_x, cell_y) in self.routers:
            self.routers.remove((cell_x, cell_y))

    def get_routers(self):
        return self.routers

    def draw(self, screen):

        for router in self.routers:

            center_x = (
                router[0] * GRID_SIZE +
                GRID_SIZE // 2
            )

            center_y = (
                router[1] * GRID_SIZE +
                TOOLBAR_HEIGHT +
                GRID_SIZE // 2
            )

            pygame.draw.circle(
                screen,
                GREEN,
                (center_x, center_y),
                GRID_SIZE // 3
            )