import cv2
import numpy as np
import pygame

from constants import *


class WallDetector:

    def __init__(self):

        self.binary = None
        self.wall_cells = []

    def detect(self, image_path):

        image = cv2.imread(image_path)

        if image is None:
            return []

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        binary = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV,
            15,
            5
        )

        kernel = np.ones((3, 3), np.uint8)

        binary = cv2.morphologyEx(
            binary,
            cv2.MORPH_CLOSE,
            kernel
        )

        self.binary = binary
        self.wall_cells.clear()

        h, w = binary.shape

        cell_w = w / (WIDTH / GRID_SIZE)
        cell_h = h / ((HEIGHT - TOOLBAR_HEIGHT - STATUSBAR_HEIGHT) / GRID_SIZE)

        rows = int((HEIGHT - TOOLBAR_HEIGHT - STATUSBAR_HEIGHT) / GRID_SIZE)
        cols = int(WIDTH / GRID_SIZE)

        for row in range(rows):

            for col in range(cols):

                x1 = int(col * cell_w)
                y1 = int(row * cell_h)

                x2 = int((col + 1) * cell_w)
                y2 = int((row + 1) * cell_h)

                cell = binary[y1:y2, x1:x2]

                if np.mean(cell) > 40:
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