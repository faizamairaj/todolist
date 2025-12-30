"""
TodoManager class to handle all todo list operations with persistent storage.
"""
import json
import os
from datetime import datetime
from typing import List, Optional
from task import Task, Status, Priority


class TodoManager:
    """Manages all todo list operations with persistent storage."""

    def __init__(self, storage_file: str = "todo_data.json"):
        """
        Initialize the TodoManager.

        Args:
            storage_file: Path to the file for persistent storage
        """
        self.storage_file = storage_file
        self.tasks: List[Task] = []
        self.next_id = 1
        self.load_from_file()

    def add_task(self, title: str, description: str = "", priority: Priority = Priority.MEDIUM,
                 due_date: Optional[datetime] = None) -> Task:
        """
        Add a new task to the list.

        Args:
            title: Title of the task
            description: Optional description of the task
            priority: Priority level of the task
            due_date: Optional due date for the task

        Returns:
            The newly created task
        """
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            task_id=self.next_id,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date
        )
        self.tasks.append(task)
        self.next_id += 1
        self.save_to_file()
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if the task was deleted, False if not found
        """
        original_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]

        if len(self.tasks) < original_count:
            self.save_to_file()
            return True
        return False

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                    status: Optional[Status] = None, priority: Optional[Priority] = None,
                    due_date: Optional[datetime] = None) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)
            priority: New priority (optional)
            due_date: New due date (optional)

        Returns:
            The updated task if found, None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                if title is not None:
                    if not title.strip():
                        raise ValueError("Task title cannot be empty")
                    task.title = title.strip()
                if description is not None:
                    task.description = description.strip()
                if status is not None:
                    task.status = status
                if priority is not None:
                    task.priority = priority
                if due_date is not None:
                    task.due_date = due_date

                self.save_to_file()
                return task
        return None

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            The task if found, None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all tasks
        """
        return self.tasks.copy()

    def get_tasks_by_status(self, status: Status) -> List[Task]:
        """
        Get tasks filtered by status.

        Args:
            status: Status to filter by

        Returns:
            List of tasks with the specified status
        """
        return [task for task in self.tasks if task.status == status]

    def get_tasks_by_priority(self, priority: Priority) -> List[Task]:
        """
        Get tasks filtered by priority.

        Args:
            priority: Priority to filter by

        Returns:
            List of tasks with the specified priority
        """
        return [task for task in self.tasks if task.priority == priority]

    def get_overdue_tasks(self) -> List[Task]:
        """
        Get all overdue tasks.

        Returns:
            List of overdue tasks
        """
        return [task for task in self.tasks if task.is_overdue()]

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            True if the task was found and updated, False otherwise
        """
        task = self.get_task(task_id)
        if task:
            task.status = Status.COMPLETED
            self.save_to_file()
            return True
        return False

    def mark_in_progress(self, task_id: int) -> bool:
        """
        Mark a task as in progress.

        Args:
            task_id: ID of the task to mark in progress

        Returns:
            True if the task was found and updated, False otherwise
        """
        task = self.get_task(task_id)
        if task:
            task.status = Status.IN_PROGRESS
            self.save_to_file()
            return True
        return False

    def save_to_file(self) -> None:
        """Save all tasks to the persistent storage file."""
        try:
            data = {
                'tasks': [task.to_dict() for task in self.tasks],
                'next_id': self.next_id
            }
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving to file: {e}")

    def load_from_file(self) -> None:
        """Load tasks from the persistent storage file."""
        if not os.path.exists(self.storage_file):
            return

        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self.tasks = [Task.from_dict(task_data) for task_data in data.get('tasks', [])]
            self.next_id = data.get('next_id', 1)
        except Exception as e:
            print(f"Error loading from file: {e}")
            # Initialize with empty data if there's an error
            self.tasks = []
            self.next_id = 1