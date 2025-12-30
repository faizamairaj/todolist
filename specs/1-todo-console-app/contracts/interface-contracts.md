# API Contracts: Todo In-Memory Python Console App

## Task Management Interface

### Add Task
- **Method**: `add_task(description: str) -> int`
- **Input**: Task description (string, max 255 chars)
- **Output**: Task ID (integer) of the newly created task
- **Errors**:
  - ValueError if description is empty or exceeds 255 characters
- **Post-condition**: Task exists in the collection with completed=False

### Get Task
- **Method**: `get_task(task_id: int) -> Task`
- **Input**: Task ID (integer)
- **Output**: Task object with id, description, completed status
- **Errors**:
  - KeyError if task with given ID does not exist

### Update Task
- **Method**: `update_task(task_id: int, new_description: str) -> bool`
- **Input**: Task ID (integer), new description (string, max 255 chars)
- **Output**: Boolean indicating success
- **Errors**:
  - KeyError if task with given ID does not exist
  - ValueError if new description is empty or exceeds 255 characters

### Delete Task
- **Method**: `delete_task(task_id: int) -> bool`
- **Input**: Task ID (integer)
- **Output**: Boolean indicating success
- **Errors**:
  - KeyError if task with given ID does not exist

### Get All Tasks
- **Method**: `get_all_tasks() -> List[Task]`
- **Input**: None
- **Output**: List of all Task objects, sorted by ID
- **Errors**: None

### Mark Task Complete
- **Method**: `mark_task_complete(task_id: int, completed: bool = True) -> bool`
- **Input**: Task ID (integer), completion status (boolean, defaults to True)
- **Output**: Boolean indicating success
- **Errors**:
  - KeyError if task with given ID does not exist

## Console Interface

### Display Menu
- **Method**: `display_menu() -> None`
- **Output**: Prints formatted menu options to console

### Get User Choice
- **Method**: `get_user_choice() -> str`
- **Output**: User's menu selection as string
- **Errors**: Handles invalid input gracefully

### Display Tasks
- **Method**: `display_tasks(tasks: List[Task]) -> None`
- **Input**: List of Task objects
- **Output**: Formatted display of tasks to console in format "[ID] Description - [Completed/Incomplete]"

### Get Task Input
- **Method**: `get_task_input(prompt: str) -> str`
- **Input**: Prompt message
- **Output**: User input string
- **Errors**: Validates input length (max 255 chars)