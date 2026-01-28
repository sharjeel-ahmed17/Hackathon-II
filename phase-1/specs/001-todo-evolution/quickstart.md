# Quickstart Guide: Evolution of Todo – Phase I

## Prerequisites
- Python 3.13+ installed
- UV package manager installed

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Initialize the Python project with UV**
   ```bash
   uv init
   ```

3. **Navigate to the project directory**
   ```bash
   cd <project-root>
   ```

## Running the Application

1. **Start the todo application**
   ```bash
   python src/cli/main.py
   ```

2. **The application will display a menu with options**:
   - 1. Add Todo
   - 2. View Todos
   - 3. Update Todo
   - 4. Delete Todo
   - 5. Mark Complete/Incomplete
   - 6. Exit

3. **Follow the on-screen prompts** to interact with the todo system.

## Example Usage Flow

1. **Add a new todo**: Select option 1, enter a title, and optionally a description
2. **View todos**: Select option 2 to see all todos with their IDs and status
3. **Update a todo**: Select option 3, enter the todo ID, and provide new title/description
4. **Toggle completion**: Select option 5 and enter the todo ID to toggle status
5. **Exit**: Select option 6 to quit the application

## Notes
- All data is stored in-memory only and will be lost when the application exits
- The application handles invalid inputs gracefully without crashing
- Unique IDs are automatically generated for each todo item