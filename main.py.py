
import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

FILE_NAME = "tasks.json"

# ---------- DATA ----------
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

def get_next_id():
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1


# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("Task Management App")
root.geometry("1050x650")
root.minsize(850, 550)

root.configure(bg="#f1f5f9")

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    font=("Arial", 10),
    rowheight=30,
    background="white",
    fieldbackground="white"
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold")
)

style.configure("TButton", font=("Arial", 10))
style.configure("TLabel", font=("Arial", 10))


# ---------- TITLE ----------
title = tk.Label(
    root,
    text="TASK MANAGEMENT APP",
    font=("Arial", 22, "bold"),
    bg="#f1f5f9",
    fg="#1e293b"
)
title.pack(pady=15)


# ---------- FORM ----------
form = tk.Frame(root, bg="#f1f5f9")
form.pack(fill="x", padx=20)

tk.Label(form, text="Task Name:", bg="#f1f5f9").grid(
    row=0, column=0, padx=5, pady=5
)

name_entry = tk.Entry(form, width=25, font=("Arial", 11))
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(form, text="Category:", bg="#f1f5f9").grid(
    row=0, column=2, padx=5, pady=5
)

category_entry = tk.Entry(form, width=18, font=("Arial", 11))
category_entry.grid(row=0, column=3, padx=5, pady=5)

tk.Label(form, text="Priority:", bg="#f1f5f9").grid(
    row=1, column=0, padx=5, pady=5
)

priority_var = tk.StringVar(value="Medium")

priority_combo = ttk.Combobox(
    form,
    textvariable=priority_var,
    values=["High", "Medium", "Low"],
    state="readonly",
    width=22
)
priority_combo.grid(row=1, column=1, padx=5, pady=5)

tk.Label(form, text="Due Date:", bg="#f1f5f9").grid(
    row=1, column=2, padx=5, pady=5
)

date_entry = tk.Entry(form, width=18, font=("Arial", 11))
date_entry.grid(row=1, column=3, padx=5, pady=5)

tk.Label(
    form,
    text="Date format: YYYY-MM-DD (optional)",
    font=("Arial", 8),
    bg="#f1f5f9",
    fg="gray"
).grid(row=2, column=3, sticky="w", padx=5)


# ---------- SEARCH AND FILTER ----------
control_frame = tk.Frame(root, bg="#f1f5f9")
control_frame.pack(fill="x", padx=20, pady=10)

tk.Label(control_frame, text="Search:", bg="#f1f5f9").pack(side="left")

search_entry = tk.Entry(control_frame, width=25)
search_entry.pack(side="left", padx=5)

filter_var = tk.StringVar(value="All")

filter_combo = ttk.Combobox(
    control_frame,
    textvariable=filter_var,
    values=["All", "Pending", "Completed"],
    state="readonly",
    width=12
)
filter_combo.pack(side="left", padx=10)

sort_var = tk.StringVar(value="Default")

sort_combo = ttk.Combobox(
    control_frame,
    textvariable=sort_var,
    values=["Default", "Priority", "Due Date"],
    state="readonly",
    width=12
)
sort_combo.pack(side="left", padx=5)


# ---------- TASK TABLE ----------
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = ("ID", "Task", "Category", "Priority", "Status", "Due Date")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    selectmode="browse"
)

for col in columns:
    tree.heading(col, text=col)

tree.column("ID", width=50, anchor="center")
tree.column("Task", width=250)
tree.column("Category", width=150)
tree.column("Priority", width=100, anchor="center")
tree.column("Status", width=120, anchor="center")
tree.column("Due Date", width=120, anchor="center")

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


# ---------- DISPLAY TASKS ----------
def display_tasks():
    for item in tree.get_children():
        tree.delete(item)

    filtered = tasks.copy()

    search = search_entry.get().lower()

    if search:
        filtered = [
            t for t in filtered
            if search in t["name"].lower()
            or search in t["category"].lower()
        ]

    current_filter = filter_var.get()

    if current_filter == "Pending":
        filtered = [
            t for t in filtered
            if t["status"] == "Pending"
        ]

    elif current_filter == "Completed":
        filtered = [
            t for t in filtered
            if t["status"] == "Completed"
        ]

    current_sort = sort_var.get()

    if current_sort == "Priority":
        order = {"High": 1, "Medium": 2, "Low": 3}
        filtered.sort(
            key=lambda t: order.get(t["priority"], 4)
        )

    elif current_sort == "Due Date":
        filtered.sort(
            key=lambda t: t["due_date"] or "9999-12-31"
        )

    for t in filtered:
        tree.insert(
            "",
            "end",
            values=(
                t["id"],
                t["name"],
                t["category"],
                t["priority"],
                t["status"],
                t["due_date"] or "None"
            )
        )

    count_label.config(
        text=f"Total Tasks: {len(tasks)} | Displayed: {len(filtered)}"
    )


