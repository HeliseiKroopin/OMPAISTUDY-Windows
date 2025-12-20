import tkinter as tk
from tkinter import messagebox
import requests
import time

class AiStudyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AiStudy Automation System")
        self.geometry("500x650")
        self.token = ""
        
        # Ma'lumotlar (view.py dan olingan)
        self.course_data = {
            "courses": [1, 2, 3, 4],
            "lessons": [
                1, 47, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19,
                20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
                31, 32, 33, 34, 35, 36, 37, 38, 39,
                40, 41, 42, 43, 44, 45, 46
            ],
            "quizzes": [1, 2, 3, 4, 5]
        }

        # Test javoblari (func1.py dan olingan)
        self.quiz_answers = {
            1: {"quizId": 1, "quizQuestions": [{"quizQuestionId": 1, "answers": [{"answerId": 2, "state": True}]}, {"quizQuestionId": 2, "answers": [{"answerId": 8, "state": True}]}, {"quizQuestionId": 3, "answers": [{"answerId": 12, "state": True}]}, {"quizQuestionId": 4, "answers": [{"answerId": 14, "state": True}]}, {"quizQuestionId": 5, "answers": [{"answerId": 18, "state": True}]}, {"quizQuestionId": 6, "answers": [{"answerId": 22, "state": True}]}]},
            2: {"quizId": 2, "quizQuestions": [{"quizQuestionId": 7, "answers": [{"answerId": 26, "state": True}]}, {"quizQuestionId": 8, "answers": [{"answerId": 29, "state": True}]}, {"quizQuestionId": 9, "answers": [{"answerId": 34, "state": True}]}, {"quizQuestionId": 10, "answers": [{"answerId": 37, "state": True}]}, {"quizQuestionId": 11, "answers": [{"answerId": 41, "state": True}]}, {"quizQuestionId": 12, "answers": [{"answerId": 48, "state": True}]}]},
            3: {"quizId": 3, "quizQuestions": [{"quizQuestionId": 13, "answers": [{"answerId": 50, "state": True}]}, {"quizQuestionId": 14, "answers": [{"answerId": 53, "state": True}]}, {"quizQuestionId": 15, "answers": [{"answerId": 59, "state": True}]}, {"quizQuestionId": 16, "answers": [{"answerId": 62, "state": True}]}, {"quizQuestionId": 17, "answers": [{"answerId": 68, "state": True}]}, {"quizQuestionId": 18, "answers": [{"answerId": 70, "state": True}]}, {"quizQuestionId": 19, "answers": [{"answerId": 75, "state": True}]}]},
            4: {"quizId": 4, "quizQuestions": [{"quizQuestionId": 20, "answers": [{"answerId": 77, "state": True}]}, {"quizQuestionId": 21, "answers": [{"answerId": 82, "state": True}]}, {"quizQuestionId": 22, "answers": [{"answerId": 86, "state": True}]}, {"quizQuestionId": 23, "answers": [{"answerId": 90, "state": True}]}, {"quizQuestionId": 24, "answers": [{"answerId": 95, "state": True}]}, {"quizQuestionId": 25, "answers": [{"answerId": 100, "state": True}]}, {"quizQuestionId": 26, "answers": [{"answerId": 101, "state": True}]}]},
            5: {"quizId": 5, "quizQuestions": [{"quizQuestionId": 27, "answers": [{"answerId": 106, "state": True}]}, {"quizQuestionId": 28, "answers": [{"answerId": 112, "state": True}]}, {"quizQuestionId": 29, "answers": [{"answerId": 114, "state": True}]}, {"quizQuestionId": 30, "answers": [{"answerId": 117, "state": True}]}, {"quizQuestionId": 31, "answers": [{"answerId": 122, "state": True}]}, {"quizQuestionId": 32, "answers": [{"answerId": 127, "state": True}]}, {"quizQuestionId": 33, "answers": [{"answerId": 130, "state": True}]}, {"quizQuestionId": 34, "answers": [{"answerId": 135, "state": True}]}, {"quizQuestionId": 35, "answers": [{"answerId": 139, "state": True}]}, {"quizQuestionId": 36, "answers": [{"answerId": 142, "state": True}]}, {"quizQuestionId": 37, "answers": [{"answerId": 146, "state": True}]}, {"quizQuestionId": 38, "answers": [{"answerId": 149, "state": True}]}]}
        }

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)
        self.show_main_menu()

    def clear_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_main_menu(self):
        self.clear_screen()
        tk.Label(self.container, text="AiStudy Manager", font=("Arial", 20, "bold")).pack(pady=50)
        tk.Button(self.container, text="Kirish (Login)", width=25, height=2, bg="#27ae60", fg="white", command=self.show_login_page).pack(pady=10)
        tk.Button(self.container, text="Ro'yxatdan o'tish", width=25, height=2, bg="#2980b9", fg="white", command=self.show_register_page).pack(pady=10)

    def show_login_page(self):
        self.clear_screen()
        tk.Label(self.container, text="LOGIN", font=("Arial", 14, "bold")).pack(pady=20)
        tk.Label(self.container, text="Username").pack()
        self.ent_u = tk.Entry(self.container, width=30); self.ent_u.pack(pady=5)
        tk.Label(self.container, text="Password").pack()
        self.ent_p = tk.Entry(self.container, width=30, show="*"); self.ent_p.pack(pady=5)
        tk.Button(self.container, text="Kirish", bg="#27ae60", fg="white", command=self.do_login).pack(pady=20)
        tk.Button(self.container, text="Orqaga", command=self.show_main_menu).pack()

    def do_login(self):
        url = "https://api.aistudy.uz/api/StudyAILms/Account/Login"
        payload = {"username": self.ent_u.get(), "password": self.ent_p.get(), "remember": False}
        try:
            res = requests.post(url, json=payload).json()
            token = res.get("result", {}).get("token")
            if token:
                self.token = token
                self.show_dashboard()
            else: messagebox.showerror("Xato", "Login xato!")
        except: messagebox.showerror("Xato", "Server ulanishida xato!")

    def show_register_page(self):
        self.clear_screen()
        tk.Label(self.container, text="REGISTRATION", font=("Arial", 12, "bold")).pack(pady=10)
        fields = ["Passport Number", "Year (YYYY)", "Month (MM)", "Day (DD)", "Username", "Password", "Confirm", "Verify Code"]
        self.reg_entries = {}
        for f in fields:
            tk.Label(self.container, text=f).pack()
            e = tk.Entry(self.container, width=35, show="*" if "Password" in f or "Confirm" in f else "")
            e.pack(); self.reg_entries[f] = e
        tk.Button(self.container, text="Ro'yxatdan o'tish", bg="#2980b9", fg="white", command=self.do_register).pack(pady=15)
        tk.Button(self.container, text="Orqaga", command=self.show_main_menu).pack()

    def do_register(self):
        try:
            # Ma'lumotlarni yig'ish
            num = self.reg_entries['Passport Number'].get().strip()
            y = self.reg_entries['Year (YYYY)'].get().strip()
            m = self.reg_entries['Month (MM)'].get().strip()
            d = self.reg_entries['Day (DD)'].get().strip()
            bdate = f"{y}-{m}-{d}"
            
            p_payload = {
                "documentType": 2,
                "seria": "I-FR",
                "number": num,
                "birthdate": bdate,
                "registration": "someValue"
            }
            
            # 1-API: UID olish
            p_res = requests.post("https://api.aistudy.uz/api/StudyAILms/Account/GetPersonDataFromGcp", json=p_payload, timeout=15)
            uid = p_res.json().get("result")
            
            if not uid or uid == "null":
                messagebox.showwarning("Xato", "UID topilmadi!")
                return

            # 2-API: Ro'yxatdan o'tish
            r_payload = {
                "uid": uid,
                "username": self.reg_entries['Username'].get().strip(),
                "password": self.reg_entries['Password'].get(),
                "confirmPassword": self.reg_entries['Confirm'].get(),
                "verificationCode": self.reg_entries['Verify Code'].get().strip()
            }
            
            reg_res = requests.post("https://api.aistudy.uz/api/StudyAILms/Account/UserRegisteration", json=r_payload, timeout=15)
            
            if reg_res.status_code in [200, 201]:
                messagebox.showinfo("Muvaffaqiyat", "Ro'yxatdan muvaffaqiyatli o'tdingiz!")
                self.show_login_page()
            else:
                messagebox.showerror("Xato", f"Server xatosi: {reg_res.text}")

        except Exception as e:
            messagebox.showerror("Kritik Xato", f"Mantiqda xato: {str(e)}")

    def show_dashboard(self):
        self.clear_screen()
        tk.Label(self.container, text="Boshqaruv Paneli", font=("Arial", 14, "bold")).pack(pady=20)
        self.btn_auto = tk.Button(self.container, text="START AUTOMATION (View + Quiz)", width=35, height=3, bg="#8e44ad", fg="white", command=self.run_all)
        self.btn_auto.pack(pady=10)
        self.log = tk.Text(self.container, height=15, width=55, bg="#f0f0f0"); self.log.pack(pady=10)

    def log_msg(self, msg):
        self.log.insert("end", f"{msg}\n")
        self.log.see("end")
        self.update()

    def run_all(self):
        self.btn_auto.config(state="disabled")
        headers = {"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"}
        
        try:
            # 1. Kurslarni boshlash
            for cid in self.course_data["courses"]:
                url = f"https://api.aistudy.uz/api/StudyAILms/Progress/StartCourseProgress?courseId={cid}"
                requests.post(url, headers=headers, json={})
                self.log_msg(f"Kurs boshlandi: ID {cid}")

            # 2. Videolarni ko'rish (Hamma listlar birlashtirilgan)
            v_url = "https://api.aistudy.uz/api/StudyAILms/UserWatchStory/CreateOrUpdateLessonWatch"
            for lid in self.course_data["lessons"]:
                payload = {"lessonId": lid, "language": "uz", "percentJson": {"uz": "100.00", "ru": "100.00", "en": "100.00"}, "usedTime": 1000.96}
                requests.post(v_url, headers=headers, json=payload)
                self.log_msg(f"Ko'rildi: Lesson {lid}")
                time.sleep(0.1) # Server bloklamasligi uchun kichik pauza

            # 3. Testlarni topshirish
            t_url = "https://api.aistudy.uz/api/StudyAILms/Quiz/CheckQuizAndSaveResult"
            for qid in self.course_data["quizzes"]:
                if qid in self.quiz_answers:
                    requests.post(t_url, headers=headers, json=self.quiz_answers[qid])
                    self.log_msg(f"Test topshirildi: Quiz {qid}")

            messagebox.showinfo("Tayyor", "Barcha amallar yakunlandi!")
        except Exception as e: self.log_msg(f"XATO: {e}")
        finally: self.btn_auto.config(state="normal")

if __name__ == "__main__":
    app = AiStudyApp()
    app.mainloop()