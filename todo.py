import json
import sys
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load tasks from JSON. Start with an empty list if the file is missing or invalid."""
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
        if isinstance(tasks, list):
            return tasks
        print("Warning: tasks.json must contain a list. Starting with an empty list.")
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read tasks.json. Starting with an empty list.")
    return []


def save_tasks(tasks):
    """Save the current task list to JSON."""
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def add_task(tasks, title):
    title = title.strip()
    if not title:
        print("Error: task title cannot be blank.")
        return

    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f'Added task: "{title}"')


def list_tasks(tasks):
    if not tasks:
        print("Your to-do list is empty.")
        return

    print("\nYour to-do list:")
    for number, task in enumerate(tasks, start=1):
        status = "[x]" if task.get("done", False) else "[ ]"
        print(f"{number}. {status} {task.get('title', '(untitled)')}")


def complete_task(tasks, number_text):
    try:
        number = int(number_text)
    except (TypeError, ValueError):
        print("Error: task number must be a number.")
        return

    if number < 1 or number > len(tasks):
        print(f"Error: task number must be between 1 and {len(tasks)}.")
        return

    task = tasks[number - 1]
    if task.get("done", False):
        print(f'Task {number} is already completed: "{task["title"]}"')
        return

    task["done"] = True
    save_tasks(tasks)
    print(f'Completed task {number}: "{task["title"]}"')


def print_help():
    print("Usage:")
    print('  python todo.py add "Task title"')
    print("  python todo.py list")
    print("  python todo.py done TASK_NUMBER")


def main():
    tasks = load_tasks()

    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1].lower()

    if command == "add":
        title = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
        add_task(tasks, title)
    elif command == "list":
        list_tasks(tasks)
    elif command == "done":
        number_text = sys.argv[2] if len(sys.argv) > 2 else ""
        complete_task(tasks, number_text)
    else:
        print(f"Unknown command: {command}")
        print_help()


if __name__ == "__main__":
    main()
