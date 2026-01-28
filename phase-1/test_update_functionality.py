#!/usr/bin/env python3
"""
Test script to verify User Story 3 functionality (Update Todo).
"""

from src.services.todo_service import TodoService

def test_update_functionality():
    print("Testing User Story 3: Update Existing Todo")

    # Create a service instance
    service = TodoService()

    # Add some todos first
    print("\nAdding some todos for testing...")
    id1 = service.add_todo("Buy groceries", "Need to buy milk and bread")
    id2 = service.add_todo("Walk the dog")

    print(f"Added todos with IDs: {id1}, {id2}")

    # Test 1: Update both title and description
    print("\nTest 1: Updating both title and description")
    success = service.update_todo(id1, "Buy weekly groceries", "Get milk, bread, eggs, and vegetables")
    if success:
        print(f"SUCCESS: Updated todo {id1}")
        updated_todo = service.get_todo(id1)
        print(f"  Updated todo: [{updated_todo.id}] {updated_todo.title}")
        print(f"  Updated description: {updated_todo.description}")
    else:
        print(f"ERROR: Failed to update todo {id1}")

    # Test 2: Update only title
    print("\nTest 2: Updating only title")
    success = service.update_todo(id2, "Walk the big dog")
    if success:
        print(f"SUCCESS: Updated todo {id2}'s title")
        updated_todo = service.get_todo(id2)
        print(f"  Updated title: {updated_todo.title}")
        print(f"  Original description preserved: {updated_todo.description}")
    else:
        print(f"ERROR: Failed to update todo {id2}")

    # Test 3: Update only description
    print("\nTest 3: Updating only description")
    success = service.update_todo(id2, description="Take the big brown dog for a walk in the park")
    if success:
        print(f"SUCCESS: Updated todo {id2}'s description")
        updated_todo = service.get_todo(id2)
        print(f"  Title preserved: {updated_todo.title}")
        print(f"  Updated description: {updated_todo.description}")
    else:
        print(f"ERROR: Failed to update todo {id2}")

    # Test 4: Try to update a non-existent todo
    print("\nTest 4: Trying to update a non-existent todo")
    success = service.update_todo(999, "Non-existent todo")
    if not success:
        print("SUCCESS: Correctly returned False for non-existent todo")
    else:
        print("ERROR: Should have returned False for non-existent todo")

    # Test 5: Show all todos after updates
    print("\nTest 5: Showing all todos after updates")
    all_todos = service.get_all_todos()
    for todo in all_todos:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"  [{todo.id}] {todo.title} - {status}")
        if todo.description:
            print(f"      Description: {todo.description}")

if __name__ == "__main__":
    test_update_functionality()