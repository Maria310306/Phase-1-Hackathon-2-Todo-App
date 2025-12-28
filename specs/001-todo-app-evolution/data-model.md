# Data Model: Todo Project Evolution Phase I

## Task Entity

### Attributes
- **ID**: Unique identifier (integer, auto-incremented)
- **Description**: Text content of the task (string, required, max 500 characters)
- **Completed**: Boolean value indicating completion status (boolean, default: false)
- **Created**: Timestamp of when the task was added (datetime, auto-generated)

### Validation Rules
- Description must not be empty or contain only whitespace
- Description must be less than 500 characters
- ID must be unique within the TaskList

### State Transitions
- `incomplete` → `complete`: When user marks task as complete
- `complete` → `incomplete`: When user toggles completed task back to incomplete

## TaskList Entity

### Attributes
- **Tasks**: Collection of Task entities (list/array)
- **Count**: Total number of tasks (integer, calculated)

### Operations
- Add(Task): Adds a new task to the collection
- Remove(Task ID): Removes a task by its ID
- Update(Task ID, new description): Updates the description of a task
- Toggle(Task ID): Toggles the completion status of a task
- GetAll(): Returns all tasks in the collection
- GetByID(Task ID): Returns a specific task by its ID