import tkinter as tk
from tkinter import messagebox
import requests
import subprocess  # <-- boshqa python fayl ishga tushirish uchun

LOGIN_URL = "https://api.aistudy.uz/api/StudyAILms/Account/Login"

def open_main_window():
    """Muvaffaqiyatli login keyin yangi oynani ochish"""
    main_window = tk.Tk()
    main_window.title("Main Window")
    main_window.geometry("400x200")

    tk.Label(main_window, text="✅ Login muvaffaqiyatli!\nBu endi Main Window", font=("Arial", 14)).pack(pady=20)

    def view_all_videos():
        try:
            # video_app.py faylini ishga tushiramiz
            subprocess.Popen(["python", "view.py"])
        except Exception as e:
            messagebox.showerror("Error", f"Fayl ishga tushmadi:\n{e}")

    tk.Button(main_window, text="Barcha videolarni ko'rish", command=view_all_videos, width=25, height=2).pack(pady=20)

    main_window.mainloop()


def login_request():
    username = username_entry.get()
    password = password_entry.get()

    if not username or not password:
        messagebox.showerror("Error", "Username va Password kiriting")
        return

    payload = {
        "username": username,
        "password": password,
        "remember": False
    }

    try:
        response = requests.post(
            LOGIN_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=10
        )

        # JSONni olish
        try:
            data = response.json()
        except Exception:
            messagebox.showerror("Error", "Serverdan JSON kelmadi")
            return

        if not data or not isinstance(data, dict):
            messagebox.showerror("Error", "Serverdan noto‘g‘ri javob keldi")
            print(data)
            return

        # Tokenni xavfsiz olish
        token = data.get("result")
        if token:
            token_value = token.get("token")
        else:
            token_value = None

        if token_value:
            # Tokenni filega saqlash
            with open("token.key", "w") as f:
                f.write(token_value)

            messagebox.showinfo("Success", "✅ Token olindi va saqlandi")
            print("TOKEN:", token_value)

            # eski oynani yopish va yangi oynani ochish
            window.destroy()  # Login oynani yopadi
            open_main_window()  # Main window ochadi

        else:
            messagebox.showerror("Login error", "❌ Token olinmadi")
            print(data)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ===== TKINTER UI =====
window = tk.Tk()
window.title("Login")
window.geometry("300x180")

tk.Label(window, text="Username").pack(pady=5)
username_entry = tk.Entry(window)
username_entry.pack()

tk.Label(window, text="Password").pack(pady=5)
password_entry = tk.Entry(window, show="*")
password_entry.pack()

tk.Button(
    window,
    text="Login",
    command=login_request,
    width=15
).pack(pady=15)

window.mainloop()