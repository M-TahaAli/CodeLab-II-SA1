import tkinter as tk
from tkinter import messagebox
import random

# Create the main window
root = tk.Tk()
root.title("Arithmetic Quiz")
root.geometry("400x300")
root.configure(bg="lightblue")

#Variables to track the quiz state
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


#Display the difficulty selection screen
def displayMenu():
    global score, q_count
    score = 0
    q_count = 0

    #Remove old widgets from the window
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="DIFFICULTY LEVEL", font=("Arial", 14), bg="lightblue").pack(pady=15)
    tk.Button(root, text="1. Easy", command=lambda: start_game(1), bg="lightgreen").pack(pady=5)
    tk.Button(root, text="2. Moderate", command=lambda: start_game(2), bg="lightyellow").pack(pady=5)
    tk.Button(root, text="3. Advanced", command=lambda: start_game(3), bg="lightcoral").pack(pady=5)


#Reset score and question count, then start the quiz
def start_game(choice):
    global level, score, q_count
    level = choice
    score = 0
    q_count = 0
    make_question()


#Pick a random number based on difficulty (1, 2, or 4 digits)
def randomInt(diff):
    if diff == 1:
        return random.randint(1, 9)
    elif diff == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


#Randomly pick addition (+) or subtraction (-)
def decideOperation():
    if random.randint(1, 2) == 1:
        return "+"
    else:
        return "-"


#Generate the next question or show results after 10 questions
def make_question():
    global q_count, tries, n1, n2, op, right_ans

    # Stop after 10 questions
    if q_count == 10:
        displayResults(score)
        return

    q_count = q_count + 1
    tries = 1  #Reset attempts for the new question

    n1 = randomInt(level)
    n2 = randomInt(level)
    op = decideOperation()

    #Calculate the expected answer
    if op == "+":
        right_ans = n1 + n2
    else:
        right_ans = n1 - n2

    displayProblem(n1, op, n2)


#Show the math problem and input box on screen
def displayProblem(a, sign, b):
    global entry, msg_label

    #Clear previous widgets
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Question " + str(q_count) + " of 10", bg="lightblue").pack()
    tk.Label(root, text="Score: " + str(score), bg="lightblue").pack()
    tk.Label(root, text=str(a) + " " + sign + " " + str(b) + " =", font=("Arial", 16), bg="lightblue").pack(pady=15)

    #Box where the user types their answer
    entry = tk.Entry(root)
    entry.pack(pady=5)

    tk.Button(root, text="Submit", command=check_guess, bg="lightpink").pack(pady=10)

    # Label for feedback messages
    msg_label = tk.Label(root, text="", bg="lightblue")
    msg_label.pack()


#Return True if the user's guess matches the right answer
def isCorrect(guess, answer):
    if guess == answer:
        return True
    else:
        return False

#Check the submitted answer and update score or attempts
def check_guess():
    global score, tries

    text = entry.get()

    # Make sure the input is a valid integer (including negative numbers)
    if text == "" or not text.lstrip("-").isdigit():
        msg_label.config(text="Please enter a whole number.")
        return

    guess = int(text)

    if isCorrect(guess, right_ans):
        # Award 10 points on first try, 5 points on second try
        if tries == 1:
            score = score + 10
            messagebox.showinfo("Result", "Correct! +10 points")
        else:
            score = score + 5
            messagebox.showinfo("Result", "Correct! +5 points")
        make_question()
    else:
        # Give one more chance if this was the first attempt
        if tries == 1:
            tries = 2
            entry.delete(0, tk.END)
            msg_label.config(text="Wrong, try one more time.")
        else:
            messagebox.showinfo("Result", "Wrong again. Answer was " + str(right_ans))
            make_question()


#Show final score, grade rank, and replay/exit buttons
def displayResults(final_score):
    for w in root.winfo_children():
        w.destroy()

    #Determine letter grade from score out of 100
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

    tk.Button(root, text="Play Again", command=displayMenu, bg="lightgreen").pack(pady=10)
    tk.Button(root, text="Quit", command=root.quit).pack(pady=5)


#Start the program at the difficulty menu
displayMenu()
root.mainloop()