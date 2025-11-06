import tkinter as tk
from tkinter import ttk
import random

class MathQuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Maths Quiz")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        self.root.configure(bg="#E8F0FE")

        self.style = ttk.Style()
        self.style.configure("TButton", font=("Poppins", 11, "bold"), padding=6)
        self.style.configure("TLabel", background="#E8F0FE", font=("Poppins", 12))
        self.style.configure("Title.TLabel", font=("Poppins", 18, "bold"), background="#E8F0FE", foreground="#1A73E8")
        self.style.configure("Question.TLabel", font=("Poppins", 20, "bold"), background="#E8F0FE", foreground="#202124")
        self.style.configure("Score.TLabel", font=("Poppins", 13, "bold"), background="#E8F0FE", foreground="#155724")

        self.score = 0
        self.question_count = 0
        self.attempt = 1
        self.difficulty = None
        self.create_menu_screen()

    # ---------- MENU ----------
    def create_menu_screen(self):
        self.clear_screen()
        ttk.Label(self.root, text="MATHS QUIZ", style="Title.TLabel").pack(pady=(30,10))
        ttk.Label(self.root, text="Choose Difficulty Level:", font=("Poppins", 13)).pack(pady=(0,15))

        ttk.Button(self.root, text="Easy (1-digit)", width=20, command=lambda: self.start_quiz(1)).pack(pady=5)
        ttk.Button(self.root, text="Moderate (2-digit)", width=20, command=lambda: self.start_quiz(2)).pack(pady=5)
        ttk.Button(self.root, text="Advanced (4-digit)", width=20, command=lambda: self.start_quiz(3)).pack(pady=5)

    # ---------- QUIZ SETUP ----------
    def start_quiz(self, level):
        self.difficulty = level
        self.score = 0
        self.question_count = 0
        self.next_question()

    def randomInt(self):
        if self.difficulty == 1:
            return random.randint(1, 9)
        elif self.difficulty == 2:
            return random.randint(10, 99)
        else:
            return random.randint(1000, 9999)

    def decideOperation(self):
        return random.choice(['+', '-'])

    # ---------- QUESTION DISPLAY ----------
    def next_question(self):
        if self.question_count == 10:
            self.display_results()
            return

        self.question_count += 1
        self.attempt = 1
        self.num1 = self.randomInt()
        self.num2 = self.randomInt()
        self.op = self.decideOperation()
        self.correct_ans = self.num1 + self.num2 if self.op == '+' else self.num1 - self.num2

        self.clear_screen()

        ttk.Label(self.root, text=f"Question {self.question_count} of 10", font=("Poppins", 12)).pack(pady=(20,5))
        ttk.Label(self.root, text=f"{self.num1} {self.op} {self.num2} =", style="Question.TLabel").pack(pady=10)

        self.answer_entry = ttk.Entry(self.root, font=("Poppins", 14), justify="center")
        self.answer_entry.pack(pady=10)
        self.answer_entry.focus()

        ttk.Button(self.root, text="Submit Answer", command=self.check_answer).pack(pady=10)

        self.feedback_label = ttk.Label(self.root, text="", font=("Poppins", 12, "bold"))
        self.feedback_label.pack(pady=10)

    # ---------- CHECK ANSWER ----------
    def check_answer(self):
        try:
            user_ans = int(self.answer_entry.get())
        except ValueError:
            self.feedback_label.config(text="⚠️ Please enter a valid number!", foreground="#D93025")
            return

        if user_ans == self.correct_ans:
            if self.attempt == 1:
                self.score += 10
                self.feedback_label.config(text="✅ Correct! +10 points", foreground="#188038")
            else:
                self.score += 5
                self.feedback_label.config(text="✅ Correct on 2nd try! +5 points", foreground="#188038")
            self.root.after(1000, self.next_question)
        else:
            if self.attempt == 1:
                self.feedback_label.config(text="❌ Incorrect. Try again!", foreground="#D93025")
                self.attempt += 1
                self.answer_entry.delete(0, tk.END)
            else:
                self.feedback_label.config(text=f"❌ Wrong again! Correct answer: {self.correct_ans}", foreground="#D93025")
                self.root.after(1500, self.next_question)

    # ---------- RESULTS ----------
    def display_results(self):
        self.clear_screen()
        ttk.Label(self.root, text="🎉 QUIZ COMPLETE 🎉", style="Title.TLabel").pack(pady=25)
        ttk.Label(self.root, text=f"Your Score: {self.score}/100", style="Score.TLabel").pack(pady=5)
        grade = self.get_grade(self.score)
        ttk.Label(self.root, text=f"Grade: {grade}", font=("Poppins", 13, "bold"), foreground="#202124").pack(pady=10)

        ttk.Button(self.root, text="Play Again", command=self.create_menu_screen).pack(pady=10)
        ttk.Button(self.root, text="Exit", command=self.root.destroy).pack()

    def get_grade(self, score):
        if score >= 90:
            return "A+"
        elif score >= 80:
            return "A"
        elif score >= 70:
            return "B"
        elif score >= 60:
            return "C"
        elif score >= 50:
            return "D"
        else:
            return "F"

    # ---------- UTILS ----------
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

# ---------- MAIN ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = MathQuizApp(root)
    root.mainloop()
