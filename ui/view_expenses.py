import tkinter as tk
from tkinter import ttk, messagebox
from expenses import get_expenses, delete_expense, update_expense, search_expenses

def open_view_expenses():
    win = tk.Toplevel()
    win.title("View Expenses")
    win.geometry("700x500")

    # 🔍 Search Frame
    search_frame = tk.Frame(win)
    search_frame.pack(pady=5)

    tk.Label(search_frame, text="Search Category:").pack(side="left")

    search_entry = tk.Entry(search_frame)
    search_entry.pack(side="left", padx=5)

    # 📊 Table
    columns = ("ID","Description","Amount","Category","Date")
    tree = ttk.Treeview(win, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120)

    tree.pack(fill=tk.BOTH, expand=True)

    # Scrollbar
    scrollbar = ttk.Scrollbar(win, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    # 📥 Load Data
    def load_data(data):
        for i in tree.get_children():
            tree.delete(i)
        for row in data:
            tree.insert("", tk.END, values=row)

    # 🔍 Search Function
    def search():
        category = search_entry.get()
        data = search_expenses(category)
        load_data(data)

    # 🔄 Refresh Function
    def refresh():
        load_data(get_expenses())

    # ❌ Delete
    def delete_selected():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "No expense selected")
            return
        expense_id = tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Confirm", "Delete this expense?"):
            delete_expense(expense_id)
            load_data(get_expenses())

    # ✏ Update
    def update_selected():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "No expense selected")
            return

        row = tree.item(selected[0])["values"]

        top = tk.Toplevel()
        top.title("Update Expense")
        top.geometry("350x300")

        tk.Label(top, text="Description").pack()
        desc = tk.Entry(top)
        desc.insert(0, row[1])
        desc.pack()

        tk.Label(top, text="Amount").pack()
        amount = tk.Entry(top)
        amount.insert(0, row[2])
        amount.pack()

        tk.Label(top, text="Category").pack()
        category = tk.Entry(top)
        category.insert(0, row[3])
        category.pack()

        tk.Label(top, text="Date (YYYY-MM-DD)").pack()
        date = tk.Entry(top)
        date.insert(0, row[4])
        date.pack()

        def save_update():
            try:
                update_expense(
                    row[0],
                    desc.get(),
                    float(amount.get()),
                    category.get(),
                    date.get()
                )
                messagebox.showinfo("Success", "Expense updated successfully")
                top.destroy()
                load_data(get_expenses())
            except ValueError:
                messagebox.showerror("Error", "Amount must be a number")

        tk.Button(top, text="Save", command=save_update).pack(pady=10)

    # 🔘 Buttons
    btn_frame = tk.Frame(win)
    btn_frame.pack(pady=10)

    tk.Button(btn_frame, text="Search", command=search).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Refresh", command=refresh).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Delete Selected", command=delete_selected).pack(side="left", padx=5)
    tk.Button(btn_frame, text="Update Selected", command=update_selected).pack(side="left", padx=5)

    # Initial Load
    load_data(get_expenses())