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

    def draw(self, screen, camera):

        for router in self.routers:

            world_x = (
                router[0] * GRID_SIZE +
                GRID_SIZE / 2
            )

            world_y = (
                router[1] * GRID_SIZE +
                GRID_SIZE / 2
            )

            screen_x, screen_y = camera.world_to_screen(
                world_x,
                world_y
            )

            screen_y += TOOLBAR_HEIGHT

            radius = max(
                4,
                int((GRID_SIZE / 3) * camera.zoom)
            )

            pygame.draw.circle(
                screen,
                GREEN,
                (int(screen_x), int(screen_y)),
                radius
            )