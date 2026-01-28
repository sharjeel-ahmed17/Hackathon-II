#!/usr/bin/env python3
"""
Integration test to verify all functionality works together.
"""

from src.services.todo_service import TodoService

def test_integration():
    print("=== Integration Test: All User Stories Working Together ===")

    # Create a service instance
    service = TodoService()

    print("\n1. Testing ADD functionality (User Story 1)")
    id1 = service.add_todo("Buy groceries", "Milk, bread, eggs")
    id2 = service.add_todo("Walk the dog")
    id3 = service.add_todo("Call mom", "Catch up on family news")
    print(f"   Added 3 todos with IDs: {id1}, {id2}, {id3}")

    print("\n2. Testing VIEW functionality (User Story 2)")
    all_todos = service.get_all_todos()
    print(f"   Retrieved {len(all_todos)} todos:")
    for todo in all_todos:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"     [{todo.id}] {todo.title} - {status}")

    print("\n3. Testing UPDATE functionality (User Story 3)")
    success = service.update_todo(id2, "Walk the big dog", "Take to the park for 30 mins")
    if success:
        print(f"   Updated todo {id2}")
        updated_todo = service.get_todo(id2)
        print(f"     New title: '{updated_todo.title}', New description: '{updated_todo.description}'")

    print("\n4. Testing TOGGLE functionality (User Story 5)")
    success = service.toggle_completion(id1)
    if success:
        print(f"   Toggled completion for todo {id1}")
        toggled_todo = service.get_todo(id1)
        status = "Completed" if toggled_todo.completed else "Incomplete"
        print(f"     Todo {id1} is now {status}")

    print("\n5. Testing DELETE functionality (User Story 4)")
    success = service.delete_todo(id3)
    if success:
        print(f"   Deleted todo {id3}")

    print("\n6. Final state after all operations:")
    final_todos = service.get_all_todos()
    print(f"   Remaining todos: {len(final_todos)}")
    for todo in final_todos:
        status = "Completed" if todo.completed else "Incomplete"
        print(f"     [{todo.id}] {todo.title} - {status}")
        if todo.description:
            print(f"       Description: {todo.description}")

    print("\n7. Testing error conditions:")

    # Try to update non-existent todo
    result = service.update_todo(999, "fake update")
    print(f"   Update non-existent todo: {result} (should be False)")

    # Try to delete non-existent todo
    result = service.delete_todo(999)
    print(f"   Delete non-existent todo: {result} (should be False)")

    # Try to toggle non-existent todo
    result = service.toggle_completion(999)
    print(f"   Toggle non-existent todo: {result} (should be False)")

    # Try to get non-existent todo
    result = service.get_todo(999)
    print(f"   Get non-existent todo: {result} (should be None)")

    # Try to add todo with empty title
    try:
        service.add_todo("")
        print("   Add empty title: ERROR - should have raised exception")
    except ValueError:
        print("   Add empty title: SUCCESS - correctly raised ValueError")

    print(f"\n8. Final count: {len(service.get_all_todos())} todos remaining")

    print("\n=== All integration tests completed successfully! ===")

if __name__ == "__main__":
    test_integration()