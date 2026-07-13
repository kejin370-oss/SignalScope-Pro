import pygame

from constants import *
from grid import draw_grid
from wall import WallManager
from router import RouterManager
from signal import SignalEngine
from ui import UI
from save_manager import SaveManager


class Game:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("SignalScope Pro")

        self.clock = pygame.time.Clock()

        self.wall_manager = WallManager()
        self.router_manager = RouterManager()
        self.signal_engine = SignalEngine()

        self.ui = UI()
        self.save_manager = SaveManager()

        self.running = True

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:

                mouse_x, mouse_y = pygame.mouse.get_pos()

                # Toolbar
                if mouse_y <= TOOLBAR_HEIGHT:

                    button = self.ui.handle_click((mouse_x, mouse_y))

                    if button == "Save":
                        self.save_manager.save(
                            self.wall_manager.get_walls(),
                            self.router_manager.get_routers()
                        )

                    elif button == "Load":

                        walls, routers = self.save_manager.load()

                        if walls is not None:
                            self.wall_manager.walls = walls
                            self.router_manager.routers = routers

                    continue

                cell_x = mouse_x // GRID_SIZE
                cell_y = (mouse_y - TOOLBAR_HEIGHT) // GRID_SIZE

                tool = self.ui.get_tool()

                if tool == "Wall":
                    self.wall_manager.add_wall(cell_x, cell_y)

                elif tool == "Router":
                    self.router_manager.place_router(cell_x, cell_y)

                elif tool == "Erase":
                    self.wall_manager.remove_wall(cell_x, cell_y)
                    self.router_manager.remove_router(cell_x, cell_y)

    def draw(self):

        self.screen.fill(WHITE)

        self.signal_engine.draw(
            self.screen,
            self.router_manager.get_routers(),
            self.wall_manager.get_walls()
        )

        draw_grid(self.screen)

        self.wall_manager.draw(self.screen)
        self.router_manager.draw(self.screen)

        self.ui.draw_toolbar(self.screen)

        self.ui.draw_statusbar(
            self.screen,
            0,
            len(self.router_manager.get_routers()),
            len(self.wall_manager.get_walls())
        )

        pygame.display.flip()

    def run(self):

        while self.running:

            self.handle_events()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()