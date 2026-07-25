import tkinter as tk
from tkinter import Frame, Label, Button
from number_entry import IntEntry
import random

def main():
    root = tk.Tk()
    frm_main = Frame(root)
    frm_main.master.title("Dice Roller")
    frm_main.pack(padx=3, pady=3, fill=tk.BOTH, expand=True)
    setup_main(frm_main)
    frm_main.mainloop()

def setup_main(frm):
    lbl_sides = Label(frm, text = "Enter the number of sides on the dice(2-20):")
    lbl_sides.grid(row=0, column=0, )
    ent_sides = IntEntry(frm, width=2, lower_bound=2, upper_bound=20)
    ent_sides.grid(row=0, column=1,)
    lbl_rolls = Label(frm, text = "Enter the number of rolls(1-100):")
    lbl_rolls.grid(row=1, column=0, )   
    ent_rolls = IntEntry(frm, width=2, lower_bound=1, upper_bound=100)
    ent_rolls.grid(row=1, column=1,)
    btn_roll = Button(frm, text="Roll the dice!",)
    btn_roll.grid(row=2, column=0, )
    lbl_results = Label(frm, text="")
    lbl_results.grid(row=3, column=0, )

    
    def roll_dice(sides, rolls):
        sum = 0
        roll_text = ""
        for i in range(rolls):
            roll = random.randint(1, sides)
            sum += roll
            roll_text += f"{roll}, "
        roll_text += f"\nTotal: {sum}"
        return roll_text
        
    def roll_action():
            try:
                sides = ent_sides.get()
                
            except ValueError:
                lbl_results.config(text="Please enter valid numbers of sides.")
                return
            try:   
                rolls = ent_rolls.get()
                
            except ValueError:
                lbl_results.config(text="Please enter valid numbers of rolls.")
                return
            
            results = roll_dice(sides, rolls)
            lbl_results.config(text=results)
        

    btn_roll.config(command=roll_action)



     

if __name__ == "__main__":
    main()