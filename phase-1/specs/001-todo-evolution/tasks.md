# Tasks: Evolution of Todo – Phase I

## Feature Overview

This project implements a console-based todo application in Python that follows clean architecture principles with separated concerns (models, services, CLI). The application provides in-memory storage with core CRUD functionality for managing todo items.

## Dependencies

- Python 3.13+
- UV package manager

## Implementation Strategy

1. **MVP First**: Implement User Story 1 (Add Todo) as the minimum viable product
2. **Incremental Delivery**: Add features incrementally by user story priority
3. **Independent Testing**: Each user story can be tested independently

## Phase 1: Setup Tasks

- [X] T001 Create project structure with src/models, src/services, src/cli directories
- [ ] T002 Initialize Python project using UV package manager
- [X] T003 Create README.md with project overview and setup instructions
- [X] T004 Create CLAUDE.md with usage instructions

## Phase 2: Foundational Tasks

- [X] T005 [P] Create Todo model in src/models/todo.py with id, title, description, completed attributes
- [X] T006 Create TodoService class in src/services/todo_service.py with basic in-memory storage

## Phase 3: User Story 1 - Add New Todo (Priority: P1)

**Goal**: Enable users to create new todo items with required title and optional description

**Independent Test**: Can be fully tested by selecting "Add Todo" from the menu, entering a title and description, and verifying that a new todo appears in the list with a unique ID and "Incomplete" status.

**Tasks**:

- [X] T007 [P] [US1] Implement add_todo method in TodoService that creates new todo with unique ID and default incomplete status
- [X] T008 [P] [US1] Implement validation in add_todo to reject empty titles
- [X] T009 [US1] Create CLI menu in src/cli/main.py with "Add Todo" option
- [X] T010 [US1] Implement add todo functionality in CLI that prompts for title and optional description
- [X] T011 [US1] Add error handling for empty title input in CLI
- [X] T012 [US1] Test User Story 1 functionality end-to-end

## Phase 4: User Story 2 - View All Todos (Priority: P1)

**Goal**: Allow users to see all their current todos to track what needs to be done

**Independent Test**: Can be fully tested by adding a few todos and then selecting "View Todos" to verify that all todos are displayed with their ID, title, and status.

**Tasks**:

- [X] T013 [P] [US2] Implement get_all_todos method in TodoService that returns all todos
- [X] T014 [US2] Add "View Todos" option to CLI menu
- [X] T015 [US2] Implement view todos functionality in CLI that displays all todos with ID, title, and status
- [X] T016 [US2] Format output to clearly show ID, title, and completion status
- [X] T017 [US2] Handle case when no todos exist in view functionality
- [X] T018 [US2] Test User Story 2 functionality end-to-end

## Phase 5: User Story 3 - Update Existing Todo (Priority: P2)

**Goal**: Allow users to modify an existing todo's title or description

**Independent Test**: Can be fully tested by adding a todo, selecting "Update Todo", providing the ID, changing the title or description, and verifying the changes persist.

**Tasks**:

- [X] T019 [P] [US3] Implement update_todo method in TodoService that updates title and/or description by ID
- [X] T020 [US3] Add "Update Todo" option to CLI menu
- [X] T021 [US3] Implement update todo functionality in CLI that prompts for todo ID and new values
- [X] T022 [US3] Add error handling for invalid todo IDs in update functionality
- [X] T023 [US3] Test User Story 3 functionality end-to-end

## Phase 6: User Story 4 - Delete Todo (Priority: P2)

**Goal**: Allow users to remove a todo that is no longer needed

**Independent Test**: Can be fully tested by adding a todo, selecting "Delete Todo", providing the ID, and verifying the todo no longer appears in the list.

**Tasks**:

- [X] T024 [P] [US4] Implement delete_todo method in TodoService that removes todo by ID
- [X] T025 [US4] Add "Delete Todo" option to CLI menu
- [X] T026 [US4] Implement delete todo functionality in CLI that prompts for todo ID
- [X] T027 [US4] Add error handling for invalid todo IDs in delete functionality
- [X] T028 [US4] Test User Story 4 functionality end-to-end

## Phase 7: User Story 5 - Mark Todo Complete/Incomplete (Priority: P2)

**Goal**: Allow users to update the completion status of a todo when they finish or restart a task

**Independent Test**: Can be fully tested by adding a todo, selecting "Toggle Completion", providing the ID, and verifying the status changes from "Incomplete" to "Complete" or vice versa.

**Tasks**:

- [X] T029 [P] [US5] Implement toggle_completion method in TodoService that toggles completion status by ID
- [X] T030 [US5] Add "Toggle Completion" option to CLI menu
- [X] T031 [US5] Implement toggle completion functionality in CLI that prompts for todo ID
- [X] T032 [US5] Add error handling for invalid todo IDs in toggle functionality
- [X] T033 [US5] Test User Story 5 functionality end-to-end

## Phase 8: Integration and Error Handling

**Goal**: Ensure all components work together and handle edge cases gracefully

**Tasks**:

- [X] T034 Implement main application loop in CLI that continues until user chooses to exit
- [X] T035 Add comprehensive error handling throughout CLI to prevent crashes
- [X] T036 Validate all user inputs and provide clear feedback messages
- [X] T037 Implement graceful handling of invalid menu selections
- [X] T038 Test all error handling scenarios

## Phase 9: Validation & Review Tasks

**Goal**: Ensure the implementation meets all specification requirements

**Tasks**:

- [X] T039 Validate all acceptance criteria from the specification
- [X] T040 Perform manual CLI walkthrough of all features
- [X] T041 Confirm in-memory behavior (data lost on exit)
- [X] T042 Verify project structure complies with constitution
- [X] T043 Run complete end-to-end test of all five core features
- [X] T044 Update README.md with usage instructions

## Parallel Execution Examples

- **US1 Parallel Tasks**: T007, T008 can run in parallel (both in service layer)
- **US2 Parallel Tasks**: T013 can run in parallel with T009 (service and CLI in different files)
- **Cross-Story Parallelism**: Service layer tasks can be implemented in parallel with CLI layer tasks as long as interfaces are agreed upon

## Story Completion Order

1. User Story 1 (Add Todo) → Required for all other stories
2. User Story 2 (View Todos) → Required to verify other operations
3. User Story 3 (Update Todo) → Can be developed after basic add/view
4. User Story 4 (Delete Todo) → Can be developed after basic add/view
5. User Story 5 (Toggle Completion) → Can be developed after basic add/view