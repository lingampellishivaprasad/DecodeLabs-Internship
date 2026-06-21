import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"

# FILE HANDLING

def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            return []
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# TASK FUNCTIONS

def add_task(tasks):
    print("\n=== Add New Task ===")

    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty!")
        return

    category = input("Category (Study/Work/Personal): ").strip()

    priority = input("Priority (High/Medium/Low): ").strip().capitalize()

    due_date = input("Due Date (YYYY-MM-DD): ").strip()

    task_id = len(tasks) + 1

    task = {
        "id": task_id,
        "title": title,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


def view_tasks(tasks):
    print("\n=== All Tasks ===")

    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        print("-" * 50)
        print(f"ID       : {task['id']}")
        print(f"Title    : {task['title']}")
        print(f"Category : {task['category']}")
        print(f"Priority : {task['priority']}")
        print(f"Due Date : {task['due_date']}")
        print(f"Status   : {task['status']}")


def mark_completed(tasks):
    try:
        task_id = int(input("Enter task ID to mark  completed: "))

        for task in tasks:
            if task["id"] == task_id:
                task["status"] = "Completed"
                save_tasks(tasks)
                print("Task marked as completed.")
                return

        print("Task not found.")

    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    try:
        task_id = int(input("Enter task ID to delete: "))

        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                save_tasks(tasks)
                print("Task deleted successfully.")
                return

        print("Task not found.")

    except ValueError:
        print("Please enter a valid number.")


def update_task(tasks):
    try:
        task_id = int(input("Enter task ID to update: "))

        for task in tasks:
            if task["id"] == task_id:

                print("Leave blank to keep old value.")

                new_title = input("New title: ")
                new_category = input("New category (Study/Work/Personal): ")
                new_priority = input("New priority (High/Medium/Low): ")
                new_due_date = input("New due date (YYYY-MM-DD): ")

                if new_title:
                    task["title"] = new_title

                if new_category:
                    task["category"] = new_category

                if new_priority:
                    task["priority"] = new_priority

                if new_due_date:
                    task["due_date"] = new_due_date

                save_tasks(tasks)

                print("Task updated successfully.")
                return

        print("Task not found.")

    except ValueError:
        print("Please enter a valid number.")


def search_tasks(tasks):
    keyword = input("Enter keyword to search: ").lower()

    found = False

    for task in tasks:
        if keyword in task["title"].lower():
            print("-" * 50)
            print(task)
            found = True

    if not found:
        print("No matching task found.")


def dashboard(tasks):
    total = len(tasks)

    completed = 0
    pending = 0

    for task in tasks:
        if task["status"] == "Completed":
            completed += 1
        else:
            pending += 1

    percentage = 0

    if total > 0:
        percentage = (completed / total) * 100

    print("\n=== Dashboard ===")
    print("Total Tasks      :", total)
    print("Completed Tasks  :", completed)
    print("Pending Tasks    :", pending)
    print(f"Completion Rate  : {percentage:.2f}%")

    today = datetime.today().date()

    overdue = 0

    for task in tasks:
        try:
            due = datetime.strptime(
                task["due_date"],
                "%Y-%m-%d"
            ).date()

            if due < today and task["status"] == "Pending":
                overdue += 1

        except:
            pass

    print("Overdue Tasks    :", overdue)


# -----------------------------
# MAIN MENU
# -----------------------------
def main():
    tasks = load_tasks()

    while True:

        print("\n")
        print("=" * 40)
        print("SMART TASK MANAGER(TO-DO-LIST)")
        print("=" * 40)

        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. mark Task Completed ")
        print("5. Delete Task")
        print("6. Search Task")
        print("7. Dashboard")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            update_task(tasks)

        elif choice == "4":
            mark_completed(tasks)

        elif choice == "5":
            delete_task(tasks)

        elif choice == "6":
            search_tasks(tasks)

        elif choice == "7":
            dashboard(tasks)

        elif choice == "8":
            save_tasks(tasks)
            print("Thank you for using Smart Task Manager.")
            break

        else:
            print("Invalid choice. Try again.")


main()