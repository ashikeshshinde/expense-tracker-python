import tkinter as tk
from ui.add_expenses_ui import open_add_expenses
from ui.view_expenses import open_view_expenses
from expenses import show_category_chart, show_monthly_chart

def open_dashboard(user):
    root = tk.Tk()
    root.title("Expense Tracker Dashboard")
    root.geometry("500x550")
    root.configure(bg="#1e1e2f")   # Dark Background

    # Hover Effects
    def on_enter(e):
        e.widget['background'] = '#3e8e41'

    def on_leave(e):
        e.widget['background'] = '#4CAF50'

    # Main Card Frame (Center UI)
    frame = tk.Frame(root, bg="#2c2c3e", padx=30, pady=30)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    # Welcome Text
    tk.Label(frame,
             text=f"Welcome, {user[1]}",
             font=("Segoe UI", 20, "bold"),
             fg="white",
             bg="#2c2c3e").pack(pady=20)

    # Styled Button Function
    def create_button(text, command):
        btn = tk.Button(frame,
                        text=text,
                        command=command,
                        bg="#4CAF50",
                        fg="white",
                        font=("Segoe UI", 12, "bold"),
                        width=20,
                        pady=8,
                        relief="flat",
                        cursor="hand2")
        btn.pack(pady=8)

        # Hover bind
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

    # Buttons
    create_button("Add Expense", open_add_expenses)
    create_button("View Expenses", open_view_expenses)
    create_button("Category Pie Chart", show_category_chart)
    create_button("Monthly Bar Chart", show_monthly_chart)

    # Exit Button (Red Color)
    exit_btn = tk.Button(frame,
                         text="Exit",
                         command=root.destroy,
                         bg="#e74c3c",
                         fg="white",
                         font=("Segoe UI", 12, "bold"),
                         width=20,
                         pady=8,
                         relief="flat",
                         cursor="hand2")
    exit_btn.pack(pady=15)

    root.mainloop()