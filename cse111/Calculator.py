import tkinter as tk
count = 0
def update_label():
    label.config(text=f"Count: {count}")

def increase():
    global count
    count += 1
    update_label()

def decrease():
    global count
    count -= 1
    update_label()

def reset():
    global count
    count = 0
    update_label()


root = tk.Tk()
root.title("Counter")
root.geometry("300x200")
root.resizable(False,False)

label = tk.Label(root, text = "Count: 0", font = ("Arial", 20))
label.pack(pady= 10)

frame = tk.Frame(root)
frame.pack()


button1 = tk.Button(frame, text= "Increase", command = increase)
button2 = tk.Button(frame, text= "Decrease", command = decrease)
button3 = tk.Button(frame, text= "Reset", command = reset)


button1.grid(row=0, column=0, padx=5)
button2.grid(row=0, column=1, padx=5)
button3.grid(row=0, column=2, padx=5)

root.mainloop()


