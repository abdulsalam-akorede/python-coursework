import tkinter as tk

root = tk.Tk()

canvas = tk.Canvas(root, width=400, height=300, bg="black")
canvas.pack()

# Snake stored as list of coordinates
snake = [
    (100, 100),
    (80, 100),
    (60, 100), (40,100),(30,100)
]

direction = "Right"

boxes = []

# draw snake
for x, y in snake:
    box = canvas.create_rectangle(x, y, x+20, y+20, fill="green")
    boxes.append(box)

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


def move():
    global snake

    # 1. get head position
    head_x, head_y = snake[0]

    # 2. move head
    if direction == "Right":
        head_x += 20
    elif direction == "Left":
        head_x -= 20
    elif direction == "Up":
        head_y -= 20
    elif direction == "Down":
        head_y += 20

    # 3. create new snake body
    new_snake = [(head_x, head_y)]

    # 4. follow the head
    new_snake += snake[:-1]

    snake = new_snake

    # 5. update canvas
    for i in range(len(snake)):
        x, y = snake[i]
        canvas.coords(boxes[i], x, y, x+20, y+20)

    root.after(200, move)


root.bind("<Key>", key_pressed)

move()

root.mainloop()