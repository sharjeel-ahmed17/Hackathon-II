import sys
import os
# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.models.todo import Todo
import uuid


class TodoService:
    """
    Service class responsible for managing todos in memory.
    Handles storing todos, managing IDs, performing CRUD operations, and handling invalid IDs gracefully.
    """

    def __init__(self):
        """
        Initialize the TodoService with an empty collection and ID counter.
        """
        self.todos = {}
        self.next_id = 1

    def add_todo(self, title, description=""):
        """
        Creates a new todo with unique ID and default incomplete status.

        Args:
            title (str): Required title for the new todo
            description (str, optional): Optional description for the new todo. Defaults to "".

        Returns:
            int: ID of the newly created todo

        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or None")

        # Create a new todo with the next available ID
        todo_id = self.next_id
        new_todo = Todo(id=todo_id, title=title.strip(), description=description, completed=False)

        # Add the new todo to the collection
        self.todos[todo_id] = new_todo

        # Increment the ID counter for the next todo
        self.next_id += 1

        return todo_id

    def get_all_todos(self):
        """
        Retrieves all todos in the system.

        Returns:
            list: List of all Todo objects
        """
        return list(self.todos.values())

    def get_todo(self, todo_id):
        """
        Retrieves a specific todo by ID.

        Args:
            todo_id (int): ID of the todo to retrieve

        Returns:
            Todo or None: Todo object if found, None if not found
        """
        return self.todos.get(todo_id)

    def update_todo(self, todo_id, title=None, description=None):
        """
        Updates an existing todo's title and/or description by ID.

        Args:
            todo_id (int): ID of the todo to update
            title (str, optional): New title if provided. Defaults to None.
            description (str, optional): New description if provided. Defaults to None.

        Returns:
            bool: True if update successful, False if todo not found
        """
        if todo_id not in self.todos:
            return False

        todo = self.todos[todo_id]

        # Update title if provided
        if title is not None:
            todo.title = title

        # Update description if provided
        if description is not None:
            todo.description = description

        return True

    def delete_todo(self, todo_id):
        """
        Removes a todo from the system by ID.

        Args:
            todo_id (int): ID of the todo to delete

        Returns:
            bool: True if deletion successful, False if todo not found
        """
        if todo_id in self.todos:
            del self.todos[todo_id]
            return True
        return False

    def toggle_completion(self, todo_id):
        """
        Toggles the completion status of a todo by ID.

        Args:
            todo_id (int): ID of the todo to toggle

        Returns:
            bool: True if toggle successful, False if todo not found
        """
        if todo_id in self.todos:
            self.todos[todo_id].completed = not self.todos[todo_id].completed
            return True
        return False

    def get_next_id(self):
        """
        Gets the next available ID for a new todo.

        Returns:
            int: Next available ID
        """
        return self.next_id