import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("To Do List")
root.geometry("450x500")
root.config(bg="#2c2f33")

tasks = []

# Functions
def add_task():
    
    task = task_entry.get()
    if task:
        tasks.append(task)
        task_entry.delete(0, tk.END)
        update_listbox()
        messagebox.showinfo("Success", "Task added successfully!")
    else:
        messagebox.showwarning("Warning", "Please enter a task")

def update_task():
    selected = task_listbox.curselection()
    if selected:
        new_task = task_entry.get()
        if new_task:
            tasks[selected[0]] = new_task
            task_entry.delete(0, tk.END)
            update_listbox()
            messagebox.showinfo("Updated", "Task updated successfully!")
        else:
            messagebox.showwarning("Warning", "Enter new task")
    else:
        messagebox.showwarning("Warning", "Select a task to update")

def delete_task():
    selected = task_listbox.curselection()
    if selected:
        del tasks[selected[0]]
        update_listbox()
        messagebox.showinfo("Deleted", "Task deleted successfully!")
    else:
        messagebox.showwarning("Warning", "Select a task to delete")

def view_tasks():
    update_listbox()

def update_listbox():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        task_listbox.insert(tk.END, task)

def exit_app():
    root.destroy()

# UI Elements
title = tk.Label(root, text="To Do List",
                 font=("Arial", 18, "bold"),
                 bg="#2c2f33", fg="white")
title.pack(pady=15)

task_entry = tk.Entry(root, width=35, font=("Arial", 12))
task_entry.pack(pady=10)

# Buttons
btn_frame = tk.Frame(root, bg="#2c2f33")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Task", width=12, command=add_task).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update Task", width=12, command=update_task).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="Delete Task", width=12, command=delete_task).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="View Tasks", width=12, command=view_tasks).grid(row=1, column=1, padx=5, pady=5)

# Task list
task_listbox = tk.Listbox(root, width=40, height=10, font=("Arial", 11))
task_listbox.pack(pady=15)

# Exit button
tk.Button(root, text="Exit", bg="red", fg="white",
          width=15, command=exit_app).pack(pady=10)

# Run app
root.mainloop()
