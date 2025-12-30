# Quickstart: Todo In-Memory Python Console App

## Setup

1. **Prerequisites**: Python 3.13+ and UV package manager
2. **Install dependencies**:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. **Run the application**:
   ```bash
   python src/main.py
   ```

## Project Structure

```
src/
├── task.py           # Task class definition
├── todo_manager.py   # TodoManager class with all business logic
└── main.py           # Console interface and menu loop
```

## Core Components

### Task Class (`src/task.py`)
- Represents individual todo items
- Properties: id, description, completed, created_at
- Methods: mark_complete(), mark_incomplete(), update_description()

### TodoManager Class (`src/todo_manager.py`)
- Manages all tasks in memory
- Methods: add_task(), get_task(), update_task(), delete_task(), get_all_tasks(), mark_task_complete()

### Main Interface (`src/main.py`)
- Console menu loop
- User input handling
- Error handling and validation

## Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/unit/test_task.py
```

## Key Features

1. **Add Task**: `add_task(description)` - Creates new task with auto-generated ID
2. **View Tasks**: `get_all_tasks()` - Shows all tasks with ID, description, and status
3. **Update Task**: `update_task(id, new_description)` - Updates task description
4. **Delete Task**: `delete_task(id)` - Removes task from memory
5. **Mark Complete**: `mark_task_complete(id)` - Updates task status to completed

## Error Handling

The application handles these common error cases:
- Invalid task IDs
- Empty task descriptions
- Non-existent tasks
- Invalid menu selections