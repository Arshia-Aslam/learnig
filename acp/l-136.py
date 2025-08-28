import tkinter as tk
from tkinter import messagebox

def submit_form():
    name = name_entry.get()
    address = address_entry.get()
    city = city_entry.get()
    state = state_entry.get()
    zipcode = zip_entry.get()
    country = country_entry.get()

    if not (name and address and city and state and zipcode and country):
        messagebox.showwarning("Incomplete Form", "Please fill out all fields!")
        return
    
    # Show the entered details
    info = (f"Name: {name}\n"
            f"Address: {address}\n"
            f"City: {city}\n"
            f"State: {state}\n"
            f"Zip Code: {zipcode}\n"
            f"Country: {country}")
    
    messagebox.showinfo("Form Submitted", info)

    # Clear fields
    name_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    city_entry.delete(0, tk.END)
    state_entry.delete(0, tk.END)
    zip_entry.delete(0, tk.END)
    country_entry.delete(0, tk.END)

# Main window
root = tk.Tk()
root.title("Address Entry Form")
root.geometry("400x350")
root.resizable(False, False)

# Title
tk.Label(root, text="📋 Address Entry Form", font=("Arial", 16, "bold")).pack(pady=10)

# Frame for form fields
form_frame = tk.Frame(root)
form_frame.pack(pady=10)

# Labels and Entry fields
tk.Label(form_frame, text="Full Name:").grid(row=0, column=0, sticky="w", padx=10, pady=5)
name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1)

tk.Label(form_frame, text="Address:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
address_entry = tk.Entry(form_frame, width=30)
address_entry.grid(row=1, column=1)

tk.Label(form_frame, text="City:").grid(row=2, column=0, sticky="w", padx=10, pady=5)
city_entry = tk.Entry(form_frame, width=30)
city_entry.grid(row=2, column=1)

tk.Label(form_frame, text="State:").grid(row=3, column=0, sticky="w", padx=10, pady=5)
state_entry = tk.Entry(form_frame, width=30)
state_entry.grid(row=3, column=1)

tk.Label(form_frame, text="Zip Code:").grid(row=4, column=0, sticky="w", padx=10, pady=5)
zip_entry = tk.Entry(form_frame, width=30)
zip_entry.grid(row=4, column=1)

tk.Label(form_frame, text="Country:").grid(row=5, column=0, sticky="w", padx=10, pady=5)
country_entry = tk.Entry(form_frame, width=30)
country_entry.grid(row=5, column=1)

# Submit button
submit_btn = tk.Button(root, text="Submit", command=submit_form, bg="lightgreen", font=("Arial", 12, "bold"))
submit_btn.pack(pady=15)

root.mainloop()
