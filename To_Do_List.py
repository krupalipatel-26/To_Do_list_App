import tkinter as tk
from tkinter import messagebox

# File to store tasks
FILE_NAME = "tasks.txt"

# Load tasks from file
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()
            for task in tasks:
                task_listbox.insert(tk.END, task.strip())
    except FileNotFoundError:
        pass

# Save tasks to file
def save_tasks():
    tasks = task_listbox.get(0, tk.END)
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Add task
def add_task():
    task = task_entry.get()

    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

# Delete task
def delete_task():
    try:
        selected_task = task_listbox.curselection()[0]
        task_listbox.delete(selected_task)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Please select a task!")

# Main window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x500")
root.resizable(False, False)

# Title
title_label = tk.Label(
    root,
    text="My To-Do List",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=10)

# Entry box
task_entry = tk.Entry(
    root,
    font=("Arial", 14)
)
task_entry.pack(padx=20, pady=10, fill=tk.X)

# Add button
add_button = tk.Button(
    root,
    text="Add Task",
    font=("Arial", 12),
    command=add_task
)
add_button.pack(pady=5)

# Task list
task_listbox = tk.Listbox(
    root,
    font=("Arial", 14),
    height=12
)
task_listbox.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# Delete button
delete_button = tk.Button(
    root,
    text="Delete Selected Task",
    font=("Arial", 12),
    command=delete_task
)
delete_button.pack(pady=10)

# Load existing tasks
load_tasks()

# Run app
root.mainloop()