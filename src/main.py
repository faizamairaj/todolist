"""
Console-based todo list application with advanced features.
"""
from datetime import datetime
import sys
from todo_manager import TodoManager
from task import Task, Status, Priority


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("/todo list application 🈸")
    print("="*50)
    print("1. Add Task ➕ ")
    print("2. View All Tasks 📋 ")
    print("3. View Tasks by Status 📂")
    print("4. View Overdue Tasks ⏰")
    print("5. Update Task ✏️")
    print("6. Mark Task Complete ✅")
    print("7. Mark Task In Progress 🔄")
    print("8. Delete Task ❌")
    print("9. Exit ")
    print("="*50)


def get_task_input():
    """Get task details from user input."""
    title = input("Enter task title:😊 ").strip()
    if not title:
        print("Error: Task title cannot be empty.😒")
        return None, None, None

    description = input("Enter task description (optional): 📖").strip()

    print("\nSelect priority:")
    print("1. Low 📪")
    print("2. Medium (default) 📬")
    print("3. High 📫")
    priority_choice = input("Enter priority (1-3, default 2): ").strip()

    priority = Priority.MEDIUM  # default
    if priority_choice == "1":
        priority = Priority.LOW
    elif priority_choice == "3":
        priority = Priority.HIGH

    due_date_str = input("Enter due date (YYYY-MM-DD, optional): ").strip()
    due_date = None
    if due_date_str:
        try:
            due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Using no due date.")

    return title, description, priority, due_date


def view_tasks_by_status(todo_manager: TodoManager):
    """View tasks filtered by status."""
    print("\nSelect status to filter by:")
    print("1. Pending 😒")
    print("2. In Progress 🔄")
    print("3. Completed ✅")

    status_choice = input("Enter choice (1-3): ").strip()

    if status_choice == "1":
        status = Status.PENDING
    elif status_choice == "2":
        status = Status.IN_PROGRESS
    elif status_choice == "3":
        status = Status.COMPLETED
    else:
        print("Invalid choice.")
        return

    tasks = todo_manager.get_tasks_by_status(status)
    display_tasks(tasks, f"Tasks with status: {status.value}")


def display_tasks(tasks, title="Tasks"):
    """Display a list of tasks."""
    print(f"\n{title}")
    print("-" * 50)

    if not tasks:
        print("No tasks found.😊")
        return

    # Sort tasks by priority (high first) and due date
    sorted_tasks = sorted(tasks, key=lambda t: (
        {'high': 0, 'medium': 1, 'low': 2}[t.priority.value],
        t.due_date if t.due_date else datetime.max
    ))

    for task in sorted_tasks:
        status_indicator = ""
        if task.is_overdue():
            status_indicator = " ⚠️ OVERDUE"
        elif task.is_due_soon(1):
            status_indicator = " ⚠️ DUE SOON"

        print(f"{task}{status_indicator}")
        if task.description:
            print(f"   Description: {task.description}")
        print()


def main():
    """Main application loop."""
    print("Welcome to the Advanced Todo List Application! 📝")
    print("This application supports due dates, priorities, and persistent storage. 💾")

    todo_manager = TodoManager()

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-9): 😊 ").strip()

        if choice == "1":
            # Add Task
            result = get_task_input()
            if result:
                title, description, priority, due_date = result
                try:
                    task = todo_manager.add_task(title, description, priority, due_date)
                    print(f"Task added successfully with ID: {task.id}")
                except ValueError as e:
                    print(f"Error adding task: {e}")

        elif choice == "2":
            # View All Tasks
            tasks = todo_manager.get_all_tasks()
            display_tasks(tasks, "All Tasks")

        elif choice == "3":
            # View Tasks by Status
            view_tasks_by_status(todo_manager)

        elif choice == "4":
            # View Overdue Tasks
            overdue_tasks = todo_manager.get_overdue_tasks()
            display_tasks(overdue_tasks, "Overdue Tasks")

        elif choice == "5":
            # Update Task
            try:
                task_id = int(input("Enter task ID to update: 👇"))
                task = todo_manager.get_task(task_id)
                if not task:
                    print("Task not found. 😒")
                    continue

                print(f"Current task: {task}")
                if task.description:
                    print(f"Description: {task.description}")

                title = input(f"Enter new title (current: '{task.title}', press Enter to keep): ").strip()
                if title == "":
                    title = None

                description = input(f"Enter new description (current: '{task.description}', press Enter to keep): ").strip()
                if description == "":
                    description = None

                print("\nSelect new priority (current: {}):".format(task.priority.value))
                print("1. Low 📪")
                print("2. Medium 📬")
                print("3. High 📫")
                print("4. Keep current (press Enter)")
                priority_choice = input("Enter choice (1-4): ").strip()

                priority = None
                if priority_choice == "1":
                    priority = Priority.LOW
                elif priority_choice == "2":
                    priority = Priority.MEDIUM
                elif priority_choice == "3":
                    priority = Priority.HIGH
                elif priority_choice == "4" or priority_choice == "":
                    priority = None
                else:
                    priority = None

                due_date_str = input(f"Enter new due date (YYYY-MM-DD, current: {task.due_date.strftime('%Y-%m-%d') if task.due_date else 'None'}, press Enter to keep): ").strip()
                due_date = None
                if due_date_str == "":
                    due_date = None
                else:
                    try:
                        due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
                    except ValueError:
                        print("Invalid date format.")
                        continue

                updated_task = todo_manager.update_task(
                    task_id, title=title, description=description,
                    priority=priority, due_date=due_date
                )
                if updated_task:
                    print("Task updated successfully. 🎉")
                else:
                    print("Failed to update task. 😥")

            except ValueError:
                print("Invalid task ID. Please enter a number. 😒")

        elif choice == "6":
            # Mark Task Complete
            try:
                task_id = int(input("Enter task ID to mark complete: 👇"))
                if todo_manager.mark_complete(task_id):
                    print("Task marked as complete.")
                else:
                    print("Task not found. 😒")
            except ValueError:
                print("Invalid task ID. Please enter a number. 😒")

        elif choice == "7":
            # Mark Task In Progress
            try:
                task_id = int(input("Enter task ID to mark in progress: 👇"))
                if todo_manager.mark_in_progress(task_id):
                    print("Task marked as in progress.")
                else:
                    print("Task not found.😒")
            except ValueError:
                print("Invalid task ID. Please enter a number.😒")

        elif choice == "8":
            # Delete Task
            try:
                task_id = int(input("Enter task ID to delete: "))
                if todo_manager.delete_task(task_id):
                    print("Task deleted successfully. 🗑️")
                else:
                    print("Task not found. 😒")
            except ValueError:
                print("Invalid task ID. Please enter a number.😊")

        elif choice == "9":
            # Exit
            print("Thank you for using the Todo List Application! Goodbye! 👋")
            sys.exit(0)

        else:
            print("Invalid choice. Please enter a number between 1 and 9.😊 ")

        input("\nPress Enter to continue... 🚀")


if __name__ == "__main__":
    main()