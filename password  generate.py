import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())
        if length < 4:
            messagebox.showerror("Error", "Password length must be at least 4")
            return
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")
        return

    characters = ""

    if upper_var.get():
        characters += string.ascii_uppercase
    if lower_var.get():
        characters += string.ascii_lowercase
    if number_var.get():
        characters += string.digits
    if symbol_var.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showerror("Error", "Select at least one character type")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard")

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x420")
root.config(bg="#1e1e1e")

tk.Label(
    root,
    text="PASSWORD GENERATOR ",
    font=("Arial", 16, "bold"),
    fg="gold",
    bg="#1e1e1e"
).pack(pady=10)

tk.Label(root, text="Password Length:", fg="white", bg="#1e1e1e").pack()
length_entry = tk.Entry(root)
length_entry.pack(pady=5)

upper_var = tk.BooleanVar()
lower_var = tk.BooleanVar()
number_var = tk.BooleanVar()
symbol_var = tk.BooleanVar()

tk.Checkbutton(root, text="Uppercase Letters", variable=upper_var, bg="#1e1e1e", fg="white", selectcolor="black").pack(anchor="w", padx=80)
tk.Checkbutton(root, text="Lowercase Letters", variable=lower_var, bg="#1e1e1e", fg="white", selectcolor="black").pack(anchor="w", padx=80)
tk.Checkbutton(root, text="Numbers", variable=number_var, bg="#1e1e1e", fg="white", selectcolor="black").pack(anchor="w", padx=80)
tk.Checkbutton(root, text="Symbols", variable=symbol_var, bg="#1e1e1e", fg="white", selectcolor="black").pack(anchor="w", padx=80)

tk.Button(root, text="Generate Password", command=generate_password, bg="gold", fg="black").pack(pady=10)

password_entry = tk.Entry(root, width=30)
password_entry.pack(pady=5)

tk.Button(root, text="Copy to Clipboard", command=copy_password, bg="lightgreen").pack(pady=10)
                                                                                       
root.mainloop()