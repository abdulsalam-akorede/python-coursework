import tkinter as tk
import random

# Game settings
WIDTH = 600
HEIGHT = 400
SIZE = 20
SPEED = 150

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake Game")

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.score = 0
        self.direction = "Right"

        # Snake starts with 3 segments
        self.snake = [(100, 100), (80, 100), (60, 100)]

        self.food = self.create_food()

        self.root.bind("<Left>", self.turn_left)
        self.root.bind("<Right>", self.turn_right)
        self.root.bind("<Up>", self.turn_up)
        self.root.bind("<Down>", self.turn_down)

        self.game_loop()

    def create_food(self):
        x = random.randint(0, (WIDTH // SIZE) - 1) * SIZE
        y = random.randint(0, (HEIGHT // SIZE) - 1) * SIZE
        return (x, y)

    def draw(self):
        self.canvas.delete("all")

        # Draw snake
        for x, y in self.snake:
            self.canvas.create_rectangle(
                x, y, x + SIZE, y + SIZE,
                fill="lime", outline="white"
            )

        # Draw food
        fx, fy = self.food
        self.canvas.create_oval(
            fx, fy, fx + SIZE, fy + SIZE,
            fill="red"
        )

        self.canvas.create_text(
            60, 15,
            text=f"Score: {self.score}",
            fill="white",
            font=("Arial", 12)
        )

    def move_snake(self):
        head_x, head_y = self.snake[0]

        if self.direction == "Left":
            head_x -= SIZE
        elif self.direction == "Right":
            head_x += SIZE
        elif self.direction == "Up":
            head_y -= SIZE
        elif self.direction == "Down":
            head_y += SIZE

        new_head = (head_x, head_y)

        # Wall collision
        if (
            head_x < 0 or head_x >= WIDTH or
            head_y < 0 or head_y >= HEIGHT
        ):
            self.game_over()
            return

        # Self collision
        if new_head in self.snake:
            self.game_over()
            return

        self.snake.insert(0, new_head)

        # Eat food
        if new_head == self.food:
            self.score += 1
            self.food = self.create_food()
        else:
            self.snake.pop()

    def game_loop(self):
        self.move_snake()
        self.draw()
        self.root.after(SPEED, self.game_loop)

    def game_over(self):
        self.canvas.delete("all")
        self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2,
            text=f"GAME OVER\nScore: {self.score}",
            fill="white",
            font=("Arial", 24)
        )

    def turn_left(self, event):
        if self.direction != "Right":
            self.direction = "Left"

    def turn_right(self, event):
        if self.direction != "Left":
            self.direction = "Right"

    def turn_up(self, event):
        if self.direction != "Down":
            self.direction = "Up"

    def turn_down(self, event):
        if self.direction != "Up":
            self.direction = "Down"


root = tk.Tk()
game = SnakeGame(root)
root.mainloop()