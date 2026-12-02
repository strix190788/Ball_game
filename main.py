import tkinter as tk
root = tk.Tk()
root.geometry('500x500')
root.resizable(0, 0)
root.title("Ball game")

canvas = tk.Canvas(root, width=500, height=400)                   #, bd=0, highlightthickness=0)
canvas.pack()
root.update()
