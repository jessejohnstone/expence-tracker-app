import tkinter as tk
from tkinter import messagebox

import sys
import os

# Connect frontend to backend (add project root to sys.path)
sys.path.append(os.path.dirname(__file__))

from backend import logic


logic.initialize()


# Add expense
def add_data():
    amount = amount_entry.get()
    cat = category_entry.get()
    desc = desc_entry.get()

    if amount == "" or cat == "" or desc == "":
        messagebox.showerror("Error", "Fill all fields")
        return

    try:
        float(amount)
    except:
        messagebox.showerror("Error", "Amount must be number")
        return

    logic.add_expense(amount, cat, desc)

    messagebox.showinfo("Success", "Expense Added")

    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)


# View expenses
def show_expenses():
    display.delete("1.0", tk.END)

    data, total = logic.get_expenses()

    for d in data:
        display.insert(
            tk.END,
            f"{d[0]} | KES {d[1]} | {d[2]} | {d[3]}\n"
        )

    display.insert(tk.END, "\nTotal: KES " + str(total))


# Show summary
def show_summary():
    display.delete("1.0", tk.END)

    summary = logic.get_summary()

    for k, v in summary.items():
        display.insert(
            tk.END,
            f"{k}: KES {v}\n"
        )


# Window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("700x600")


# Title
tk.Label(
    root,
    text="Smart Expense Tracker",
    font=("Arial", 20, "bold")
).pack(pady=10)


# Form
frame = tk.Frame(root)
frame.pack(pady=10)


tk.Label(frame, text="Amount").grid(row=0, column=0)
amount_entry = tk.Entry(frame)
amount_entry.grid(row=0, column=1)


tk.Label(frame, text="Category").grid(row=1, column=0)
category_entry = tk.Entry(frame)
category_entry.grid(row=1, column=1)


tk.Label(frame, text="Description").grid(row=2, column=0)
desc_entry = tk.Entry(frame)
desc_entry.grid(row=2, column=1)


# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)


tk.Button(btn_frame, text="Add", width=12, command=add_data).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="View", width=12, command=show_expenses).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Summary", width=12, command=show_summary).grid(row=0, column=2, padx=5)


# Display
display = tk.Text(root, height=18, width=80)
display.pack(pady=10)


root.mainloop()
