# Evolution of Todo – Phase I

A console-based todo application implemented in Python that demonstrates clean architecture principles with separated concerns (models, services, CLI). The application provides in-memory storage with core CRUD functionality for managing todo items.

## Features

- **Add Todo**: Create new todo items with required title and optional description
- **View Todos**: Display all todos with ID, title, and completion status
- **Update Todo**: Modify existing todo's title and/or description
- **Delete Todo**: Remove todos by ID
- **Toggle Completion**: Mark todos as complete/incomplete by ID

## Architecture

The application follows clean architecture principles with clear separation of concerns:

- **Models** (`src/models/`): Data structures (Todo entity)
- **Services** (`src/services/`): Business logic (TodoService)
- **CLI** (`src/cli/`): User interface (main application)

## Installation

1. Ensure you have Python 3.13+ installed
2. Clone this repository
3. Navigate to the project directory

## Usage

Run the application:

```bash
python src/cli/main.py
```

The application will present a menu with the following options:
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete/Incomplete
6. Exit

Follow the on-screen prompts to interact with the todo system.

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo data model
├── services/
│   └── todo_service.py  # Todo business logic and management
└── cli/
    └── main.py          # CLI interface and main application loop
```

## Specifications

This implementation follows the approved specification and constitution:
- All features work as specified in the requirements
- Clean architecture with separated concerns
- In-memory storage only (data lost on exit)
- Error handling for invalid inputs
- User-friendly console interface

## Notes

- All data is stored in-memory only and will be lost when the application exits
- The application handles invalid inputs gracefully without crashing
- Unique IDs are automatically generated for each todo item
- The application validates required fields and provides clear feedback