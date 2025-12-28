# Quickstart Guide: Todo App Phase II Enhancements

## Overview
This guide provides a quick overview of how to set up and start working on the Phase II enhancements to the todo application. The enhancements include task priorities, tags, search, filter, and sort functionality.

## Prerequisites
- Python 3.8 or higher
- Git for version control
- Basic knowledge of Python console applications

## Project Structure
```
src/
├── models/
│   └── task.py          # Updated Task model with priority, tags, due date
├── services/
│   └── task_service.py  # Enhanced service with search, filter, sort capabilities
├── cli/
│   └── main.py          # Updated CLI with new menu options and functionality
└── lib/
    └── utils.py         # Utility functions for search, filter, sort operations

tests/
└── unit/
    └── test_task_service.py  # Tests for enhanced service functionality
```

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd TodoTask
git checkout 002-todo-enhancements  # Switch to the feature branch
```

### 2. Verify Python Environment
```bash
python --version
```
Ensure you have Python 3.8 or higher installed.

### 3. Install Dependencies (if any)
```bash
pip install -r requirements.txt
```
> Note: For this project, no additional dependencies beyond the Python standard library are required.

### 4. Run the Application
```bash
python src/cli/main.py
```

### 5. Run Tests
```bash
pytest
```

## Key Components

### Task Model (`src/models/task.py`)
- Extended with `priority`, `tags`, and `due_date` attributes
- Includes validation for new attributes
- Maintains backward compatibility with Phase I features

### Task Service (`src/services/task_service.py`)
- Enhanced with search, filter, and sort methods
- Maintains all existing Phase I functionality
- Implements validation for new features

### CLI Interface (`src/cli/main.py`)
- Updated menu with new options for search, filter, and sort
- Enhanced display to show new task attributes
- Maintains all existing Phase I functionality

## New Features Overview

### 1. Task Priorities
- Assign High, Medium, or Low priority to tasks
- Sort tasks by priority level

### 2. Task Tags
- Add multiple tags to tasks for categorization
- Filter tasks by tags

### 3. Search Functionality
- Search tasks by keyword in description

### 4. Filtering
- Filter by completion status
- Filter by priority level
- Filter by tags
- Filter by due date

### 5. Sorting
- Sort by priority
- Sort by due date
- Sort alphabetically by description

## Development Workflow

### 1. Before Starting Development
```bash
git checkout 002-todo-enhancements
git pull origin 002-todo-enhancements
```

### 2. Running Tests
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_task_service.py

# Run tests with coverage
pytest --cov=src
```

### 3. Adding New Features
1. Create tests first (TDD approach)
2. Update the data model if needed
3. Implement service layer changes
4. Update CLI interface
5. Run tests to ensure everything works
6. Commit changes with descriptive messages

### 4. Code Standards
- Follow existing code style and conventions
- Write tests for new functionality
- Maintain backward compatibility with Phase I features
- Use Python standard library only (no external dependencies)

## Testing Strategy

### Unit Tests
- Test individual service methods
- Test validation logic
- Test edge cases and error conditions

### Integration Tests
- Test CLI interaction with service layer
- Test end-to-end functionality

### Acceptance Tests
- Verify all functional requirements from the specification
- Ensure backward compatibility with Phase I features