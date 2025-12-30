"""
Task model: `Task`, `Status`, and `Priority` used by the app.
"""
from datetime import datetime
from typing import Optional
from enum import Enum


class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Task:
    """Represents a todo task with title, description, priority, status and due date."""

    def __init__(
        self,
        task_id: int,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        due_date: Optional[datetime] = None,
        status: Status = Status.PENDING,
        created_at: Optional[datetime] = None,
    ):
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")

        if len(title) > 255:
            raise ValueError("Task title must be 255 characters or less")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.priority = priority
        self.due_date = due_date
        self.status = status
        self.created_at = created_at or datetime.now()

    def is_overdue(self) -> bool:
        if not self.due_date:
            return False
        return datetime.now() > self.due_date and self.status != Status.COMPLETED

    def is_due_soon(self, days: int = 1) -> bool:
        if not self.due_date:
            return False
        delta = self.due_date - datetime.now()
        return 0 <= delta.total_seconds() <= days * 24 * 3600 and self.status != Status.COMPLETED

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority.value,
            "status": self.status.value,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "created_at": self.created_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        due = None
        if data.get("due_date"):
            try:
                due = datetime.fromisoformat(data["due_date"])
            except Exception:
                due = None

        created = None
        if data.get("created_at"):
            try:
                created = datetime.fromisoformat(data["created_at"])
            except Exception:
                created = None

        priority = Priority(data.get("priority", "medium"))
        status = Status(data.get("status", "pending"))

        return cls(
            task_id=int(data.get("id", 0)),
            title=data.get("title", ""),
            description=data.get("description", ""),
            priority=priority,
            due_date=due,
            status=status,
            created_at=created,
        )

    def __str__(self) -> str:
        due = self.due_date.strftime("%Y-%m-%d") if self.due_date else "No due date"
        return f"[{self.id}] {self.title} ({self.priority.value}) - {self.status.value} - Due: {due}"

    def __repr__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', priority={self.priority}, status={self.status})"