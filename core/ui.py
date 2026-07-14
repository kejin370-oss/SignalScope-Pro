import pygame
from constants import *

class UI:

    def __init__(self):

        self.font = pygame.font.SysFont("Arial", 20)

        self.buttons = {
            "Wall": pygame.Rect(10, 10, 90, 40),
            "Router": pygame.Rect(110, 10, 90, 40),
            "Erase": pygame.Rect(210, 10, 90, 40),
            "Import": pygame.Rect(310, 10, 90, 40),
            "Save": pygame.Rect(410, 10, 90, 40),
            "Load": pygame.Rect(510, 10, 90, 40),
        }

        self.selected_tool = "Wall"

    def draw_toolbar(self, screen):

        pygame.draw.rect(
            screen,
            (230, 230, 230),
            (0, 0, WIDTH, TOOLBAR_HEIGHT)
        )

        for name, rect in self.buttons.items():

            if name == self.selected_tool:
                color = (70, 170, 255)
            else:
                color = (180, 180, 180)

            pygame.draw.rect(
                screen,
                color,
                rect,
                border_radius=8
            )

            pygame.draw.rect(
                screen,
                BLACK,
                rect,
                2,
                border_radius=8
            )

            text = self.font.render(name, True, BLACK)
            text_rect = text.get_rect(center=rect.center)

            screen.blit(text, text_rect)

    def draw_statusbar(self, screen, signal, routers, walls):

        pygame.draw.rect(
            screen,
            (230, 230, 230),
            (
                0,
                HEIGHT - STATUSBAR_HEIGHT,
                WIDTH,
                STATUSBAR_HEIGHT
            )
        )

        info = (
            f"Signal: {signal:.0f}%"
            f"   |   Routers: {routers}"
            f"   |   Walls: {walls}"
        )

        text = self.font.render(info, True, BLACK)

        screen.blit(
            text,
            (
                15,
                HEIGHT - 30
            )
        )

    def handle_click(self, pos):

        for name, rect in self.buttons.items():

            if rect.collidepoint(pos):

                if name in ["Wall", "Router", "Erase"]:
                    self.selected_tool = name

                return name

        return None

    def get_tool(self):
        return self.selected_tool