import tkinter as tk
import random

# Variables to track the quiz state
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

# Color palette and typography for a cleaner look
BG_MAIN = "#F4F6FB"
CARD_BG = "#FFFFFF"
TEXT_DARK = "#1E293B"
TEXT_MUTED = "#64748B"
ACCENT_BLUE = "#2563EB"
ACCENT_GREEN = "#16A34A"
ACCENT_RED = "#DC2626"
ACCENT_SLATE = "#475569"

root = tk.Tk()
root.title("Arithmetic Quiz")
root.geometry("500x390")
root.configure(bg=BG_MAIN)

# Main container frame for clean spacing
main_frame = tk.Frame(root, bg=BG_MAIN, padx=24, pady=14)
main_frame.pack(fill="both", expand=True)


def clear_window():
    for widget in main_frame.winfo_children():
        widget.destroy()


def create_card():
    card = tk.Frame(
        main_frame,
        bg=CARD_BG,
        highlightbackground="#CBD5E1",
        highlightthickness=1,
        padx=24,
        pady=18,
    )
    card.pack(fill="both", expand=True)
    return card


def randomInt(lvl):
    if lvl == 1:
        return random.randint(1, 9)
    elif lvl == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


def decideOperation():
    if random.randint(1, 2) == 1:
        return "+"
    else:
        return "-"


def isCorrect(user_ans):
    return user_ans == right_ans


def displayMenu():
    clear_window()
    card = create_card()

    tk.Label(
        card,
        text="ARITHMETIC QUIZ",
        font=("Segoe UI", 18, "bold"),
        bg=CARD_BG,
        fg=TEXT_DARK,
    ).pack(pady=(0, 2))

    tk.Label(
        card,
        text="DIFFICULTY LEVEL",
        font=("Segoe UI", 10, "bold"),
        bg=CARD_BG,
        fg=ACCENT_BLUE,
    ).pack(pady=(0, 8))

    tk.Label(
        card,
        text="Choose a difficulty level to start 10 questions:",
        font=("Segoe UI", 10),
        bg=CARD_BG,
        fg=TEXT_MUTED,
    ).pack(pady=(0, 10))

    btn_configs = [
        ("Easy (1-Digit)", 1, "#2563EB"),
        ("Moderate (2-Digit)", 2, "#0D9488"),
        ("Advanced (4-Digit)", 3, "#7C3AED"),
    ]

    for label_text, lvl_num, color in btn_configs:
        btn_holder = tk.Frame(card, width=240, height=40, bg=CARD_BG)
        btn_holder.pack(pady=4)
        btn_holder.pack_propagate(False)

        tk.Button(
            btn_holder,
            text=label_text,
            font=("Segoe UI", 10, "bold"),
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=lambda l=lvl_num: start_game(l),
        ).pack(fill="both", expand=True)


def start_game(chosen_level):
    global level, score, q_count
    level = chosen_level
    score = 0
    q_count = 0
    make_question()


def make_question():
    global q_count, tries, n1, n2, op, right_ans

    if q_count >= 10:
        displayResults()
        return

    q_count += 1
    tries = 1
    n1 = randomInt(level)
    n2 = randomInt(level)
    op = decideOperation()

    if op == "+":
        right_ans = n1 + n2
    else:
        right_ans = n1 - n2

    displayProblem()


