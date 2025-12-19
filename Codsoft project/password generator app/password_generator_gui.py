import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Password length must be greater than 0")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(characters) for _ in range(length))

        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

# Main window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x300")
root.config(bg="#2c2f33")

# UI Elements
title = tk.Label(root, text="Password Generator",
                 font=("Arial", 18, "bold"),
                 bg="#2c2f33", fg="white")
title.pack(pady=15)

tk.Label(root, text="Enter Password Length",
         bg="#2c2f33", fg="white").pack(pady=5)

length_entry = tk.Entry(root, width=20)
length_entry.pack(pady=5)

tk.Button(root, text="Generate Password",
          bg="green", fg="white",
          width=20, command=generate_password).pack(pady=15)

tk.Label(root, text="Generated Password",
         bg="#2c2f33", fg="cyan").pack(pady=5)

result_entry = tk.Entry(root, width=30, font=("Arial", 12))
result_entry.pack(pady=5)

# Run app
root.mainloop()
