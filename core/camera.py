class Camera:

    def __init__(self):

        self.zoom = 1.0

        self.offset_x = 0
        self.offset_y = 0

        self.dragging = False
        self.last_mouse = (0, 0)

    def zoom_in(self):
        self.zoom = min(3.0, self.zoom + 0.1)

    def zoom_out(self):
        self.zoom = max(0.5, self.zoom - 0.1)

    def start_drag(self, pos):
        self.dragging = True
        self.last_mouse = pos

    def stop_drag(self):
        self.dragging = False

    def drag(self, pos):

        if not self.dragging:
            return

        dx = pos[0] - self.last_mouse[0]
        dy = pos[1] - self.last_mouse[1]

        self.offset_x += dx
        self.offset_y += dy

        self.last_mouse = pos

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