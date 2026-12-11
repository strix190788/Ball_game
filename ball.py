from random import randint
class Ball:
    def __init__(self, canvas, color, pad):
        self.paddle = pad
        self.canvas = canvas
        self.id = canvas.create_oval(10, 10, 25, 25, fill=color)
        self.canvas.move(self.id, 245, 100)
        self.dx = randint(-3,3)
        self.dy = 1
        self.canvas_height = 500
        self.canvas_width = 500
        self.hit_bottom = False
        
    def hit_paddle(self, pos):
        paddle_pos = self.canvas.coords(self.paddle.id)
        if pos[2] >= paddle_pos[0] and pos[0] <= paddle_pos[2]:
            if pos[3] >= paddle_pos[1] and pos[3] <= paddle_pos[3]:
                return True
        return False
        
    def draw(self):
        self.canvas.move(self.id, self.dx, self.dy)
        coords = self.canvas.coords(self.id)
        if self.hit_paddle(coords) == True:
            self.dy = -3
        if coords[1] <= 0:
            self.dy = 1
        if coords[3] >= self.canvas_height:
            self.hit_bottom = True
            print(self.hit_bottom)
        if coords[0] <= 0:
            self.dx = -self.dx
        if coords[2] >= self.canvas_width:
            self.dx = -self.dx
