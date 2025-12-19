import tkinter as tk
import random

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x450")
root.config(bg="#1e1e2f")

# Variables
choices = ["Rock", "Paper", "Scissors"]
user_score = 0
computer_score = 0

# Functions
def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    user_label.config(text=f"You chose: {user_choice}")
    computer_label.config(text=f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        result_label.config(text="It's a Tie 🤝", fg="yellow")

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result_label.config(text="You Win 🎉", fg="lightgreen")
        user_score += 1

    else:
        result_label.config(text="Computer Wins 😢", fg="red")
        computer_score += 1

    score_label.config(
        text=f"Score\nYou: {user_score} | Computer: {computer_score}"
    )

def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    user_label.config(text="You chose:")
    computer_label.config(text="Computer chose:")
    result_label.config(text="Make your move!", fg="white")
    score_label.config(text="Score\nYou: 0 | Computer: 0")


# UI Elements
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=20)

user_label = tk.Label(root, text="You chose:", font=("Arial", 12),
                      bg="#1e1e2f", fg="white")
user_label.pack()

computer_label = tk.Label(root, text="Computer chose:", font=("Arial", 12),
                          bg="#1e1e2f", fg="white")
computer_label.pack()

result_label = tk.Label(root, text="Make your move!",
                        font=("Arial", 14, "bold"),
                        bg="#1e1e2f", fg="white")
result_label.pack(pady=15)

score_label = tk.Label(root, text="Score\nYou: 0 | Computer: 0",
                       font=("Arial", 12),
                       bg="#1e1e2f", fg="cyan")
score_label.pack(pady=10)

# Buttons
button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=20)

rock_btn = tk.Button(button_frame, text="🪨 Rock", width=10,
                     command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(button_frame, text="📄 Paper", width=10,
                      command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(button_frame, text="✂️ Scissors", width=10,
                         command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

reset_btn = tk.Button(root, text="Reset Game", bg="orange",
                      command=reset_game)
reset_btn.pack(pady=15)

# Run app
root.mainloop()
