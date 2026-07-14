class Camera:

    def __init__(self):

        self.zoom = 1.0

        self.offset_x = 0
        self.offset_y = 0

    def zoom_in(self):

        self.zoom = min(3.0, self.zoom + 0.1)

    def zoom_out(self):

        self.zoom = max(0.5, self.zoom - 0.1)

    def move(self, dx, dy):

        self.offset_x += dx
        self.offset_y += dy

    def world_to_screen(self, x, y):

        return (
            x * self.zoom + self.offset_x,
            y * self.zoom + self.offset_y
        )

    def screen_to_world(self, x, y):

        return (
            (x - self.offset_x) / self.zoom,
            (y - self.offset_y) / self.zoom
        )