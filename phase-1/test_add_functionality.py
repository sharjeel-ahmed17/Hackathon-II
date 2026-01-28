#!/usr/bin/env python3
"""
Test script to verify User Story 1 functionality (Add Todo).
"""

from src.services.todo_service import TodoService

def test_add_functionality():
    print("Testing User Story 1: Add New Todo")

    # Create a service instance
    service = TodoService()

    # Test 1: Add a todo with title and description
    print("\nTest 1: Adding a todo with title and description")
    try:
        todo_id = service.add_todo("Buy groceries", "Need to buy milk and bread")
        print(f"SUCCESS: Successfully added todo with ID: {todo_id}")

        # Verify the todo was added
        todo = service.get_todo(todo_id)
        if todo:
            print(f"  Todo details - ID: {todo.id}, Title: '{todo.title}', Description: '{todo.description}', Completed: {todo.completed}")
        else:
            print("ERROR: Failed to retrieve the added todo")
    except Exception as e:
        print(f"ERROR: Error adding todo: {e}")

    # Test 2: Add a todo with only title
    print("\nTest 2: Adding a todo with only title")
    try:
        todo_id2 = service.add_todo("Walk the dog")
        print(f"SUCCESS: Successfully added todo with ID: {todo_id2}")

        # Verify the todo was added with default values
        todo2 = service.get_todo(todo_id2)
        if todo2:
            print(f"  Todo details - ID: {todo2.id}, Title: '{todo2.title}', Description: '{todo2.description}', Completed: {todo2.completed}")
        else:
            print("ERROR: Failed to retrieve the added todo")
    except Exception as e:
        print(f"ERROR: Error adding todo: {e}")

    # Test 3: Try to add a todo with empty title (should fail)
    print("\nTest 3: Trying to add a todo with empty title (should fail)")
    try:
        todo_id3 = service.add_todo("")
        print(f"ERROR: Unexpectedly succeeded in adding todo with empty title: {todo_id3}")
    except ValueError as e:
        print(f"SUCCESS: Correctly rejected empty title: {e}")
    except Exception as e:
        print(f"ERROR: Unexpected error: {e}")

    # Test 4: Try to add a todo with whitespace-only title (should fail)
    print("\nTest 4: Trying to add a todo with whitespace-only title (should fail)")
    try:
        todo_id4 = service.add_todo("   ")
        print(f"ERROR: Unexpectedly succeeded in adding todo with whitespace title: {todo_id4}")
    except ValueError as e:
        print(f"SUCCESS: Correctly rejected whitespace-only title: {e}")
    except Exception as e:
        print(f"ERROR: Unexpected error: {e}")

    # Show all todos
    print("\nAll todos in the system:")
    all_todos = service.get_all_todos()
    for todo in all_todos:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"  [{todo.id}] {todo.title} - {status}")
        if todo.description:
            print(f"      Description: {todo.description}")

if __name__ == "__main__":
    test_add_functionality()