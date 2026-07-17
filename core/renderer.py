import pygame

from constants import *
from .grid import draw_grid


class Renderer:

    def __init__(self, screen, camera):

        self.screen = screen
        self.camera = camera

    def render(
        self,
        floorplan,
        signal_engine,
        router_manager,
        wall_manager,
        ui
    ):

        self.screen.fill(WHITE)

        # -------- Floor Plan --------
        floorplan.draw(
            self.screen,
            self.camera
        )

        # -------- Signal Heatmap --------
        signal_engine.draw(
            self.screen,
            router_manager.get_routers(),
            wall_manager.get_walls(),
            self.camera
        )

        # -------- Grid --------
        draw_grid(
            self.screen,
            self.camera
        )

        # -------- Walls --------
        wall_manager.draw(
            self.screen,
            self.camera
        )

        # -------- Routers --------
        router_manager.draw(
            self.screen,
            self.camera
        )

        # -------- UI --------
        ui.draw_toolbar(self.screen)

        ui.draw_statusbar(
            self.screen,
            0,
            len(router_manager.get_routers()),
            len(wall_manager.get_walls())
        )

        pygame.display.flip()