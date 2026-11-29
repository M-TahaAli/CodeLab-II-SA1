import tkinter as tk
from tkinter import messagebox, simpledialog
import os

FILE_PATH = "Exercise 03 - Student Manager/StudentMarks.txt"
students = []

# Simple, cohesive theme colors
BG_COLOR = "#F4F6F9"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#1E293B"
PRIMARY_BTN = "#2563EB"
SECONDARY_BTN = "#475569"
DANGER_BTN = "#DC2626"

root = tk.Tk()
root.title("Student Manager")
root.geometry("740x520")
root.configure(bg=BG_COLOR)


# --- Calculation Helpers ---

def calc_coursework_total(s):
    return s["c1"] + s["c2"] + s["c3"]


def calc_overall_total(s):
    return calc_coursework_total(s) + s["exam"]


def calc_percentage(s):
    return (calc_overall_total(s) / 160.0) * 100.0


def calc_grade(pct):
    if pct >= 70:
        return "A"
    if pct >= 60:
        return "B"
    if pct >= 50:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


# --- File I/O ---

def load_students():
    global students
    students = []

    if not os.path.exists(FILE_PATH):
        messagebox.showerror("Missing File", f"Could not find {FILE_PATH}.")
        return

    with open(FILE_PATH, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    for line in lines[1:]:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) == 6:
            students.append({
                "code": int(parts[0]),
                "name": parts[1],
                "c1": int(parts[2]),
                "c2": int(parts[3]),
                "c3": int(parts[4]),
                "exam": int(parts[5]),
            })


def save_students():
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        f.write(f"{len(students)}\n")
        for s in students:
            f.write(f"{s['code']},{s['name']},{s['c1']},{s['c2']},{s['c3']},{s['exam']}\n")


# --- Display & Lookup Helpers ---

def format_student_record(s):
    cw = calc_coursework_total(s)
    pct = calc_percentage(s)
    grade = calc_grade(pct)
    return (
        f"Name: {s['name']}  |  Student No: {s['code']}\n"
        f"Coursework: {cw}/60 ({s['c1']}, {s['c2']}, {s['c3']})  |  "
        f"Exam: {s['exam']}/100  |  Overall: {pct:.1f}%  |  Grade: {grade}\n"
        + "-" * 72 + "\n"
    )


def set_output(text):
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, text)
    output_text.config(state="disabled")


def find_student(query):
    q = query.strip().lower()
    if not q:
        return None
    for s in students:
        if str(s["code"]) == q or s["name"].lower() == q or q in s["name"].lower():
            return s
    return None


def ask_valid_int(title, prompt, min_val, max_val):
    raw = simpledialog.askstring(title, prompt, parent=root)
    if raw is None:
        return None
    try:
        val = int(raw.strip())
        if min_val <= val <= max_val:
            return val
    except ValueError:
        pass
    messagebox.showerror("Invalid Input", f"Please enter a whole number from {min_val} to {max_val}.")
    return None


# --- Menu Actions (1-8) ---

def view_all_records():
    if not students:
        set_output("No student records found.")
        return

    avg_pct = sum(calc_percentage(s) for s in students) / len(students)
    header = "ALL STUDENT RECORDS\n" + "=" * 72 + "\n"
    body = "".join(format_student_record(s) for s in students)
    summary = f"\nClass Size: {len(students)} students  |  Average Percentage: {avg_pct:.2f}%\n"
    set_output(header + body + summary)


def view_individual_record():
    query = simpledialog.askstring("Individual Record", "Enter Student Number or Name:", parent=root)
    if query is None:
        return
    s = find_student(query)
    if not s:
        messagebox.showinfo("Not Found", f"No student found matching '{query}'.")
        return
    set_output("INDIVIDUAL STUDENT RECORD\n" + "=" * 72 + "\n" + format_student_record(s))


def show_highest_student():
    if not students:
        set_output("No student records found.")
        return
    top = max(students, key=calc_overall_total)
    set_output("HIGHEST OVERALL SCORE\n" + "=" * 72 + "\n" + format_student_record(top))


def show_lowest_student():
    if not students:
        set_output("No student records found.")
        return
    low = min(students, key=calc_overall_total)
    set_output("LOWEST OVERALL SCORE\n" + "=" * 72 + "\n" + format_student_record(low))


def sort_records():
    if not students:
        set_output("No student records found.")
        return

    descending = messagebox.askyesno(
        "Sort Records",
        "YES for Descending (highest to lowest %)\nNO for Ascending (lowest to highest %)",
    )
    ordered = sorted(students, key=calc_percentage, reverse=descending)
    order_name = "DESCENDING" if descending else "ASCENDING"
    set_output(
        f"SORTED RECORDS ({order_name})\n" + "=" * 72 + "\n"
        + "".join(format_student_record(s) for s in ordered)
    )


def add_student_record():
    code = ask_valid_int("Add Student", "Student Code (1000-9999):", 1000, 9999)
    if code is None:
        return
    if any(s["code"] == code for s in students):
        messagebox.showwarning("Duplicate", "That student code already exists.")
        return

    name = simpledialog.askstring("Add Student", "Student Name:", parent=root)
    if not name or not name.strip():
        messagebox.showerror("Invalid Input", "Name cannot be empty.")
        return

    c1 = ask_valid_int("Coursework 1", "Coursework 1 mark (0-20):", 0, 20)
    if c1 is None:
        return
    c2 = ask_valid_int("Coursework 2", "Coursework 2 mark (0-20):", 0, 20)
    if c2 is None:
        return
    c3 = ask_valid_int("Coursework 3", "Coursework 3 mark (0-20):", 0, 20)
    if c3 is None:
        return
    exam = ask_valid_int("Exam Mark", "Exam mark (0-100):", 0, 100)
    if exam is None:
        return

    students.append({
        "code": code,
        "name": name.strip(),
        "c1": c1,
        "c2": c2,
        "c3": c3,
        "exam": exam,
    })
    save_students()
    view_all_records()
    messagebox.showinfo("Saved", f"Added {name.strip()} and updated {FILE_PATH}.")


