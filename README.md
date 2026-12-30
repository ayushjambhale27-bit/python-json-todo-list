# JSON To-Do List

A simple command-line to-do list written in Python. Tasks are saved in `tasks.json`, so they remain available between runs.

## Requirements
- Python 3.8 or newer
- No external packages are required

## How to run
Open a terminal in this project folder.

Add a task:
```bash
python todo.py add "Complete Python assignment"
```

List tasks:
```bash
python todo.py list
```

Complete task number 1:
```bash
python todo.py done 1
```

## Notes
- Tasks are numbered from 1.
- `[ ]` means an open task; `[x]` means a completed task.
- Changes are saved to `tasks.json` after adding or completing a task.
- If `tasks.json` is missing, the program starts with an empty list. The file is created when a task is first added.
