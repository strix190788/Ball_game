from time import sleep
import tkinter as tk
root = tk.Tk()
root.geometry('500x500')
root.resizable(0, 0)
root.title("Ball game")

canvas = tk.Canvas(root, width=500, height=500)                   #, bd=0, highlightthickness=0)
canvas.pack()

class Ball:
    def __init__(self, canvas, color):
        self.canvas = canvas
        self.id = canvas.create_oval(10, 10, 25, 25, fill=color)
        self.canvas.move(self.id, 245, 100)
        self.dx = 1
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
            self.dx = 1
        if coords[2] >= self.canvas_width:
            self.dx = -1

        
ball = Ball(canvas, 'green')
root.update()

while 1:
    ball.draw()
    root.update_idletasks()
    root.update()
    sleep(0.01)
