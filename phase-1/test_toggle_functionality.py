#!/usr/bin/env python3
"""
Test script to verify User Story 5 functionality (Toggle Completion).
"""

from src.services.todo_service import TodoService

def test_toggle_functionality():
    print("Testing User Story 5: Mark Todo Complete/Incomplete")

    # Create a service instance
    service = TodoService()

    # Add some todos first
    print("\nAdding some todos for testing...")
    id1 = service.add_todo("Buy groceries", "Need to buy milk and bread")
    id2 = service.add_todo("Walk the dog")
    id3 = service.add_todo("Finish report", "Complete the quarterly report")

    print(f"Added todos with IDs: {id1}, {id2}, {id3}")

    # Show all todos with their initial status
    print("\nTodos with initial status (all should be Incomplete):")
    all_todos = service.get_all_todos()
    for todo in all_todos:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"  [{todo.id}] {todo.title} - {status}")

    # Test 1: Toggle a todo from Incomplete to Completed
    print(f"\nTest 1: Toggling todo {id1} from Incomplete to Completed")
    success = service.toggle_completion(id1)
    if success:
        print(f"SUCCESS: Toggled todo {id1}")
        toggled_todo = service.get_todo(id1)
        status = "Completed" if toggled_todo.completed else "Incomplete"
        print(f"  Todo {id1} is now: {status}")
    else:
        print(f"ERROR: Failed to toggle todo {id1}")

    # Test 2: Toggle the same todo back from Completed to Incomplete
    print(f"\nTest 2: Toggling todo {id1} back from Completed to Incomplete")
    success = service.toggle_completion(id1)
    if success:
        print(f"SUCCESS: Toggled todo {id1} back")
        toggled_todo = service.get_todo(id1)
        status = "Completed" if toggled_todo.completed else "Incomplete"
        print(f"  Todo {id1} is now: {status}")
    else:
        print(f"ERROR: Failed to toggle todo {id1}")

    # Test 3: Toggle another todo
    print(f"\nTest 3: Toggling todo {id2}")
    success = service.toggle_completion(id2)
    if success:
        print(f"SUCCESS: Toggled todo {id2}")
        toggled_todo = service.get_todo(id2)
        status = "Completed" if toggled_todo.completed else "Incomplete"
        print(f"  Todo {id2} is now: {status}")
    else:
        print(f"ERROR: Failed to toggle todo {id2}")

    # Test 4: Try to toggle a non-existent todo
    print(f"\nTest 4: Trying to toggle non-existent todo with ID 999")
    success = service.toggle_completion(999)
    if not success:
        print(f"SUCCESS: Correctly returned False for non-existent todo 999")
    else:
        print(f"ERROR: Should have returned False for non-existent todo 999")

    # Test 5: Show final state of all todos
    print("\nTest 5: Final state of all todos:")
    final_todos = service.get_all_todos()
    for todo in final_todos:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"  [{todo.id}] {todo.title} - {status}")

    # Count completed and incomplete todos
    completed_count = sum(1 for todo in final_todos if todo.completed)
    incomplete_count = len(final_todos) - completed_count
    print(f"\nSummary: {completed_count} completed, {incomplete_count} incomplete out of {len(final_todos)} total")

if __name__ == "__main__":
    test_toggle_functionality()