def displayProblem():
    global entry, msg_label

    clear_window()
    card = create_card()

    # Top status bar showing progress and score
    top_bar = tk.Frame(card, bg=CARD_BG)
    top_bar.pack(fill="x", pady=(0, 12))

    tk.Label(
        top_bar,
        text=f"Question {q_count} of 10",
        font=("Segoe UI", 10, "bold"),
        bg=CARD_BG,
        fg=TEXT_MUTED,
    ).pack(side="left")

    tk.Label(
        top_bar,
        text=f"Score: {score}",
        font=("Segoe UI", 10, "bold"),
        bg=CARD_BG,
        fg=ACCENT_BLUE,
    ).pack(side="right")

    # Arithmetic expression display
    tk.Label(
        card,
        text=f"{n1}  {op}  {n2}  =  ?",
        font=("Segoe UI", 22, "bold"),
        bg=CARD_BG,
        fg=TEXT_DARK,
    ).pack(pady=(10, 14))

    entry = tk.Entry(
        card,
        font=("Segoe UI", 13),
        justify="center",
        width=14,
        relief="solid",
        bd=1,
    )
    entry.pack(pady=(0, 12), ipady=4)
    entry.focus()
    entry.bind("<Return>", lambda event: check_guess())

    tk.Button(
        card,
        text="Submit",
        font=("Segoe UI", 11, "bold"),
        bg=ACCENT_BLUE,
        fg="white",
        activebackground="#1D4ED8",
        activeforeground="white",
        relief="flat",
        width=16,
        pady=7,
        cursor="hand2",
        command=check_guess,
    ).pack(pady=(0, 10))

    msg_label = tk.Label(
        card,
        text="",
        font=("Segoe UI", 10, "bold"),
        bg=CARD_BG,
        fg=TEXT_MUTED,
        wraplength=380,
    )
    msg_label.pack(pady=(4, 0))


def check_guess():
    global score, tries

    raw_text = entry.get().strip()
    check_str = raw_text[1:] if raw_text.startswith("-") else raw_text

    if not check_str.isdigit() or check_str == "":
        msg_label.config(text="Please enter a valid whole number.", fg=ACCENT_RED)
        return

    user_ans = int(raw_text)

    if isCorrect(user_ans):
        points = 10 if tries == 1 else 5
        score += points
        msg_label.config(text=f"Correct! +{points} points", fg=ACCENT_GREEN)
        root.after(800, make_question)
    else:
        if tries == 1:
            tries = 2
            msg_label.config(text="Not quite — try one more time!", fg=ACCENT_RED)
            entry.delete(0, tk.END)
            entry.focus()
        else:
            msg_label.config(
                text=f"Incorrect. The right answer was {right_ans}.",
                fg=ACCENT_RED,
            )
            root.after(1100, make_question)


def get_grade(final_score):
    if final_score > 90:
        return "A+"
    elif final_score >= 80:
        return "A"
    elif final_score >= 70:
        return "B"
    elif final_score >= 60:
        return "C"
    else:
        return "D"


def displayResults():
    clear_window()
    card = create_card()

    grade = get_grade(score)

    tk.Label(
        card,
        text="QUIZ COMPLETE",
        font=("Segoe UI", 18, "bold"),
        bg=CARD_BG,
        fg=TEXT_DARK,
    ).pack(pady=(6, 8))

    tk.Label(
        card,
        text=f"Final Score: {score} / 100",
        font=("Segoe UI", 14, "bold"),
        bg=CARD_BG,
        fg=ACCENT_BLUE,
    ).pack(pady=4)

    tk.Label(
        card,
        text=f"Grade: {grade}",
        font=("Segoe UI", 13, "bold"),
        bg=CARD_BG,
        fg=ACCENT_GREEN,
    ).pack(pady=(2, 16))

    tk.Button(
        card,
        text="Play Again",
        font=("Segoe UI", 11, "bold"),
        bg=ACCENT_BLUE,
        fg="white",
        activebackground="#1D4ED8",
        activeforeground="white",
        relief="flat",
        width=18,
        pady=7,
        cursor="hand2",
        command=displayMenu,
    ).pack(pady=4)

    tk.Button(
        card,
        text="Quit",
        font=("Segoe UI", 11, "bold"),
        bg=ACCENT_SLATE,
        fg="white",
        activebackground="#334155",
        activeforeground="white",
        relief="flat",
        width=18,
        pady=7,
        cursor="hand2",
        command=root.quit,
    ).pack(pady=4)


displayMenu()
root.mainloop()