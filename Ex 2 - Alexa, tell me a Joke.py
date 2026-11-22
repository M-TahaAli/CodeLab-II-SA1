import tkinter as tk
import random

#Create the main application window
root = tk.Tk()
root.title("Alexa tell me a Joke")
root.geometry("460x280")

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