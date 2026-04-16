import tkinter as tk
from tkinter import messagebox
from expenses import add_expense 

def open_add_expenses():

    win = tk.Toplevel()
    win.title("Add Expense")
    win.geometry("350x300")

    tk.Label(win, text="Description").pack()
    desc = tk.Entry(win)
    desc.pack()

    tk.Label(win, text="Amount").pack()
    amount = tk.Entry(win)
    amount.pack()

    tk.Label(win, text="Category").pack()
    category = tk.Entry(win)    
    category.pack()

    tk.Label(win, text="Date (YYYY-MM-DD)").pack()
    date = tk.Entry(win)
    date.pack()

    def save():
        try:
            add_expense(desc.get(), float(amount.get()), category.get(), date.get())
            messagebox.showinfo("Success", "Expense added successfully!")
            win.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount.")
    tk.Button(win,text="save", command=save).pack(pady=10)
    win.mainloop()
