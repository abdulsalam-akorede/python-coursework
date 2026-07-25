import tkinter as tk

root = tk.Tk()
root.title("Moving Square")

canvas = tk.Canvas(root, width=400, height=300)
canvas.pack()

x = 100
y = 100

direction = "Right"

square = canvas.create_rectangle(
    x, y,
    x + 20, y + 20,
    fill="green"
)

def key_pressed(event):
    global direction

    if event.keysym == "Up":
        direction = "Up"

    elif event.keysym == "Down":
        direction = "Down"

    elif event.keysym == "Left":
        direction = "Left"

    elif event.keysym == "Right":
        direction = "Right"

def move_square():
    global x, y

    if direction == "Up":
        y -= 20

    elif direction == "Down":
        y += 20

    elif direction == "Left":
        x -= 20

    elif direction == "Right":
        x += 20

    canvas.coords(
        square,
        x, y,
        x + 20, y + 20
    )

    root.after(300, move_square)

root.bind("<Key>", key_pressed)

move_square()

root.mainloop()