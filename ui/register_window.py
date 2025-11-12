import tkinter as tk
from tkinter import messagebox
from utils.db_setup import get_connection

def open_register_window(parent_window):
    reg_window = tk.Toplevel(parent_window)
    reg_window.title("Register Account")
    reg_window.geometry("350x250")

    tk.Label(reg_window, text="Create Account", font=("Arial", 16, "bold")).pack(pady=10)

    tk.Label(reg_window, text="Username:").pack()
    username_entry = tk.Entry(reg_window)
    username_entry.pack()

    tk.Label(reg_window, text="Password:").pack()
    password_entry = tk.Entry(reg_window, show="*")
    password_entry.pack()

    def register_user():
        username = username_entry.get().strip()
        password = password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Input Error", "All fields are required!")
            return

        conn = get_connection()
        c = conn.cursor()
        try:
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            messagebox.showinfo("Success", "Registration successful! You can now log in.")
            reg_window.destroy()
        except Exception as e:
            messagebox.showerror("Error", "Username already exists!")
        finally:
            conn.close()

    tk.Button(reg_window, text="Register", command=register_user, bg="green", fg="white", width=10).pack(pady=10)
