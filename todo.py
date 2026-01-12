import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime

app = tk.Tk()
app.title("FocusList Pro")
app.geometry("800x600")
app.configure(bg="#0F172A")

# Colors
BG = "#0F172A"
CARD = "#111827"
ACCENT = "#6366F1"
SUCCESS = "#22C55E"
DANGER = "#EF4444"
WARNING = "#F59E0B"
TEXT = "#E5E7EB"

# Data
tasks = []
completed_tasks = []

# ---------- Functions ----------
def refresh():
    for row in tree.get_children():
        tree.delete(row)
    completed_list.delete(0, tk.END)

    for t in tasks:
        tree.insert("", tk.END, values=t)

    for c in completed_tasks:
        completed_list.insert(tk.END, "✔  " + c)

def add_task():
    task = entry.get().strip()
    if not task:
        messagebox.showwarning("Empty", "Task cannot be empty")
        return

    now = datetime.now()
    time = now.strftime("%I:%M %p")
    date = now.strftime("%d-%m-%Y")

    tasks.append((task, time, date))
    entry.delete(0, tk.END)
    refresh()

def complete_task():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select", "Select a task")
        return

    item = selected[0]
    task, time, date = tree.item(item, "values")
    tasks.remove((task, time, date))
    completed_tasks.append(f"{task}  |  {time}  |  {date}")
    refresh()

def delete_task():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select", "Select a task")
        return

    item = selected[0]
    values = tree.item(item, "values")
    tasks.remove(values)
    refresh()

def edit_task():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select", "Select a task")
        return

    item = selected[0]
    old_task, time, date = tree.item(item, "values")
    new_task = simpledialog.askstring("Edit Task", "Edit:", initialvalue=old_task)

    if new_task:
        tasks.remove((old_task, time, date))
        tasks.append((new_task, time, date))
        refresh()

# ---------- UI ----------
card = tk.Frame(app, bg=CARD)
card.pack(padx=20, pady=20, fill="both", expand=True)

tk.Label(card, text="FocusList Pro", bg=CARD, fg=TEXT,
         font=("Segoe UI", 24, "bold")).pack(pady=10)

entry = tk.Entry(card, font=("Segoe UI", 12), bg="#1F2933", fg=TEXT, insertbackground=TEXT)
entry.pack(fill="x", padx=20, pady=10, ipady=8)

tk.Button(card, text="Add Task", bg=ACCENT, fg="white",
          font=("Segoe UI", 11, "bold"), command=add_task).pack(pady=5)

# ----- Premium Table -----
style = ttk.Style()
style.theme_use("default")
style.configure("Treeview",
                background="#1F2933",
                foreground="white",
                fieldbackground="#1F2933",
                rowheight=30,
                font=("Segoe UI", 11))
style.configure("Treeview.Heading",
                background="#6366F1",
                foreground="white",
                font=("Segoe UI", 11, "bold"))

columns = ("Task", "Time", "Date")
tree = ttk.Treeview(card, columns=columns, show="headings", height=8)

tree.heading("Task", text="Task")
tree.heading("Time", text="Time")
tree.heading("Date", text="Date")

tree.column("Task", width=350)
tree.column("Time", width=150, anchor="center")
tree.column("Date", width=150, anchor="center")

tree.pack(padx=20, pady=15, fill="x")

btns = tk.Frame(card, bg=CARD)
btns.pack(pady=10)

tk.Button(btns, text="✔ Complete", bg=SUCCESS, fg="white",
          font=("Segoe UI", 10, "bold"), command=complete_task).grid(row=0, column=0, padx=5)

tk.Button(btns, text="✏ Edit", bg=WARNING, fg="white",
          font=("Segoe UI", 10, "bold"), command=edit_task).grid(row=0, column=1, padx=5)

tk.Button(btns, text="🗑 Delete", bg=DANGER, fg="white",
          font=("Segoe UI", 10, "bold"), command=delete_task).grid(row=0, column=2, padx=5)

# ----- Completed -----
tk.Label(card, text="Completed Tasks", bg=CARD, fg=TEXT,
         font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=20, pady=(20, 5))

completed_list = tk.Listbox(card, bg="#052E16", fg="#BBF7D0",
                            font=("Segoe UI", 11), height=6)
completed_list.pack(fill="x", padx=20)

app.mainloop()
