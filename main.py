from time import sleep
import tkinter as tk
root = tk.Tk()
root.geometry('500x500')
root.resizable(0, 0)
root.title("Ball game")

canvas = tk.Canvas(root, width=500, height=500)                   #, bd=0, highlightthickness=0)
canvas.pack()

from paddle import Paddle
paddle = Paddle(canvas, 'blue')

from ball import Ball
ball = Ball(canvas, 'green', paddle)

root.update()

while 1:
    if not ball.hit_bottom:
        ball.draw()
        paddle.draw()
    root.update_idletasks()
    root.update()
    sleep(0.01)
