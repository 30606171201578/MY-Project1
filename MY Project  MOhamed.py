# مكتبات
from tkinter import *
import random # عشان اختار عشوائي

# انشاء واجهه
root = Tk()
# اسم الواجهه
root.title("حجرة ورقة مقص")


# كتابه الاسم علي GUI
Label(root, text="لعبة حجرة - ورقة - مقص", font="Helvetica 26 bold", bg="#e3f2fd", fg="#1976d2").pack(pady=10)

# متغير لبدا قيمه ب صفر
player_score = 0
computer_score = 0
# اسم لعرض نتيجه
score_label = Label(root, text="انا: 0     |     الكمبيوتر: 0",
                   font="Helvetica 24 bold", bg="white", fg="#1565c0",
                   width=35, height=2)
score_label.pack(pady=20)

# منطقه النتيجه
result_label = Label(root, text="اختار عشان تلعب",
                    font="Helvetica 18", bg="#ffffff", fg="#37474f",
                    width=50, height=6)
result_label.pack(pady=20)

# لسته عشان الاااختيار العشوائي
choices = ["حجرة", "ورقة", "مقص"]

# دوال عشان اما اعمل استدعاء
def play_rock():
    play("حجرة")

def play_paper():
    play("ورقة")

def play_scissors():
    play("مقص")

# داله العب
def play(player):
    # عشان اسحب النتيجه الي هيا صفر
    global player_score, computer_score
    # عشان كمبيوتر يختار عشوائي
    computer = random.choice(choices)

    # داله شرطيه عشان يشوف نتيجه لو تعادل يعرض ان نتيجه تعادل
    if player == computer:
        result_label.config(text=f"أنت: {player}\nالكمبيوتر: {computer}\n\nتعادل!", fg="#ff9800")

    # بيتاكد لو انا الي فزت مش كمبيوتر
    elif (player == "حجرة" and computer == "مقص") or \
         (player == "ورقة" and computer == "حجرة") or \
         (player == "مقص" and computer == "ورقة"):
        # بيزود نتيجتي
        player_score += 1
        result_label.config(text=f"أنت: {player}\nالكمبيوتر: {computer}\n\nفزت أنت!", fg="#2e7d32")
    # عشان لو الكمبيوتر هوا الي فاز
    else:
        # بيزود نتيجه كمبيوتر
        computer_score += 1

        result_label.config(text=f"أنت: {player}\nالكمبيوتر: {computer}\n\nالكمبيوتر فاز!", fg="#c62828")

    # بيعدل النتيجه بعد الانتهاء من تحقيقات

    score_label.config(text=f"أنت: {player_score}     |     الكمبيوتر: {computer_score}")


# ازرار اللعب حجره ورقه مقص
Button(root, text="حجرة", font="Helvetica 22 bold", bg="#d32f2f", fg="white", width=12, height=2, command=play_rock).pack(pady=12)
Button(root, text="ورقة", font="Helvetica 22 bold", bg="#388e3c", fg="white", width=12, height=2, command=play_paper).pack(pady=12)
Button(root, text="مقص",  font="Helvetica 22 bold", bg="#1976d2", fg="white", width=12, height=2, command=play_scissors).pack(pady=12)

root.mainloop()