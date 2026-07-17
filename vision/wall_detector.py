import pygame
import cv2
import numpy as np

from constants import *
from .image_processor import ImageProcessor
from .wall_classifier import WallClassifier


class WallDetector:

    def __init__(self):

        self.processor = ImageProcessor()
        self.classifier = WallClassifier()

        self.binary = None
        self.wall_cells = []

    def detect(self, image_path):

        # Process the image
        self.binary = self.processor.preprocess(image_path)

        # Get wall contours
        contours = self.classifier.filter_contours(self.binary)

        self.wall_cells.clear()

        h, w = self.binary.shape

        cell_w = w / (WIDTH / GRID_SIZE)
        cell_h = h / (
            (HEIGHT - TOOLBAR_HEIGHT - STATUSBAR_HEIGHT)
            / GRID_SIZE
        )

        rows = int(
            (HEIGHT - TOOLBAR_HEIGHT - STATUSBAR_HEIGHT)
            / GRID_SIZE
        )

        cols = int(WIDTH / GRID_SIZE)

        for contour in contours:

            mask = np.zeros_like(self.binary)

            cv2.drawContours(
                mask,
                [contour],
                -1,
                255,
                thickness=cv2.FILLED
            )

            for row in range(rows):

                for col in range(cols):

                    x1 = int(col * cell_w)
                    y1 = int(row * cell_h)

                    x2 = int((col + 1) * cell_w)
                    y2 = int((row + 1) * cell_h)

                    cell = mask[y1:y2, x1:x2]

                    if np.mean(cell) > 40:

                        if (col, row) not in self.wall_cells:
                            self.wall_cells.append((col, row))

        return self.wall_cells

    def draw_debug(self, screen):

        for col, row in self.wall_cells:

            pygame.draw.rect(
                screen,
                (255, 0, 0),
                (
                    col * GRID_SIZE,
                    row * GRID_SIZE + TOOLBAR_HEIGHT,
                    GRID_SIZE,
                    GRID_SIZE
                ),
                1
            )