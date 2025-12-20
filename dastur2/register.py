import tkinter as tk
from tkinter import messagebox
import requests
import subprocess
import sys

def start_registration():
    # --- STEP 1: Get UID from GCP API ---
    person_api = "https://api.aistudy.uz/api/StudyAILms/Account/GetPersonDataFromGcp"
    
    # Format birthdate from inputs
    birthdate = f"{ent_year.get()}-{ent_month.get()}-{ent_day.get()}"
    
    person_payload = {
        "documentType": 2,
        "seria": "I-FR",
        "number": ent_number.get(),
        "birthdate": birthdate,
        "registration": "someValue"
    }

    try:
        print("GCP APIga so'rov yuborilmoqda...")
        person_res = requests.post(person_api, json=person_payload, timeout=10)
        person_data = person_res.json()
        
        # Extract UID (the "result" field in your script)
        user_uid = person_data.get("result")

        if not user_uid or user_uid == "null":
            messagebox.showerror("Xato", "UID olinmadi. Pasport raqami yoki tug'ilgan sana xato bo'lishi mumkin.")
            return

        print(f"Olingan UID: {user_uid}")

        # --- STEP 2: User Registration ---
        register_api = "https://api.aistudy.uz/api/StudyAILms/Account/UserRegisteration"
        
        # Check if passwords match
        if ent_password.get() != ent_confirm.get():
            messagebox.showerror("Xato", "Parollar mos kelmadi!")
            return

        register_payload = {
            "uid": user_uid,
            "username": ent_username.get(),
            "password": ent_password.get(),
            "confirmPassword": ent_confirm.get(),
            "verificationCode": ent_verify.get()
        }

        print("Ro'yxatdan o'tish APIga so'rov yuborilmoqda...")
        reg_res = requests.post(register_api, json=register_payload, timeout=10)
        
        if reg_res.status_code == 200 or reg_res.status_code == 201:
            messagebox.showinfo("Muvaffaqiyat", "Ro'yxatdan muvaffaqiyatli o'tdingiz!")
            subprocess.Popen([sys.executable, "login.exe"])
        else:
            messagebox.showerror("Xato", f"Ro'yxatdan o'tishda xatolik: {reg_res.text}")

    except Exception as e:
        messagebox.showerror("Xato", f"Kutilmagan xatolik yuz berdi: {e}")

# --- UI Setup ---
root = tk.Tk()
root.title("Aistudy System")
root.geometry("450x550")
root.configure(padx=20, pady=20)

def create_label_entry(parent, label_text, is_password=False):
    frame = tk.Frame(parent)
    frame.pack(fill="x", pady=5)
    lbl = tk.Label(frame, text=label_text, width=20, anchor="w")
    lbl.pack(side="left")
    entry = tk.Entry(frame, show="*" if is_password else "")
    entry.pack(side="right", expand=True, fill="x")
    return entry

# Section 1: Identity Data
tk.Label(root, text="SHAXSIY MA'LUMOTLAR", font=("Arial", 10, "bold")).pack(pady=10)
ent_number = create_label_entry(root, "Passport Number:")
ent_year = create_label_entry(root, "Birth Year (YYYY):")
ent_month = create_label_entry(root, "Birth Month (MM):")
ent_day = create_label_entry(root, "Birth Day (DD):")

# Section 2: Account Data
tk.Label(root, text="AKKAUNT MA'LUMOTLARI", font=("Arial", 10, "bold")).pack(pady=10)
ent_username = create_label_entry(root, "Username:")
ent_password = create_label_entry(root, "Password:", True)
ent_confirm = create_label_entry(root, "Confirm Password:", True)
ent_verify = create_label_entry(root, "Verification Code:")

# Register Button
btn_submit = tk.Button(root, text="RO'YXATDAN O'TISH", bg="#3498db", fg="white", 
                       font=("Arial", 11, "bold"), height=2, command=start_registration)
btn_submit.pack(fill="x", pady=20)

root.mainloop()