# ---------- CLEAR FORM ----------
def clear_form():
    name_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    priority_var.set("Medium")
    tree.selection_remove(tree.selection())


# ---------- ADD TASK ----------
def add_task():
    name = name_entry.get().strip()
    category = category_entry.get().strip()
    priority = priority_var.get()
    date = date_entry.get().strip()

    if not name:
        messagebox.showwarning("Warning", "Enter a task name.")
        return

    if not category:
        category = "General"

    if date:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Use YYYY-MM-DD format."
            )
            return

    new_task = {
        "id": get_next_id(),
        "name": name,
        "category": category,
        "priority": priority,
        "status": "Pending",
        "due_date": date
    }

    tasks.append(new_task)
    save_tasks()
    display_tasks()
    clear_form()

    messagebox.showinfo("Success", "Task added successfully!")


# ---------- SELECT TASK ----------
def get_selected_task():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Select a task from the table first."
        )
        return None

    task_id = int(tree.item(selected[0], "values")[0])

    return next(
        (t for t in tasks if t["id"] == task_id),
        None
    )


# ---------- LOAD SELECTED TASK INTO FORM ----------
def select_task(event=None):
    task = get_selected_task()

    if task is None:
        return

    name_entry.delete(0, tk.END)
    name_entry.insert(0, task["name"])

    category_entry.delete(0, tk.END)
    category_entry.insert(0, task["category"])

    priority_var.set(task["priority"])

    date_entry.delete(0, tk.END)
    date_entry.insert(0, task["due_date"])


tree.bind("<<TreeviewSelect>>", select_task)


# ---------- UPDATE TASK ----------
def update_task():
    task = get_selected_task()

    if task is None:
        return

    name = name_entry.get().strip()
    category = category_entry.get().strip()
    priority = priority_var.get()
    date = date_entry.get().strip()

    if not name:
        messagebox.showwarning("Warning", "Task name is required.")
        return

    if not category:
        category = "General"

    if date:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Use YYYY-MM-DD format."
            )
            return

    task["name"] = name
    task["category"] = category
    task["priority"] = priority
    task["due_date"] = date

    save_tasks()
    display_tasks()
    clear_form()

    messagebox.showinfo("Success", "Task updated successfully!")


# ---------- DELETE TASK ----------
def delete_task():
    task = get_selected_task()

    if task is None:
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Delete '{task['name']}'?"
    )

    if confirm:
        tasks.remove(task)
        save_tasks()
        display_tasks()
        clear_form()


# ---------- COMPLETE / PENDING ----------
def toggle_status():
    task = get_selected_task()

    if task is None:
        return

    if task["status"] == "Pending":
        task["status"] = "Completed"
    else:
        task["status"] = "Pending"

    save_tasks()
    display_tasks()
    clear_form()


# ---------- BUTTONS ----------
button_frame = tk.Frame(root, bg="#f1f5f9")
button_frame.pack(pady=10)

ttk.Button(
    button_frame,
    text="Add Task",
    command=add_task
).grid(row=0, column=0, padx=5)

ttk.Button(
    button_frame,
    text="Update Task",
    command=update_task
).grid(row=0, column=1, padx=5)

ttk.Button(
    button_frame,
    text="Delete Task",
    command=delete_task
).grid(row=0, column=2, padx=5)

ttk.Button(
    button_frame,
    text="Complete / Pending",
    command=toggle_status
).grid(row=0, column=3, padx=5)

ttk.Button(
    button_frame,
    text="Clear Form",
    command=clear_form
).grid(row=0, column=4, padx=5)


# ---------- LIVE SEARCH ----------
search_entry.bind("<KeyRelease>", lambda event: display_tasks())
filter_combo.bind("<<ComboboxSelected>>", lambda event: display_tasks())
sort_combo.bind("<<ComboboxSelected>>", lambda event: display_tasks())


# ---------- COUNTER ----------
count_label = tk.Label(
    root,
    text="Total Tasks: 0",
    font=("Arial", 10, "bold"),
    bg="#f1f5f9",
    fg="#334155"
)
count_label.pack(pady=5)


# ---------- START APP ----------
display_tasks()

root.mainloop()
