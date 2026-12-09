class Paddle:
    def __init__(self, canvas, color):
        self.canvas = canvas
        self.id = canvas.create_rectangle(0, 0, 100, 10, fill=color)
        self.canvas.move(self.id, 200, 400)
        self.dx = 0
        self.canvas_width = 500
        
        self.canvas.bind_all('<KeyPress-a>', self.move_left)
        self.canvas.bind_all('<KeyPress-d>', self.move_right)
        
    def move_left(self, event):
        self.dx = -2
    
    def move_right(self, event):
        self.dx = 2
        
    def draw(self):
        self.canvas.move(self.id, self.dx, 0)
        pos = self.canvas.coords(self.id)
        if pos[0] <= 0:
            self.dx = 0
        elif pos[2] >= self.canvas_width:
            self.dx = 0
