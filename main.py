import tkinter as tk
root = tk.Tk()
root.geometry('500x500')
root.resizable(0, 0)
root.title("Ball game")

canvas = tk.Canvas(root, width=500, height=400)                   #, bd=0, highlightthickness=0)
canvas.pack()

class Ball:
    def __init__(self, canvas, color):
        self.canvas = canvas
        self.id = canvas.create_oval(10, 10, 25, 25, fill=color)
        self.canvas.move(self.id, 245, 100)
    def draw(self):
        pass
    
first = Ball(canvas, 'green')

root.update()
