# Data Model: Todo In-Memory Python Console App

## Task Entity

**Entity Name**: Task

**Fields**:
- `id` (int): Unique identifier for the task, auto-incremented starting from 1
- `description` (str): Task description, maximum 255 characters
- `completed` (bool): Completion status, defaults to False
- `created_at` (datetime): Timestamp when the task was created

**Validation Rules**:
- ID must be a positive integer
- Description must not be empty and must be 255 characters or less
- Description cannot contain only whitespace
- Completed status is boolean (True/False)

**State Transitions**:
- New task: `completed = False`
- Marked complete: `completed = True`
- Marked incomplete: `completed = False` (if feature implemented)

## Task Collection

**Entity Name**: Task Collection (internal to TodoManager)

**Structure**: Dictionary with integer IDs as keys and Task objects as values
- Key: Task ID (int)
- Value: Task object instance

**Operations Supported**:
- Add new task
- Retrieve task by ID
- Update task details
- Delete task by ID
- List all tasks
- Mark task as complete/incomplete

**Constraints**:
- All IDs must be unique
- Task objects must be valid according to Task validation rules
- Collection exists only in memory during application session