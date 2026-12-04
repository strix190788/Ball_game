from random import randint
class Ball:
    def __init__(self, canvas, color):
        self.canvas = canvas
        self.id = canvas.create_oval(10, 10, 25, 25, fill=color)
        self.canvas.move(self.id, 245, 100)
        self.dx = randint(-3,3)
        self.dy = 1
        self.canvas_height = 500
        self.canvas_width = 500
    def draw(self):
        self.canvas.move(self.id, self.dx, self.dy)
        coords = self.canvas.coords(self.id)
        if coords[1] <= 0:
            self.dy = 1
        if coords[3] >= self.canvas_height:
            self.dy = -1
        if coords[0] <= 0:
            self.dx = -self.dx
        if coords[2] >= self.canvas_width:
            self.dx = -self.dx

