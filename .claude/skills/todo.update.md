# todo.update

## Description
Update the status, description, or other properties of an existing todo item by its ID.

## Parameters
- `todo_id` (integer, required): The unique identifier of the todo item to update
- `field` (string, required): The field to update ('status', 'description', etc.)
- `value` (string, required): The new value for the specified field

## Usage
```
/todo.update <todo_id> <field> <value>
/todo.update <todo_id> status <new_status>
/todo.update <todo_id> description <new_description>
```

## Examples
```
/todo.update 1 status completed
/todo.update 2 status in_progress
/todo.update 3 description Buy organic groceries
/todo.update 4 priority high
```

## Return Value
- Success: Returns the updated todo item with all properties
- Error: Returns an error message if the operation fails

## Implementation Details
1. Validate that the todo_id exists in the current todo list
2. Validate the field being updated is a valid field
3. Update the specified field with the new value
4. Update the last modified timestamp
5. Save changes to persistent storage
6. Return the updated todo object

## Valid Status Values
- `pending`: Task has not been started
- `in_progress`: Task is currently being worked on
- `completed`: Task has been completed

## Validation
- Ensure todo_id exists in the list
- Validate that the status value is one of the allowed values
- Ensure the field name is valid for updating
- Handle storage persistence appropriately

## Error Handling
- Return error if todo_id does not exist
- Return error if invalid status value is provided
- Return error if storage operation fails
- Return error if invalid field name is provided