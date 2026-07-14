import pygame
from tkinter import Tk
from tkinter.filedialog import askopenfilename

from constants import *
from .wall_detector import WallDetector


class FloorPlan:

    def __init__(self):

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

        image = pygame.image.load(filename).convert()

        self.image = pygame.transform.scale(
            image,
            (
                WIDTH,
                HEIGHT - TOOLBAR_HEIGHT - STATUSBAR_HEIGHT
            )
        )

        # Detect walls automatically
        self.detected_walls = self.detector.detect(filename)

    def draw(self, screen):

        if self.image:

            screen.blit(
                self.image,
                (0, TOOLBAR_HEIGHT)
            )
            self.detector.draw_debug(screen)