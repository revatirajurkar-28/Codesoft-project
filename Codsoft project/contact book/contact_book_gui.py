import tkinter as tk
from tkinter import messagebox

# ---------------- Data ----------------
contacts = []

# ---------------- Functions ----------------
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()

    if name == "" or phone == "":
        messagebox.showerror("Error", "Name and Phone are required")
        return

    contacts.append({"name": name, "phone": phone, "email": email})
    clear_entries()
    update_listbox()
    messagebox.showinfo("Success", "Contact added successfully")

def update_listbox():
    contact_listbox.delete(0, tk.END)
    for c in contacts:
        contact_listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

def view_contact(event):
    selected = contact_listbox.curselection()
    if selected:
        index = selected[0]
        contact = contacts[index]
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)

        name_entry.insert(0, contact["name"])
        phone_entry.insert(0, contact["phone"])
        email_entry.insert(0, contact["email"])

def update_contact():
    selected = contact_listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact to update")
        return

    index = selected[0]
    contacts[index]["name"] = name_entry.get()
    contacts[index]["phone"] = phone_entry.get()
    contacts[index]["email"] = email_entry.get()

    update_listbox()
    messagebox.showinfo("Updated", "Contact updated successfully")

def delete_contact():
    selected = contact_listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact to delete")
        return

    index = selected[0]
    del contacts[index]
    clear_entries()
    update_listbox()
    messagebox.showinfo("Deleted", "Contact deleted successfully")

def search_contact():
    query = search_entry.get().lower()
    contact_listbox.delete(0, tk.END)

    for c in contacts:
        if query in c["name"].lower() or query in c["phone"]:
            contact_listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

# ---------------- UI ----------------
root = tk.Tk()
root.title("Contact Book")
root.geometry("500x550")
root.config(bg="#2c2f33")

tk.Label(root, text="Contact Book",
         font=("Arial", 18, "bold"),
         bg="#2c2f33", fg="white").pack(pady=10)

# Input Fields
tk.Label(root, text="Name", bg="#2c2f33", fg="white").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack()

tk.Label(root, text="Phone", bg="#2c2f33", fg="white").pack()
phone_entry = tk.Entry(root, width=30)
phone_entry.pack()

tk.Label(root, text="Email", bg="#2c2f33", fg="white").pack()
email_entry = tk.Entry(root, width=30)
email_entry.pack()

# Buttons
btn_frame = tk.Frame(root, bg="#2c2f33")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", width=10, command=add_contact).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update", width=10, command=update_contact).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete", width=10, command=delete_contact).grid(row=0, column=2, padx=5)

# Search
tk.Label(root, text="Search Contact", bg="#2c2f33", fg="cyan").pack(pady=5)
search_entry = tk.Entry(root, width=30)
search_entry.pack()
tk.Button(root, text="Search", width=12, command=search_contact).pack(pady=5)

# Contact List
contact_listbox = tk.Listbox(root, width=40, height=10)
contact_listbox.pack(pady=10)
contact_listbox.bind("<<ListboxSelect>>", view_contact)

# Run
root.mainloop()
