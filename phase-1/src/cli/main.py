import sys
import os
# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService


class TodoApp:
    """
    CLI application for managing todos.
    Provides a console-based menu interface for all operations.
    """

    def __init__(self):
        """
        Initialize the TodoApp with a TodoService instance.
        """
        self.service = TodoService()
        self.running = True

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n--- Todo Application ---")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("------------------------")

    def get_user_choice(self):
        """
        Prompt the user for their menu choice and validate input.

        Returns:
            str: The user's choice
        """
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except KeyboardInterrupt:
            print("\n\nExiting application...")
            return "6"  # Return exit option

    def add_todo(self):
        """
        Handle the Add Todo functionality.
        Prompts for title and optional description.
        """
        print("\n--- Add New Todo ---")

        # Get title from user
        title = input("Enter title (required): ").strip()

        # Validate title is not empty
        if not title:
            print("Error: Title cannot be empty!")
            return

        # Get description from user (optional)
        description = input("Enter description (optional, press Enter to skip): ").strip()

        try:
            # Add the todo using the service
            todo_id = self.service.add_todo(title, description)
            print(f"Success: Todo added with ID {todo_id}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_todos(self):
        """
        Handle the View Todos functionality.
        Displays all todos with ID, title, and status.
        """
        print("\n--- All Todos ---")

        todos = self.service.get_all_todos()

        if not todos:
            print("No todos found.")
            return

        # Display each todo with ID, title, and completion status
        for todo in todos:
            status = "Completed" if todo.completed else "Incomplete"
            print(f"[{todo.id}] {todo.title} - {status}")
            if todo.description:
                print(f"    Description: {todo.description}")

    def update_todo(self):
        """
        Handle the Update Todo functionality.
        Prompts for todo ID and new values.
        """
        print("\n--- Update Todo ---")

        # Get todo ID from user
        try:
            todo_id_input = input("Enter todo ID to update: ").strip()
            if not todo_id_input:
                print("Error: Todo ID cannot be empty!")
                return

            todo_id = int(todo_id_input)
        except ValueError:
            print("Error: Please enter a valid integer ID!")
            return

        # Check if todo exists
        todo = self.service.get_todo(todo_id)
        if not todo:
            print(f"Error: Todo with ID {todo_id} not found!")
            return

        print(f"Updating Todo [{todo.id}] {todo.title}")

        # Get new title (optional, keep current if empty)
        new_title = input(f"Enter new title (leave empty to keep '{todo.title}'): ").strip()
        if not new_title:
            new_title = None  # Will indicate to keep current value in service

        # Get new description (optional, keep current if empty)
        new_description = input(f"Enter new description (leave empty to keep current): ").strip()
        if not new_description:
            new_description = None  # Will indicate to keep current value in service

        # Update the todo using the service
        success = self.service.update_todo(
            todo_id,
            title=new_title if new_title is not None else todo.title,
            description=new_description if new_description is not None else todo.description
        )

        if success:
            print("Success: Todo updated successfully!")
        else:
            print("Error: Failed to update todo.")

    def delete_todo(self):
        """
        Handle the Delete Todo functionality.
        Prompts for todo ID.
        """
        print("\n--- Delete Todo ---")

        # Get todo ID from user
        try:
            todo_id_input = input("Enter todo ID to delete: ").strip()
            if not todo_id_input:
                print("Error: Todo ID cannot be empty!")
                return

            todo_id = int(todo_id_input)
        except ValueError:
            print("Error: Please enter a valid integer ID!")
            return

        # Delete the todo using the service
        success = self.service.delete_todo(todo_id)

        if success:
            print(f"Success: Todo with ID {todo_id} deleted.")
        else:
            print(f"Error: Todo with ID {todo_id} not found!")

    def toggle_completion(self):
        """
        Handle the Toggle Completion functionality.
        Prompts for todo ID.
        """
        print("\n--- Toggle Completion Status ---")

        # Get todo ID from user
        try:
            todo_id_input = input("Enter todo ID to toggle: ").strip()
            if not todo_id_input:
                print("Error: Todo ID cannot be empty!")
                return

            todo_id = int(todo_id_input)
        except ValueError:
            print("Error: Please enter a valid integer ID!")
            return

        # Toggle completion status using the service
        success = self.service.toggle_completion(todo_id)

        if success:
            todo = self.service.get_todo(todo_id)
            status = "Completed" if todo.completed else "Incomplete"
            print(f"Success: Todo with ID {todo_id} is now {status}.")
        else:
            print(f"Error: Todo with ID {todo_id} not found!")

    def run(self):
        """
        Main application loop that continues until user chooses to exit.
        """
        print("Welcome to the Todo Application!")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_todo()
            elif choice == "2":
                self.view_todos()
            elif choice == "3":
                self.update_todo()
            elif choice == "4":
                self.delete_todo()
            elif choice == "5":
                self.toggle_completion()
            elif choice == "6":
                print("Thank you for using the Todo Application. Goodbye!")
                self.running = False
            else:
                print("Invalid choice! Please enter a number between 1-6.")


def main():
    """
    Entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()