def delete_student_record():
    query = simpledialog.askstring("Delete Student", "Enter Student Number or Name:", parent=root)
    if query is None:
        return
    s = find_student(query)
    if not s:
        messagebox.showinfo("Not Found", f"No student found matching '{query}'.")
        return

    if messagebox.askyesno("Confirm Delete", f"Delete {s['name']} ({s['code']})?"):
        students.remove(s)
        save_students()
        view_all_records()
        messagebox.showinfo("Deleted", f"Record removed and {FILE_PATH} updated.")


def update_student_record():
    query = simpledialog.askstring("Update Student", "Enter Student Number or Name:", parent=root)
    if query is None:
        return
    s = find_student(query)
    if not s:
        messagebox.showinfo("Not Found", f"No student found matching '{query}'.")
        return

    choice = simpledialog.askstring(
        "Update Field",
        f"Editing {s['name']} ({s['code']}):\n"
        "1 = Name\n2 = Coursework 1 (0-20)\n3 = Coursework 2 (0-20)\n"
        "4 = Coursework 3 (0-20)\n5 = Exam Mark (0-100)",
        parent=root,
    )
    if choice is None:
        return

    opt = choice.strip()
    if opt == "1":
        new_name = simpledialog.askstring("New Name", "Enter new name:", parent=root)
        if not new_name or not new_name.strip():
            messagebox.showerror("Invalid Input", "Name cannot be empty.")
            return
        s["name"] = new_name.strip()
    elif opt in {"2", "3", "4"}:
        val = ask_valid_int("Update Coursework", "Enter new mark (0-20):", 0, 20)
        if val is None:
            return
        s[{"2": "c1", "3": "c2", "4": "c3"}[opt]] = val
    elif opt == "5":
        val = ask_valid_int("Update Exam", "Enter new exam mark (0-100):", 0, 100)
        if val is None:
            return
        s["exam"] = val
    else:
        messagebox.showwarning("Invalid Choice", "Enter a number from 1 to 5.")
        return

    save_students()
    set_output("UPDATED RECORD\n" + "=" * 72 + "\n" + format_student_record(s))
    messagebox.showinfo("Saved", f"Updated record in {FILE_PATH}.")


# --- GUI Layout ---

container = tk.Frame(root, bg=BG_COLOR, padx=16, pady=14)
container.pack(fill="both", expand=True)

card = tk.Frame(container, bg=CARD_COLOR, padx=16, pady=14, highlightbackground="#CBD5E1", highlightthickness=1)
card.pack(fill="both", expand=True)

tk.Label(
    card,
    text="Student Manager",
    font=("Segoe UI", 16, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR,
).pack(anchor="w")

tk.Label(
    card,
    text="Total Marks: 160 (3 x 20 Coursework + 100 Exam)",
    font=("Segoe UI", 9),
    bg=CARD_COLOR,
    fg="#64748B",
).pack(anchor="w", pady=(0, 10))

menu_grid = tk.Frame(card, bg=CARD_COLOR)
menu_grid.pack(fill="x", pady=(0, 10))

menu_buttons = [
    ("1. View All", view_all_records, PRIMARY_BTN),
    ("2. Individual Record", view_individual_record, PRIMARY_BTN),
    ("3. Highest Score", show_highest_student, PRIMARY_BTN),
    ("4. Lowest Score", show_lowest_student, PRIMARY_BTN),
    ("5. Sort Records", sort_records, SECONDARY_BTN),
    ("6. Add Student", add_student_record, SECONDARY_BTN),
    ("7. Delete Student", delete_student_record, DANGER_BTN),
    ("8. Update Student", update_student_record, SECONDARY_BTN),
]

for index, (text, cmd, color) in enumerate(menu_buttons):
    r, c = divmod(index, 4)
    holder = tk.Frame(menu_grid, height=34, bg=CARD_COLOR)
    holder.grid(row=r, column=c, padx=4, pady=4, sticky="ew")
    holder.pack_propagate(False)

    tk.Button(
        holder,
        text=text,
        font=("Segoe UI", 9, "bold"),
        bg=color,
        fg="white",
        activebackground=color,
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=cmd,
    ).pack(fill="both", expand=True)

for col in range(4):
    menu_grid.columnconfigure(col, weight=1)

text_frame = tk.Frame(card, bg="#F8FAFC", highlightbackground="#CBD5E1", highlightthickness=1)
text_frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(text_frame)
scrollbar.pack(side="right", fill="y")

output_text = tk.Text(
    text_frame,
    font=("Consolas", 10),
    bg="#F8FAFC",
    fg=TEXT_COLOR,
    wrap="none",
    yscrollcommand=scrollbar.set,
    padx=10,
    pady=8,
)
output_text.pack(fill="both", expand=True)
scrollbar.config(command=output_text.yview)

load_students()
view_all_records()
root.mainloop()