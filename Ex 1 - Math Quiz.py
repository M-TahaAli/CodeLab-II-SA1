import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Arithmetic Quiz")
root.geometry("400x300")

level = 1
score = 0
q_count = 0
tries = 1
n1 = 0
n2 = 0
op = "+"
right_ans = 0

entry = None
msg_label = None


def displayMenu():
    global score, q_count
    score = 0
    q_count = 0

    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="DIFFICULTY LEVEL", font=("Arial", 14)).pack(pady=15)
    tk.Button(root, text="1. Easy", command=lambda: start_game(1)).pack(pady=5)
    tk.Button(root, text="2. Moderate", command=lambda: start_game(2)).pack(pady=5)
    tk.Button(root, text="3. Advanced", command=lambda: start_game(3)).pack(pady=5)


def start_game(choice):
    global level, score, q_count
    level = choice
    score = 0
    q_count = 0
    make_question()


def randomInt(diff):
    if diff == 1:
        return random.randint(1, 9)
    elif diff == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


def decideOperation():
    if random.randint(1, 2) == 1:
        return "+"
    else:
        return "-"


def make_question():
    global q_count, tries, n1, n2, op, right_ans

    if q_count == 10:
        displayResults(score)
        return

    q_count = q_count + 1
    tries = 1
    n1 = randomInt(level)
    n2 = randomInt(level)
    op = decideOperation()

    if op == "+":
        right_ans = n1 + n2
    else:
        right_ans = n1 - n2

    displayProblem(n1, op, n2)


def displayProblem(a, sign, b):
    global entry, msg_label

    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Question " + str(q_count) + " of 10").pack()
    tk.Label(root, text="Score: " + str(score)).pack()
    tk.Label(root, text=str(a) + " " + sign + " " + str(b) + " =", font=("Arial", 16)).pack(pady=15)

    entry = tk.Entry(root)
    entry.pack(pady=5)

    tk.Button(root, text="Submit", command=check_guess).pack(pady=10)

    msg_label = tk.Label(root, text="")
    msg_label.pack()


def isCorrect(guess, answer):
    if guess == answer:
        return True
    else:
        return False


def check_guess():
    global score, tries

    text = entry.get()
    if text == "" or not text.lstrip("-").isdigit():
        msg_label.config(text="Enter a number.")
        return

    guess = int(text)

    if isCorrect(guess, right_ans):
        if tries == 1:
            score = score + 10
            messagebox.showinfo("Result", "Correct! +10 points")
        else:
            score = score + 5
            messagebox.showinfo("Result", "Correct! +5 points")
        make_question()
    else:
        if tries == 1:
            tries = 2
            entry.delete(0, tk.END)
            msg_label.config(text="Wrong, try one more time.")
        else:
            messagebox.showinfo("Result", "Wrong again. Answer was " + str(right_ans))
            make_question()


def displayResults(final_score):
    for w in root.winfo_children():
        w.destroy()

    if final_score > 90:
        grade = "A+"
    elif final_score >= 80:
        grade = "A"
    elif final_score >= 70:
        grade = "B"
    elif final_score >= 60:
        grade = "C"
    elif final_score >= 50:
        grade = "D"
    else:
        grade = "F"

    tk.Label(root, text="Game Over", font=("Arial", 14)).pack(pady=10)
    tk.Label(root, text="Final Score: " + str(final_score) + "/100").pack(pady=5)
    tk.Label(root, text="Grade: " + grade).pack(pady=5)

    tk.Button(root, text="Play Again", command=displayMenu).pack(pady=10)
    tk.Button(root, text="Quit", command=root.quit).pack(pady=5)


displayMenu()
root.mainloop()