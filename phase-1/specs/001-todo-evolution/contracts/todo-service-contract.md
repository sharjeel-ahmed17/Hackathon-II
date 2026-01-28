# Todo Service API Contract

## Overview
This contract defines the interface for the Todo Service, which manages the core business logic for the todo application.

## Methods

### add_todo(title: str, description: str = "") -> int
**Purpose**: Creates a new todo item
**Parameters**:
- title: Required string for the todo title
- description: Optional string for the todo description (defaults to empty string)
**Returns**: Integer ID of the newly created todo
**Behavior**: Creates a new todo with unique ID, provided title and description, and sets completion status to False
**Error Handling**: Raises exception if title is empty or None

### get_all_todos() -> List[Todo]
**Purpose**: Retrieves all todos in the system
**Parameters**: None
**Returns**: List of all Todo objects
**Behavior**: Returns all todos currently in memory
**Error Handling**: No error conditions

### get_todo(todo_id: int) -> Optional[Todo]
**Purpose**: Retrieves a specific todo by ID
**Parameters**:
- todo_id: Integer ID of the todo to retrieve
**Returns**: Todo object if found, None if not found
**Behavior**: Looks up todo by ID in the collection
**Error Handling**: Returns None if ID does not exist

### update_todo(todo_id: int, title: str = None, description: str = None) -> bool
**Purpose**: Updates an existing todo's title and/or description
**Parameters**:
- todo_id: Integer ID of the todo to update
- title: Optional new title (if None, title remains unchanged)
- description: Optional new description (if None, description remains unchanged)
**Returns**: True if update successful, False if todo not found
**Behavior**: Updates specified fields of existing todo
**Error Handling**: Returns False if todo_id does not exist

### delete_todo(todo_id: int) -> bool
**Purpose**: Removes a todo from the system
**Parameters**:
- todo_id: Integer ID of the todo to delete
**Returns**: True if deletion successful, False if todo not found
**Behavior**: Removes todo from the collection
**Error Handling**: Returns False if todo_id does not exist

### toggle_completion(todo_id: int) -> bool
**Purpose**: Toggles the completion status of a todo
**Parameters**:
- todo_id: Integer ID of the todo to toggle
**Returns**: True if toggle successful, False if todo not found
**Behavior**: Changes completion status from True to False or False to True
**Error Handling**: Returns False if todo_id does not exist

## Data Types

### Todo Object
- id: integer (unique identifier)
- title: string (required)
- description: string (optional)
- completed: boolean (default: False)