import tkinter as tk

def key_pressed(event):
   if event.keysym == "Up":
        print("Moving Up")
   elif event.keysym == "Down":
        print("Moving Down")

   elif event.keysym == "Left":
        print("Moving Left")

   elif event.keysym == "Right":
        print("Moving Right")

window = tk.Tk()
window.title("Snake Game")
window.geometry("800x600")
window.bind("<Key>", key_pressed)
canvas = tk.Canvas(window, width=400, height=300)
canvas.pack()



window.mainloop()