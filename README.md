# taskflow-python-task-manager
Desktop task management app built with Python and Tkinter, featuring add/edit/delete, search, filter, sort, and JSON storage.
# TaskFlow: Python Task Manager

A simple and user-friendly desktop application to manage daily tasks, built with Python and Tkinter. Tasks are saved automatically in a local JSON file, so your data is still there the next time you open the app.

## Features

- Add, update, and delete tasks
- Mark tasks as **Completed** or Pending
- Set task **priority** (High / Medium / Low) and category
- Optional **due date** with YYYY-MM-DD validation
- **Live search** by task name or category
- **Filter** tasks by status (All / Pending / Completed)
- **Sort** tasks by priority or due date
- Task counter showing total and displayed tasks
- Automatic data saving using JSON

## Screenshot

![TaskFlow Screenshot](Task-management.png)

## Tech Stack

- Python 3
- Tkinter / ttk (GUI)
- JSON (data storage)

## Installation and Usage

1. Make sure Python 3.8 or higher is installed.
2. Clone the repository:
   
   git clone https://github.com/sujal-kothale-codes/taskflow-python-task-manager.git
   cd taskflow-python-task-manager
   
3. Run the app (no extra libraries needed, Tkinter comes with Python):
   bash
   python main.py
   

## How to Use

1. Enter the task name, category, priority, and an optional due date.
2. Click **Add Task**.
3. Select a task from the table to edit it, then click **Update Task**.
4. Use **Complete / Pending** to change its status.
5. Use the search box, filter, and sort options to find tasks quickly.

## Project Structure


taskflow-python-task-manager/
├── main.py          # Application code
├── tasks.json       # Auto-generated task storage
├── screenshot.png   # App preview
└── README.md


## Future Improvements

- Switch storage from JSON to SQLite
- Overdue task highlighting and reminders
- Export tasks to CSV
- Dark mode
- Web version using Flask

## Author

Sujal Kothale
GitHub: [@Sujal-Kothale-Codes](https://github.com/Sujal-Kothale-Codes)
