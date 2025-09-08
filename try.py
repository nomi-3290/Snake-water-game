import random
import tkinter as tk
from tkinter import messagebox

choices = {"snake": 1, "water": -1, "gun": 0}
reverse_dict = {1: "Snake 🐍", -1: "Water 💧", 0: "Gun 🔫"}


def play(user_choice):
    computer = random.choice([0, -1, 1])
    result = ""

    if computer == choices[user_choice]:
        result = "It's a Draw! 🤝"
    elif (computer == -1 and choices[user_choice] == 1) or \
            (computer == 0 and choices[user_choice] == -1) or \
            (computer == 1 and choices[user_choice] == 0):
        result = "🎉 You Win!"
    else:
        result = "💀 You Lose!"

    messagebox.showinfo("Result",
                        f"Computer chose {reverse_dict[computer]}\nYou chose {reverse_dict[choices[user_choice]]}"
                        f"\n\n{result}"
                        )


root = tk.Tk()
root.title("Snake Water Gun")

for c in choices.keys():
    tk.Button(root, text=c.capitalize(), width=10, height=2,
              command=lambda ch=c: play(ch)).pack(pady=5)

root.mainloop()
