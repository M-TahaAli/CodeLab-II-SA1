import tkinter as tk
import random

#Create the main application window
root = tk.Tk()
root.title("Alexa tell me a Joke")
root.geometry("460x280")
root.configure(bg="lightpink")

#Lists and variables to hold jokes and current punchline
jokes = []
current_punchline = ""

#Reads jokes from randomjokes.txt and split each line at "?"
file = open("randomjokes.txt", "r", encoding="utf-8")
for line in file:
    line = line.strip()
    if "?" in line:
        parts = line.split("?", 1)
        setup = parts[0] + "?"
        punchline = parts[1].strip()
        jokes.append((setup, punchline))
file.close()

#Pick a random joke, show the setup, and hide the punchline
def tell_joke():
    global current_punchline

    if len(jokes) == 0:
        setup_label.config(text="No jokes found in randomJokes.txt.")
        punchline_label.config(text="")
        return

    setup, punchline = random.choice(jokes)
    current_punchline = punchline

    setup_label.config(text=setup)
    punchline_label.config(text="")


#Display the saved punchline below the setup
def show_punchline():
    if current_punchline != "":
        punchline_label.config(text=current_punchline)


#Labels for displaying the joke setup and punchline
setup_label = tk.Label(root, text="Press a button to get a joke.", font=("Arial", 12), wraplength=400)
setup_label.pack(pady=15)

punchline_label = tk.Label(root, text="", font=("Arial", 12, "bold"), wraplength=400)
punchline_label.pack(pady=5)

#Buttons required by the exercise
tk.Button(root, text="Alexa tell me a Joke", width=22, command=tell_joke, bg="lightblue").pack(pady=4)
tk.Button(root, text="Show Punchline", width=22, command=show_punchline, bg="lightyellow").pack(pady=4)
tk.Button(root, text="Next Joke", width=22, command=tell_joke, bg="lightgreen").pack(pady=4)
tk.Button(root, text="Quit", width=22, command=root.quit, bg="lightcoral").pack(pady=4)

#Run the Tkinter event loop
root.mainloop()