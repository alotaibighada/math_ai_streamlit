import tkinter as tk
import random

# ------------------ إعداد المتغيرات ------------------
score = 0
level = 1
correct_answer = 0

# ------------------ وظائف اللعبة ------------------
def generate_question():
    global correct_answer
    global level

    # زيادة مستوى الصعوبة حسب النقاط
    if score >= 10:
        level = 3
    elif score >= 5:
        level = 2
    else:
        level = 1

    # تحديد نطاق الأرقام حسب المستوى
    if level == 1:
        a = random.randint(1, 5)
        b = random.randint(1, 5)
    elif level == 2:
        a = random.randint(1, 10)
        b = random.randint(1, 10)
    else:
        a = random.randint(5, 15)
        b = random.randint(5, 15)

    correct_answer = a * b
    question_label.config(text=f"ما هو {a} × {b}؟", fg="darkblue")
    answer_entry.delete(0, tk.END)
    result_label.config(text="")

def check_answer():
    global score
    user_answer = answer_entry.get()
    try:
        user_answer = int(user_answer)
    except:
        result_label.config(text="❗ الرجاء إدخال رقم فقط!", fg="red")
        return

    if user_answer == correct_answer:
        score += 1
        result_label.config(text=f"✅ صحيح! نقاطك: {score}", fg="green")
        root.configure(bg="#D0F0C0")  # أخضر فاتح عند الصح
    else:
        result_label.config(text=f"❌ خطأ! الجواب الصحيح: {correct_answer}. نقاطك: {score}", fg="red")
        root.configure(bg="#F8D7DA")  # أحمر فاتح عند الخطأ

    # تحديث المستوى في الشاشة
    level_label.config(text=f"المستوى: {level}")

# ------------------ واجهة المستخدم ------------------
root = tk.Tk()
root.title("لعبة جدول الضرب - متقدمة 🧮")
root.geometry("400x300")
root.configure(bg="#FFFACD")  # خلفية افتراضية

# العنوان
title_label = tk.Label(root, text="لعبة جدول الضرب 🧮", font=("Arial", 18, "bold"), bg="#FFFACD")
title_label.pack(pady=10)

# مستوى اللاعب
level_label = tk.Label(root, text=f"المستوى: {level}", font=("Arial", 14), bg="#FFFACD")
level_label.pack(pady=5)

# السؤال
question_label = tk.Label(root, text="اضغط (سؤال جديد) للبدء", font=("Arial", 16, "bold"), bg="#FFFACD")
question_label.pack(pady=10)

# مربع الإجابة
answer_entry = tk.Entry(root, font=("Arial", 14), width=10, justify="center", bg="#E0FFFF")
answer_entry.pack(pady=5)

# زر التحقق
check_button = tk.Button(root, text="تحقق ✅", command=check_answer, font=("Arial", 14, "bold"),
                         bg="#7FFFD4", fg="black")
check_button.pack(pady=5)

# زر سؤال جديد
new_question_button = tk.Button(root, text="سؤال جديد 🆕", command=generate_question, font=("Arial", 14, "bold"),
                                bg="#FFD700", fg="black")
new_question_button.pack(pady=5)

# نتيجة الإجابة
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#FFFACD")
result_label.pack(pady=10)

root.mainloop()
