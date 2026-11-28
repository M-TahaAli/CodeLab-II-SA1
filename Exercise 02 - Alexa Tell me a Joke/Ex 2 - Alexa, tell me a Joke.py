import tkinter as tk
import random

# Color palette and styling constants for a cleaner UI
BG_MAIN = "#FDF2F8"
CARD_BG = "#FFFFFF"
BORDER_COLOR = "#FBCFE8"
TEXT_DARK = "#1F2937"
TEXT_MUTED = "#6B7280"
BTN_JOKE = "#DBEAFE"
BTN_PUNCHLINE = "#FEF9C3"
BTN_NEXT = "#DCFCE7"
BTN_QUIT = "#FEE2E2"

# Create the main application window
root = tk.Tk()
root.title("Alexa tell me a Joke")
root.geometry("480x430")
root.configure(bg=BG_MAIN)

# Main outer container for clean margins
outer_frame = tk.Frame(root, bg=BG_MAIN, padx=20, pady=14)
outer_frame.pack(fill="both", expand=True)

# Card frame to group the header, joke display, and controls
card_frame = tk.Frame(
    outer_frame,
    bg=CARD_BG,
    highlightbackground=BORDER_COLOR,
    highlightthickness=1,
    padx=20,
    pady=12,
)
card_frame.pack(fill="both", expand=True)

# Header banner inside the card
tk.Label(
    card_frame,
    text="JOKE ASSISTANT",
    font=("Segoe UI", 14, "bold"),
    bg=CARD_BG,
    fg=TEXT_DARK,
).pack(pady=(0, 1))

tk.Label(
    card_frame,
    text="Random Jokes from File",
    font=("Segoe UI", 9, "bold"),
    bg=CARD_BG,
    fg=TEXT_MUTED,
).pack(pady=(0, 8))

# Lists and variables to hold jokes and current punchline
jokes = []
current_punchline = ""

# Reads jokes from randomjokes.txt and split each line at "?"
file = open("Exercise 02 - Alexa Tell me a Joke/randomjokes.txt", "r", encoding="utf-8")
for line in file:
    line = line.strip()
    if "?" in line:
        parts = line.split("?", 1)
        setup = parts[0] + "?"
        punchline = parts[1].strip()
        jokes.append((setup, punchline))
file.close()


# Pick a random joke, show the setup, and hide the punchline
def tell_joke():
    global current_punchline

    if len(jokes) == 0:
        setup_label.config(text="No jokes found in randomJokes.txt.", fg=TEXT_MUTED)
        punchline_label.config(text="")
        return

    setup, punchline = random.choice(jokes)
    current_punchline = punchline

    setup_label.config(text=setup, fg=TEXT_DARK)
    punchline_label.config(text="")


# Display the saved punchline below the setup
def show_punchline():
    if current_punchline != "":
        punchline_label.config(text=current_punchline, fg="#1D4ED8")


# Dedicated display area for setup and punchline
display_box = tk.Frame(card_frame, bg="#FFF7FA", padx=12, pady=8)
display_box.pack(fill="x", pady=(0, 10))

# Labels for displaying the joke setup and punchline
setup_label = tk.Label(
    display_box,
    text="Press a button to get a joke.",
    font=("Segoe UI", 11),
    bg="#FFF7FA",
    fg=TEXT_DARK,
    wraplength=390,
)
setup_label.pack(pady=(2, 4))

punchline_label = tk.Label(
    display_box,
    text="",
    font=("Segoe UI", 11, "bold"),
    bg="#FFF7FA",
    fg="#1D4ED8",
    wraplength=390,
)
punchline_label.pack(pady=(0, 2))


# Helper to keep all action buttons identical in size
def make_action_button(parent, text, command, bg_color):
    holder = tk.Frame(parent, width=210, height=34, bg=CARD_BG)
    holder.pack(pady=3)
    holder.pack_propagate(False)

    tk.Button(
        holder,
        text=text,
        font=("Segoe UI", 10, "bold"),
        bg=bg_color,
        fg=TEXT_DARK,
        activebackground=bg_color,
        activeforeground=TEXT_DARK,
        relief="groove",
        bd=1,
        cursor="hand2",
        command=command,
    ).pack(fill="both", expand=True)


# Buttons required by the exercise
make_action_button(card_frame, "Alexa tell me a Joke", tell_joke, BTN_JOKE)
make_action_button(card_frame, "Show Punchline", show_punchline, BTN_PUNCHLINE)
make_action_button(card_frame, "Next Joke", tell_joke, BTN_NEXT)
make_action_button(card_frame, "Quit", root.quit, BTN_QUIT)

# Run the Tkinter event loop
root.mainloop()