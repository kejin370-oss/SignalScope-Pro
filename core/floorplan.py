import pygame
from tkinter import Tk
from tkinter.filedialog import askopenfilename

from constants import *
from .wall_detector import WallDetector


class FloorPlan:

    def __init__(self):

        self.original_image = None
        self.image = None
        self.image_path = None

        self.detector = WallDetector()

        self.detected_walls = None

    def import_image(self):

        root = Tk()
        root.withdraw()

        filename = askopenfilename(
            title="Import Floor Plan",
            filetypes=[
                ("Images", "*.png *.jpg *.jpeg")
            ]
        )

        root.destroy()

        if not filename:
            return

        self.image_path = filename

        self.original_image = pygame.image.load(filename).convert()

        self.image = pygame.transform.scale(
            self.original_image,
            (
                WIDTH,
                HEIGHT - TOOLBAR_HEIGHT - STATUSBAR_HEIGHT
            )
        )

        self.detected_walls = self.detector.detect(filename)

    def draw(self, screen, camera):

        if self.image is None:
            return

        width = int(self.image.get_width() * camera.zoom)
        height = int(self.image.get_height() * camera.zoom)

        if width <= 0 or height <= 0:
            return

        scaled = pygame.transform.smoothscale(
            self.image,
            (width, height)
        )

        screen.blit(
            scaled,
            (
                int(camera.offset_x),
                int(camera.offset_y + TOOLBAR_HEIGHT)
            )
        )

        self.detector.draw_debug(screen)