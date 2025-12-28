# Data Model: Todo App Phase II Enhancements

## Overview
This document defines the updated data model for the Phase II enhanced todo application, including new attributes and relationships for priorities, tags, and due dates.

## Task Entity

### Attributes
- **id** (int): Unique identifier for the task (auto-incremented)
- **description** (str): The task description text (required)
- **completed** (bool): Whether the task is completed (default: False)
- **priority** (str): Priority level of the task (values: "High", "Medium", "Low"; default: "Medium")
- **tags** (list[str]): List of tags associated with the task (default: empty list)
- **due_date** (str or None): Optional due date in YYYY-MM-DD format (default: None)

### Validation Rules
- `description` must not be empty or None
- `priority` must be one of: "High", "Medium", "Low" (case-sensitive)
- `tags` must be a list of non-empty strings
- `due_date` must be in valid YYYY-MM-DD format if provided
- `completed` must be a boolean value

### State Transitions
- `completed` can transition from `False` to `True` (mark complete) or `True` to `False` (mark incomplete)
- All other attributes can be updated directly

## Priority Entity
- **Values**: "High", "Medium", "Low"
- **Purpose**: Represents the importance level of a task
- **Default**: "Medium"

## Tag Entity
- **Format**: Non-empty string
- **Purpose**: Categorizes tasks for grouping and filtering
- **Multiplicity**: A task can have 0 or more tags
- **Constraints**: Tags should be non-empty strings with reasonable length limits (e.g., max 50 characters)

## Due Date Entity
- **Format**: String in YYYY-MM-DD format (ISO 8601)
- **Purpose**: Represents the deadline for a task
- **Optionality**: Can be None (no due date) or a valid date
- **Validation**: Must be a valid calendar date if provided

## Relationships
- One Task has one Priority (1:1)
- One Task has many Tags (1:M)
- One Task has zero or one Due Date (1:0..1)

## Example Instances

### Task with all attributes
```python
{
  "id": 1,
  "description": "Complete project documentation",
  "completed": False,
  "priority": "High",
  "tags": ["work", "documentation", "urgent"],
  "due_date": "2025-12-31"
}
```

### Task with minimal attributes
```python
{
  "id": 2,
  "description": "Buy groceries",
  "completed": True,
  "priority": "Medium",
  "tags": [],
  "due_date": None
}
```

## Data Model Changes from Phase I
- Added `priority` attribute with default value "Medium"
- Added `tags` attribute with default value as empty list
- Added `due_date` attribute with default value None
- Maintained all existing Phase I attributes (id, description, completed)