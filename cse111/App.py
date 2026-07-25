import tkinter as tk
def say_hello():
    print("Welcome!")
def change_text():
    label.config(text = "Button Clicked")

root = tk.Tk()
root.title("Label Practice")
root.geometry("600x400")
root.configure(bg = "green")
root.minsize(300,200)

label = tk.Label(root,text="Welcome to Tkinter",font = ("Times New Roman",24), bg="yellow",fg="red")
button = tk.Button(root, text = "Press Me", command= change_text)
label1 = tk.Label(root, text = "First Label")
label2 = tk.Label(root, text = "Second Label")
label3 = tk.Label(root, text = "Third Label")

label.pack()
button.pack()



root.mainloop()