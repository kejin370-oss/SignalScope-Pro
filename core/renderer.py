import pygame

from constants import *
from .grid import draw_grid


class Renderer:

    def __init__(self, screen):

        self.screen = screen

    def render(
        self,
        floorplan,
        signal_engine,
        router_manager,
        wall_manager,
        ui
    ):

        self.screen.fill(WHITE)

        # Floor plan
        floorplan.draw(self.screen)

        # Heatmap
        signal_engine.draw(
            self.screen,
            router_manager.get_routers(),
            wall_manager.get_walls()
        )

        # Grid
        draw_grid(self.screen)

        # Walls
        wall_manager.draw(self.screen)

        # Routers
        router_manager.draw(self.screen)

        # Toolbar
        ui.draw_toolbar(self.screen)

        # Status Bar
        ui.draw_statusbar(
            self.screen,
            0,
            len(router_manager.get_routers()),
            len(wall_manager.get_walls())
        )

        pygame.display.flip()