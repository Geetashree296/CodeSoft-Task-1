import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import os

FILE_NAME = "tasks.txt"

# ---------------- Window ----------------
root = tk.Tk()
root.title("📝 To-Do List")
root.geometry("650x650")
root.configure(bg="#EAF4FC")
root.resizable(False, False)

tasks = []

# ---------------- Functions ----------------
def update_time():
    now = datetime.now().strftime("%d %b %Y | %I:%M:%S %p")
    time_label.config(text=now)
    root.after(1000, update_time)

def save_tasks():
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for task in file.readlines():
                task = task.strip()
                tasks.append(task)
                listbox.insert(tk.END, task)
        update_count()

def update_count():
    count_label.config(text=f"Total Tasks : {len(tasks)}")

def add_task():
    task = entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Enter a task.")
        return

    tasks.append(task)
    listbox.insert(tk.END, task)
    entry.delete(0, tk.END)
    save_tasks()
    update_count()

def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
        tasks.pop(index)
        save_tasks()
        update_count()
    except:
        messagebox.showwarning("Warning", "Select a task.")

def update_task():
    try:
        index = listbox.curselection()[0]
        new_task = entry.get().strip()

        if new_task == "":
            messagebox.showwarning("Warning", "Enter new task.")
            return

        tasks[index] = new_task
        listbox.delete(index)
        listbox.insert(index, new_task)
        entry.delete(0, tk.END)

        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task.")

def complete_task():
    try:
        index = listbox.curselection()[0]

        if not tasks[index].startswith("✔"):
            tasks[index] = "✔ " + tasks[index]

        listbox.delete(index)
        listbox.insert(index, tasks[index])

        save_tasks()

    except:
        messagebox.showwarning("Warning", "Select a task.")

def clear_tasks():
    if messagebox.askyesno("Confirm", "Delete all tasks?"):
        tasks.clear()
        listbox.delete(0, tk.END)
        save_tasks()
        update_count()

# ---------------- Heading ----------------
title = tk.Label(
    root,
    text="📝 TO-DO LIST",
    font=("Arial", 24, "bold"),
    bg="#EAF4FC",
    fg="#1B4F72",
)

title.pack(pady=10)

time_label = tk.Label(
    root,
    font=("Arial", 12),
    bg="#EAF4FC",
    fg="gray",
)

time_label.pack()

# ---------------- Entry ----------------
entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=35,
)

entry.pack(pady=15)

# ---------------- Buttons ----------------
frame = tk.Frame(root, bg="#EAF4FC")
frame.pack()

btn_style = {
    "font": ("Arial", 11, "bold"),
    "width": 12,
    "height": 1,
}

tk.Button(frame, text="➕ Add", bg="#2ECC71", fg="white",
          command=add_task, **btn_style).grid(row=0, column=0, padx=5, pady=5)

tk.Button(frame, text="✏ Update", bg="#3498DB", fg="white",
          command=update_task, **btn_style).grid(row=0, column=1, padx=5)

tk.Button(frame, text="✔ Complete", bg="#9B59B6", fg="white",
          command=complete_task, **btn_style).grid(row=0, column=2, padx=5)

tk.Button(frame, text="❌ Delete", bg="#E74C3C", fg="white",
          command=delete_task, **btn_style).grid(row=1, column=0, padx=5, pady=5)

tk.Button(frame, text="🗑 Clear", bg="#F39C12", fg="white",
          command=clear_tasks, **btn_style).grid(row=1, column=1)

tk.Button(frame, text="🚪 Exit", bg="#34495E", fg="white",
          command=root.destroy, **btn_style).grid(row=1, column=2)

# ---------------- List ----------------
listbox = tk.Listbox(
    root,
    width=55,
    height=15,
    font=("Arial", 14),
    bg="white",
    selectbackground="#5DADE2",
)

listbox.pack(pady=20)

# ---------------- Footer ----------------
count_label = tk.Label(
    root,
    text="Total Tasks : 0",
    font=("Arial", 12, "bold"),
    bg="#EAF4FC",
)

count_label.pack()

footer = tk.Label(
    root,
    text="Python To-Do List | CodSoft Internship",
    font=("Arial", 10),
    bg="#EAF4FC",
    fg="gray",
)

footer.pack(side="bottom", pady=10)

update_time()
load_tasks()

root.mainloop()