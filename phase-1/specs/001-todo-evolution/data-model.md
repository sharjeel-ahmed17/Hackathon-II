# Data Model: Evolution of Todo – Phase I

## Todo Entity

### Attributes
- **id**: integer (unique, auto-increment or UUID)
  - Purpose: Unique identifier for each todo item
  - Constraints: Must be unique, auto-generated
  - Validation: Non-negative integer, unique within system

- **title**: string (required)
  - Purpose: Descriptive name for the todo item
  - Constraints: Required field, non-empty
  - Validation: Length > 0, non-whitespace only

- **description**: string (optional)
  - Purpose: Additional details about the todo item
  - Constraints: Optional field, may be empty
  - Validation: Length >= 0

- **completed**: boolean
  - Purpose: Track completion status of the todo item
  - Constraints: Boolean value only
  - Default: False (incomplete)

### State Transitions
- **Initial State**: When created, `completed` is set to `False`
- **Toggle Operation**: `completed` changes from `False` to `True` or `True` to `False`

### Validation Rules
1. Title must be provided and non-empty when creating/updating a todo
2. ID must be unique within the system
3. ID must be a positive integer
4. Description, if provided, can be any string (including empty string)

### Relationships
- The Todo entity exists independently within the system
- No direct relationships with other entities (as per current spec)

## Collection Structure
- Todos are stored in-memory as a collection (list or dictionary indexed by ID)
- The collection exists only during runtime and is cleared upon application exit