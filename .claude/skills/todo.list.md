# todo.list

## Description
Display all todo items in the todo list with their status, ID, and additional metadata.

## Parameters
- None

## Usage
```
/todo.list
```

## Examples
```
/todo.list
/todo.list --status pending
/todo.list --sort date
```

## Return Value
- Success: Returns a formatted list of all todo items with ID, description, status, creation date, and completion date (if applicable)
- Error: Returns an error message if the operation fails

## Implementation Details
1. Retrieve all todo items from the active todo list
2. Format the output in a readable table or list format
3. Include ID, description, status, creation timestamp, and last updated timestamp
4. Optionally filter by status or sort by various criteria
5. Handle empty todo list case appropriately

## Output Format
```
ID  | Status      | Description              | Created
----|-------------|--------------------------|------------------
1   | pending     | Buy groceries            | 2025-12-24 10:00
2   | in_progress | Complete documentation   | 2025-12-24 09:30
3   | completed   | Schedule meeting         | 2025-12-23 14:00
```

## Error Handling
- Return appropriate message if no todos exist
- Handle storage read errors gracefully