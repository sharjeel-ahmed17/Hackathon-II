#!/usr/bin/env python3
"""
Test script to verify User Story 2 functionality (View Todos).
"""

from src.services.todo_service import TodoService

def test_view_functionality():
    print("Testing User Story 2: View All Todos")

    # Create a service instance
    service = TodoService()

    # Add some todos first
    print("\nAdding some todos for testing...")
    id1 = service.add_todo("Buy groceries", "Need to buy milk and bread")
    id2 = service.add_todo("Walk the dog")
    id3 = service.add_todo("Finish report", "Complete the quarterly report")

    print(f"Added todos with IDs: {id1}, {id2}, {id3}")

    # Test 1: View all todos when there are some
    print("\nTest 1: Viewing all todos when there are some")
    all_todos = service.get_all_todos()
    print(f"Found {len(all_todos)} todos:")
    for todo in all_todos:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"  [{todo.id}] {todo.title} - {status}")
        if todo.description:
            print(f"      Description: {todo.description}")

    # Test 2: View todos when none exist (this would be handled in CLI layer)
    print("\nTest 2: Testing with a fresh service (no todos)")
    empty_service = TodoService()
    empty_list = empty_service.get_all_todos()
    print(f"Empty service has {len(empty_list)} todos")

    # Test 3: Verify individual retrieval still works
    print("\nTest 3: Verifying individual todo retrieval")
    retrieved_todo = service.get_todo(id2)
    if retrieved_todo:
        print(f"Retrieved todo: [{retrieved_todo.id}] {retrieved_todo.title} - {'Completed' if retrieved_todo.completed else 'Incomplete'}")
        if retrieved_todo.description:
            print(f"  Description: {retrieved_todo.description}")
    else:
        print("Failed to retrieve individual todo")

    # Test 4: Toggle a todo and verify view reflects changes
    print("\nTest 4: Toggling a todo and verifying view reflects changes")
    service.toggle_completion(id1)
    print(f"Toggled completion status for todo {id1}")

    all_todos_after_toggle = service.get_all_todos()
    print("Todos after toggle:")
    for todo in all_todos_after_toggle:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"  [{todo.id}] {todo.title} - {status}")

if __name__ == "__main__":
    test_view_functionality()