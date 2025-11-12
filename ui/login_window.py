import tkinter as tk
from tkinter import messagebox
from utils.db_setup import get_connection
from ui.register_window import open_register_window
from ui.dashboard_window import open_dashboard

def open_login_window():
    window = tk.Tk()
    window.title("Login System")
    window.geometry("350x250")

    tk.Label(window, text="Login Page", font=("Arial", 16, "bold")).pack(pady=10)

    tk.Label(window, text="Username:").pack()
    username_entry = tk.Entry(window)
    username_entry.pack()

    tk.Label(window, text="Password:").pack()
    password_entry = tk.Entry(window, show="*")
    password_entry.pack()

    def login_user():
        username = username_entry.get().strip()
        password = password_entry.get().strip()

        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        result = c.fetchone()
        conn.close()

        if result:
            messagebox.showinfo("Login Successful", f"Welcome, {username}!")
            window.destroy()
            open_dashboard(username)
        else:
            messagebox.showerror("Error", "Invalid username or password!")

    tk.Button(window, text="Login", command=login_user, bg="blue", fg="white", width=10).pack(pady=10)
    tk.Button(window, text="Register", command=lambda: open_register_window(window),
              bg="gray", fg="white", width=10).pack(pady=5)
    tk.Button(window, text="Exit", command=window.destroy, bg="red", fg="white", width=10).pack(pady=5)

    window.mainloop()
