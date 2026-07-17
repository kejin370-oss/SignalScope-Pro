import pygame

from constants import *

from .wall import WallManager
from .router import RouterManager
from .signal import SignalEngine
from .ui import UI
from .save_manager import SaveManager
from .floorplan import FloorPlan
from .renderer import Renderer
from .camera import Camera


class Game:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("SignalScope Pro")

        self.clock = pygame.time.Clock()

        # Camera
        self.camera = Camera()

        # Managers
        self.wall_manager = WallManager()
        self.router_manager = RouterManager()
        self.signal_engine = SignalEngine()

        self.ui = UI()
        self.save_manager = SaveManager()
        self.floorplan = FloorPlan()

        self.renderer = Renderer(
            self.screen,
            self.camera
        )

        self.running = True

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            # ----------------------------
            # Mouse Wheel Zoom
            # ----------------------------
            elif event.type == pygame.MOUSEWHEEL:

                if event.y > 0:
                    self.camera.zoom_in()
                else:
                    self.camera.zoom_out()

            # ----------------------------
            # Mouse Button Down
            # ----------------------------
            elif event.type == pygame.MOUSEBUTTONDOWN:

                # Middle Mouse = Pan
                if event.button == 2:
                    self.camera.start_drag(event.pos)
                    continue

                mouse_x, mouse_y = pygame.mouse.get_pos()

                # Toolbar
                if mouse_y <= TOOLBAR_HEIGHT:

                    button = self.ui.handle_click((mouse_x, mouse_y))

                    if button == "Import":
                        self.floorplan.import_image()

                    elif button == "Save":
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

                # Ignore Status Bar
                if mouse_y >= HEIGHT - STATUSBAR_HEIGHT:
                    continue

                # Convert Screen -> World Coordinates
                world_x, world_y = self.camera.screen_to_world(
                    mouse_x,
                    mouse_y - TOOLBAR_HEIGHT
                )

                cell_x = int(world_x // GRID_SIZE)
                cell_y = int(world_y // GRID_SIZE)

                tool = self.ui.get_tool()

                if tool == "Wall":
                    self.wall_manager.add_wall(cell_x, cell_y)

                elif tool == "Router":
                    self.router_manager.place_router(cell_x, cell_y)

                elif tool == "Erase":
                    self.wall_manager.remove_wall(cell_x, cell_y)
                    self.router_manager.remove_router(cell_x, cell_y)

            # ----------------------------
            # Mouse Button Up
            # ----------------------------
            elif event.type == pygame.MOUSEBUTTONUP:

                if event.button == 2:
                    self.camera.stop_drag()

            # ----------------------------
            # Mouse Motion
            # ----------------------------
            elif event.type == pygame.MOUSEMOTION:

                self.camera.drag(event.pos)

    def draw(self):

        self.renderer.render(
            self.floorplan,
            self.signal_engine,
            self.router_manager,
            self.wall_manager,
            self.ui
        )

    def run(self):

        while self.running:

            self.handle_events()

            self.draw()

            self.clock.tick(FPS)

        pygame.quit()