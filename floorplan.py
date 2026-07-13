import pygame
from tkinter import Tk
from tkinter.filedialog import askopenfilename


class FloorPlan:

    def __init__(self):
        self.image = None

    def load(self):

        root = Tk()
        root.withdraw()

        filename = askopenfilename(
            title="Open Floor Plan",
            filetypes=[
                ("Images", "*.png *.jpg *.jpeg")
            ]
        )

        root.destroy()

        if filename:

            image = pygame.image.load(filename).convert()

            self.image = pygame.transform.scale(
                image,
                (1000, 760)
            )

    def draw(self, screen):

        if self.image:
            screen.blit(self.image, (0, 0))