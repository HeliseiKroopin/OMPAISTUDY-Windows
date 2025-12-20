import tkinter as tk
import subprocess
import sys

def run_register():
    try:
        subprocess.Popen([sys.executable, "login.exe"])
    except Exception as e:
        print(f"Error launching login: {e}")

def run_login():
    try:
        subprocess.Popen([sys.executable, "register.exe"])
    except Exception as e:
        print(f"Error launching register.py: {e}")

# Main Window Setup
root = tk.Tk()
root.title("Main Menu")
root.geometry("300x200")

# Header Label
label = tk.Label(root, text="Xush kelibsiz!", font=("Arial", 14))
label.pack(pady=20)

btn_kirish = tk.Button(root, text="kirish", width=20, command=run_register)
btn_kirish.pack(pady=10)

btn_reg = tk.Button(root, text="ro'yxatdan o'tish", width=20, command=run_login)
btn_reg.pack(pady=10)

root.mainloop()