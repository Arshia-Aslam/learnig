import tkinter as tk
from tkinter import ttk, messagebox

# Conversion rates to meters
conversion_rates = {
    "Meter": 1,
    "Kilometer": 1000,
    "Centimeter": 0.01,
    "Millimeter": 0.001,
    "Mile": 1609.34,
    "Yard": 0.9144,
    "Foot": 0.3048,
    "Inch": 0.0254
}

def convert():
    try:
        value = float(entry.get())
        from_unit = from_combo.get()
        to_unit = to_combo.get()

        # Convert input to meters first
        meters = value * conversion_rates[from_unit]
        # Convert meters to target unit
        result = meters / conversion_rates[to_unit]

        result_label.config(text=f"{value} {from_unit} = {result:.4f} {to_unit}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# Main window
root = tk.Tk()
root.title("Length Converter")
root.geometry("400x250")
root.resizable(False, False)

# Title
title = tk.Label(root, text="📏 Length Converter", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Entry field
entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)

tk.Label(entry_frame, text="Enter Value:").grid(row=0, column=0, padx=5)
entry = tk.Entry(entry_frame, width=10)
entry.grid(row=0, column=1)

# Dropdowns for units
unit_frame = tk.Frame(root)
unit_frame.pack(pady=5)

tk.Label(unit_frame, text="From:").grid(row=0, column=0, padx=5)
from_combo = ttk.Combobox(unit_frame, values=list(conversion_rates.keys()), state="readonly")
from_combo.grid(row=0, column=1)
from_combo.current(0)

tk.Label(unit_frame, text="To:").grid(row=0, column=2, padx=5)
to_combo = ttk.Combobox(unit_frame, values=list(conversion_rates.keys()), state="readonly")
to_combo.grid(row=0, column=3)
to_combo.current(1)

# Convert Button
convert_btn = tk.Button(root, text="Convert", command=convert, bg="lightblue", font=("Arial", 12, "bold"))
convert_btn.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
