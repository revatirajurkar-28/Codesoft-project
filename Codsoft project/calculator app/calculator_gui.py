import tkinter as tk
from tkinter import messagebox

# Functions
def add():
    result.set(num1.get() + num2.get())

def sub():
    result.set(num1.get() - num2.get())

def multiply():
    result.set(num1.get() * num2.get())

def divide():
    if num2.get() == 0:
        messagebox.showerror("Error", "Cannot divide by zero")
    else:
        result.set(num1.get() / num2.get())

def avg():
    result.set((num1.get() + num2.get()) / 2)

# Main window
root = tk.Tk()
root.title("Calculator App")
root.geometry("350x400")
root.config(bg="#2c2f33")

# Variables
num1 = tk.DoubleVar()
num2 = tk.DoubleVar()
result = tk.DoubleVar()

# UI Elements
title = tk.Label(root, text="Calculator",
                 font=("Arial", 18, "bold"),
                 bg="#2c2f33", fg="white")
title.pack(pady=15)

tk.Label(root, text="Enter First Number",
         bg="#2c2f33", fg="white").pack()
tk.Entry(root, textvariable=num1).pack(pady=5)

tk.Label(root, text="Enter Second Number",
         bg="#2c2f33", fg="white").pack()
tk.Entry(root, textvariable=num2).pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#2c2f33")
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Add (+)", width=10, command=add).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Subtract (-)", width=10, command=sub).grid(row=0, column=1, padx=5, pady=5)

tk.Button(btn_frame, text="Multiply (*)", width=10, command=multiply).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Divide (/)", width=10, command=divide).grid(row=1, column=1, padx=5, pady=5)

tk.Button(btn_frame, text="Average", width=22, command=avg).grid(row=2, column=0, columnspan=2, pady=5)

# Result
tk.Label(root, text="Result",
         bg="#2c2f33", fg="cyan").pack(pady=10)
tk.Entry(root, textvariable=result, state="readonly").pack()

# Run app
root.mainloop()

     