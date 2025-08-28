import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())
        if length < 4:
            messagebox.showwarning("Too Short", "Password length should be at least 4 characters!")
            return

        # Characters: letters + digits + punctuation
        characters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for length!")

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# Main window
root = tk.Tk()
root.title("🔐 Random Password Generator")
root.geometry("400x250")
root.resizable(False, False)

# Title
tk.Label(root, text="Random Password Generator", font=("Arial", 16, "bold")).pack(pady=10)

# Frame for length input
length_frame = tk.Frame(root)
length_frame.pack(pady=5)

tk.Label(length_frame, text="Password Length:").grid(row=0, column=0, padx=5)
length_entry = tk.Entry(length_frame, width=10)
length_entry.grid(row=0, column=1)

# Generate button
generate_btn = tk.Button(root, text="Generate", command=generate_password, bg="lightblue", font=("Arial", 12, "bold"))
generate_btn.pack(pady=10)

# Password field
password_entry = tk.Entry(root, width=35, font=("Arial", 12))
password_entry.pack(pady=5)

# Copy button
copy_btn = tk.Button(root, text="Copy", command=copy_password, bg="lightgreen", font=("Arial", 12, "bold"))
copy_btn.pack(pady=10)

root.mainloop()
