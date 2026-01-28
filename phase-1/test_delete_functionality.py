#!/usr/bin/env python3
"""
Test script to verify User Story 4 functionality (Delete Todo).
"""

from src.services.todo_service import TodoService

def test_delete_functionality():
    print("Testing User Story 4: Delete Todo")

    # Create a service instance
    service = TodoService()

    # Add some todos first
    print("\nAdding some todos for testing...")
    id1 = service.add_todo("Buy groceries", "Need to buy milk and bread")
    id2 = service.add_todo("Walk the dog")
    id3 = service.add_todo("Finish report", "Complete the quarterly report")

    print(f"Added todos with IDs: {id1}, {id2}, {id3}")

    # Show all todos before deletion
    print("\nTodos before deletion:")
    all_todos = service.get_all_todos()
    for todo in all_todos:
        print(f"  [{todo.id}] {todo.title}")

    # Test 1: Delete an existing todo
    print(f"\nTest 1: Deleting todo with ID {id2}")
    success = service.delete_todo(id2)
    if success:
        print(f"SUCCESS: Deleted todo {id2}")
    else:
        print(f"ERROR: Failed to delete todo {id2}")

    # Show all todos after deletion
    print("\nTodos after deleting ID 2:")
    all_todos_after_del = service.get_all_todos()
    for todo in all_todos_after_del:
        print(f"  [{todo.id}] {todo.title}")

    # Test 2: Try to delete a non-existent todo
    print(f"\nTest 2: Trying to delete already deleted todo with ID {id2}")
    success = service.delete_todo(id2)
    if not success:
        print(f"SUCCESS: Correctly returned False for non-existent todo {id2}")
    else:
        print(f"ERROR: Should have returned False for non-existent todo {id2}")

    # Test 3: Try to delete another non-existent todo
    print(f"\nTest 3: Trying to delete non-existent todo with ID 999")
    success = service.delete_todo(999)
    if not success:
        print(f"SUCCESS: Correctly returned False for non-existent todo 999")
    else:
        print(f"ERROR: Should have returned False for non-existent todo 999")

    # Test 4: Verify the other todos still exist
    print(f"\nTest 4: Verifying other todos still exist")
    todo1 = service.get_todo(id1)
    todo3 = service.get_todo(id3)

    if todo1:
        print(f"SUCCESS: Todo {id1} still exists: {todo1.title}")
    else:
        print(f"ERROR: Todo {id1} was incorrectly deleted")

    if todo3:
        print(f"SUCCESS: Todo {id3} still exists: {todo3.title}")
    else:
        print(f"ERROR: Todo {id3} was incorrectly deleted")

    # Test 5: Show final state
    print("\nFinal state - all remaining todos:")
    final_todos = service.get_all_todos()
    for todo in final_todos:
        print(f"  [{todo.id}] {todo.title}")

    print(f"\nTotal remaining todos: {len(final_todos)}")

if __name__ == "__main__":
    test_delete_functionality()