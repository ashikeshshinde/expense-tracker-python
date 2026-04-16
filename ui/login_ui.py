import tkinter as tk
from tkinter import messagebox
from auth import login_user, register_user
from ui.dashboard_ui import open_dashboard

def open_login():
    root = tk.Tk()
    root.title("Expense Tracker - Login")
    root.geometry("400x350")
    root.configure(bg="#1e1e2f")

    # ---- Frame ----
    frame = tk.Frame(root, bg="#2b2b3c", padx=20, pady=30)
    frame.pack(pady=40)

    tk.Label(frame, text="Login", font=("Arial", 18), bg="#2b2b3c", fg="white").pack(pady=10)
    tk.Label(frame, text="Username", bg="#2b2b3c", fg="white").pack()
    username_entry = tk.Entry(frame)
    username_entry.pack(pady=5)

    tk.Label(frame, text="Password", bg="#2b2b3c", fg="white").pack()
    password_entry = tk.Entry(frame, show="*")
    password_entry.pack(pady=5)

    # ---- Login function ----
    def login():
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        if not username or not password:
            messagebox.showwarning("Input Error", "Enter both username and password")
            return
        success, response = login_user(username, password)
        if success:
            root.destroy()
            open_dashboard(response)
        else:
            messagebox.showerror("Login Failed", response)

    # ---- Register function ----
    def register():
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        if not username or not password:
            messagebox.showwarning("Input Error", "Enter both username and password")
            return
        success, msg = register_user(username, password)
        if success:
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showerror("Error", msg)

    # ---- Buttons ----
    tk.Button(frame, text="Login", command=login, bg="#4CAF50", fg="white").pack(pady=10)
    tk.Button(frame, text="Register", command=register, bg="#2196F3", fg="white").pack(pady=0.005)

    root.mainloop()