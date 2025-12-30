# Todo Console Application

A simple console-based todo application that allows users to manage tasks in-memory. This application provides basic todo functionality including adding, viewing, updating, deleting, and marking tasks as complete.

## Features

- Add new todo tasks
- View all todo tasks
- Mark tasks as complete/incomplete
- Update task descriptions
- Delete tasks
- Simple console interface

## Prerequisites

- Python 3.13 or higher
- UV package manager (optional, but recommended)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo-console-app
   ```

2. Set up the virtual environment:
   ```bash
   uv venv  # or python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies (if any):
   ```bash
   pip install -e .
   ```

## Usage

Run the application:
```bash
python src/main.py
```

The application will present a menu with options to manage your todo tasks. Follow the on-screen prompts to interact with the application.

## Project Structure

```
src/
├── task.py           # Task class definition
├── todo_manager.py   # TodoManager class with all business logic
└── main.py           # Console interface and menu loop
tests/
├── unit/             # Unit tests
│   ├── test_task.py
│   └── test_todo_manager.py
└── integration/      # Integration tests
    └── test_main.py
```

## Testing

Run all tests:
```bash
python -m pytest tests/
```

Run specific test file:
```bash
python -m pytest tests/unit/test_task.py
```

## Development

This project follows PEP 8 coding standards and uses a modular architecture with clear separation of concerns between data model (Task), business logic (TodoManager), and presentation (main.py).