import tkinter as tk

def open_dashboard(username):
    dash = tk.Tk()
    dash.title("Dashboard")
    dash.geometry("350x200")

    tk.Label(dash, text=f"Welcome, {username}!", font=("Arial", 16, "bold")).pack(pady=20)
    tk.Label(dash, text="You are successfully logged in.").pack(pady=5)

    tk.Button(dash, text="Logout", command=dash.destroy, bg="red", fg="white", width=10).pack(pady=15)
    dash.mainloop()
