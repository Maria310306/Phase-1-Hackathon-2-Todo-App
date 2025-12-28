# API Contracts: Todo App Phase II Enhancements

## Overview
This document defines the API contracts for the Phase II enhanced todo application. Since this is a console application, the "API" refers to the internal interfaces between components.

## Service Layer Contracts

### TaskService Class

#### Methods

**add_task(description, priority="Medium", tags=None, due_date=None)**
- **Input**: 
  - description (str): Task description (required)
  - priority (str): Priority level ("High", "Medium", "Low"; default: "Medium")
  - tags (list[str]): List of tags (default: [])
  - due_date (str or None): Due date in YYYY-MM-DD format (default: None)
- **Output**: (success: bool, message: str, task: Task or None)
- **Behavior**: Creates a new task with provided attributes, validates inputs, returns success status and task object

**get_all_tasks()**
- **Input**: None
- **Output**: List[Task]
- **Behavior**: Returns all tasks, maintaining the same behavior as Phase I

**get_task_by_id(task_id)**
- **Input**: task_id (int)
- **Output**: Task or None
- **Behavior**: Returns task with matching ID, maintaining the same behavior as Phase I

**update_task(task_id, new_description=None, new_priority=None, new_tags=None, new_due_date=None)**
- **Input**: 
  - task_id (int)
  - new_description (str, optional)
  - new_priority (str, optional)
  - new_tags (list[str], optional)
  - new_due_date (str or None, optional)
- **Output**: (success: bool, message: str)
- **Behavior**: Updates specified attributes of a task, validates inputs

**delete_task(task_id)**
- **Input**: task_id (int)
- **Output**: (success: bool, message: str)
- **Behavior**: Deletes task with matching ID, maintaining the same behavior as Phase I

**toggle_task_status(task_id)**
- **Input**: task_id (int)
- **Output**: (success: bool, message: str)
- **Behavior**: Toggles completion status of a task, maintaining the same behavior as Phase I

**search_tasks(keyword)**
- **Input**: keyword (str)
- **Output**: List[Task]
- **Behavior**: Returns tasks where description contains the keyword (case-insensitive)

**filter_tasks(filters)**
- **Input**: filters (dict) with possible keys:
  - status (str): "completed", "incomplete", or None
  - priority (str): "High", "Medium", "Low", or None
  - tags (list[str]): tags to match
  - due_date (str or None): specific due date or None
- **Output**: List[Task]
- **Behavior**: Returns tasks matching all specified filter criteria

**sort_tasks(sort_by, order="asc")**
- **Input**: 
  - sort_by (str): "priority", "due_date", or "description"
  - order (str): "asc" or "desc" (default: "asc")
- **Output**: List[Task]
- **Behavior**: Returns tasks sorted by the specified attribute

## Model Layer Contracts

### Task Class

#### Attributes
- **id** (int): Unique identifier (read-only after creation)
- **description** (str): Task description
- **completed** (bool): Completion status
- **priority** (str): Priority level ("High", "Medium", "Low")
- **tags** (list[str]): List of tags
- **due_date** (str or None): Due date in YYYY-MM-DD format

#### Validation
- description must not be empty
- priority must be one of "High", "Medium", "Low"
- tags must be a list of non-empty strings
- due_date must be in YYYY-MM-DD format or None

## CLI Interface Contracts

### User Input Validation
- Priority values must be "High", "Medium", or "Low" (case-insensitive)
- Tags must be non-empty strings
- Due dates must be in YYYY-MM-DD format
- Task IDs must be positive integers

### Error Messages
- All error messages should be user-friendly and actionable
- Validation errors should specify what input was expected

### Display Format
- Tasks should be displayed with priority, tags, and due date when available
- Consistent formatting for all task attributes