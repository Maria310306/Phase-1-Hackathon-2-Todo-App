# Development Tasks: Todo App Phase II Enhancements

**Feature**: Todo App Phase II Enhancements (Task Priorities, Tags, Search, Filter, Sort)
**Branch**: `002-todo-enhancements`
**Created**: 2025-12-26

## Implementation Strategy

This document outlines the development tasks required to implement Phase II enhancements to the Python console-based todo application. The implementation will follow a phased approach, starting with foundational changes and progressing through each user story in priority order. Each phase builds on the previous one while maintaining backward compatibility with Phase I features.

## Dependencies

- **US1 (Enhanced Task Management)**: Foundational for US2, US3, US4
- **US2 (Categorize Tasks with Tags)**: Depends on US1
- **US3 (Search and Filter Tasks)**: Depends on US1 and US2
- **US4 (Sort Tasks by Various Criteria)**: Depends on US1, US2, and US3

## Parallel Execution Opportunities

- Task model and service layer changes can be developed in parallel with CLI updates
- Individual filter implementations (status, priority, tag, date) can be developed in parallel after the base filter method is created
- Unit tests can be written in parallel with implementation

## Phase 1: Setup Tasks

### Goal
Prepare the development environment and establish foundational components needed for all user stories.

- [x] T001 Set up test environment for new functionality in tests/unit/test_task_service.py
- [x] T002 Create utility module for search, filter, sort operations in src/lib/utils.py
- [x] T003 Update requirements.txt if any new dependencies are identified (though none expected based on plan)

## Phase 2: Foundational Tasks

### Goal
Implement the core data model changes that will be used by all user stories.

- [x] T004 [P] Update Task model with new attributes in src/models/task.py
  - Add priority attribute with default "Medium"
  - Add tags attribute as empty list by default
  - Add due_date attribute as None by default
  - Implement validation for all new attributes
- [x] T005 [P] Update TaskService to handle new Task attributes in src/services/task_service.py
  - Modify add_task method to accept priority, tags, and due_date parameters
  - Update update_task method to handle new attributes
  - Ensure all existing functionality remains intact
- [x] T006 [P] Update TaskService validation logic in src/services/task_service.py
  - Add validation for priority values (High, Medium, Low)
  - Add validation for tags format (list of non-empty strings)
  - Add validation for due_date format (YYYY-MM-DD)

## Phase 3: User Story 1 - Enhanced Task Management (Priority: P1)

### Story Goal
As a user of the todo app, I want to assign priorities to my tasks so I can focus on the most important ones first.

### Independent Test Criteria
Can be fully tested by adding tasks with different priority levels (High, Medium, Low) and verifying they are correctly stored and displayed with their priority status.

- [x] T007 [US1] Update CLI menu to include priority selection when adding tasks in src/cli/main.py
- [x] T008 [US1] Update CLI task display to show priority levels in src/cli/main.py
- [x] T009 [US1] Add unit tests for priority functionality in tests/unit/test_task_service.py
- [x] T010 [US1] Implement priority-based sorting in src/services/task_service.py
- [x] T011 [US1] Update CLI to allow updating task priority in src/cli/main.py

## Phase 4: User Story 2 - Categorize Tasks with Tags (Priority: P2)

### Story Goal
As a user, I want to categorize my tasks using tags so I can organize them by context (Work, Home, Personal, etc.).

### Independent Test Criteria
Can be fully tested by adding tasks with different tags and verifying they can be filtered by tag.

- [x] T012 [US2] Update CLI menu to include tag assignment when adding tasks in src/cli/main.py
- [x] T013 [US2] Update CLI task display to show tags in src/cli/main.py
- [x] T014 [US2] Add unit tests for tag functionality in tests/unit/test_task_service.py
- [x] T015 [US2] Implement tag-based filtering in src/services/task_service.py
- [x] T016 [US2] Update CLI to allow updating task tags in src/cli/main.py

## Phase 5: User Story 3 - Search and Filter Tasks (Priority: P3)

### Story Goal
As a user, I want to search and filter my tasks so I can quickly find the ones I need.

### Independent Test Criteria
Can be fully tested by creating tasks with various properties and verifying search and filtering functions work correctly.

- [x] T017 [US3] Implement keyword search functionality in src/services/task_service.py
- [x] T018 [US3] Update CLI to include search option in src/cli/main.py
- [x] T019 [US3] Implement status-based filtering in src/services/task_service.py
- [x] T020 [US3] Implement priority-based filtering in src/services/task_service.py
- [x] T021 [US3] Implement due date-based filtering in src/services/task_service.py
- [x] T022 [US3] Implement combined filtering capability in src/services/task_service.py
- [x] T023 [US3] Update CLI to include filtering options in src/cli/main.py
- [x] T024 [US3] Add unit tests for search and filtering functionality in tests/unit/test_task_service.py

## Phase 6: User Story 4 - Sort Tasks by Various Criteria (Priority: P4)

### Story Goal
As a user, I want to sort my tasks by priority, due date, or alphabetically so I can organize them in a way that makes sense for my workflow.

### Independent Test Criteria
Can be fully tested by having tasks with different properties and verifying sorting functions work correctly.

- [x] T025 [US4] Implement due date-based sorting in src/services/task_service.py
- [x] T026 [US4] Implement alphabetical sorting by description in src/services/task_service.py
- [x] T027 [US4] Update CLI to include sorting options in src/cli/main.py
- [x] T028 [US4] Add unit tests for sorting functionality in tests/unit/test_task_service.py
- [x] T029 [US4] Implement combined sort and filter capability in src/services/task_service.py

## Phase 7: Polish & Cross-Cutting Concerns

### Goal
Integrate all features, perform final testing, and ensure backward compatibility with Phase I functionality.

- [x] T030 Update CLI main menu with all new options in src/cli/main.py
- [x] T031 Implement comprehensive error handling for new features in src/services/task_service.py
- [x] T032 Update task display format to show all attributes clearly in src/cli/main.py
- [x] T033 Add integration tests for combined functionality in tests/unit/test_task_service.py
- [x] T034 Test backward compatibility with existing Phase I features
- [x] T035 Run full test suite to ensure no regressions
- [x] T036 Update documentation and user help text in src/cli/main.py
- [x] T037 Perform end-to-end testing of all implemented functionality
- [x] T038 Final code review and cleanup

## Task Details

### Task T004: Update Task Model
- **Difficulty**: Medium
- **Time Estimate**: 1-2 hours
- **Testing Notes**: Validate all new attributes with proper error handling for invalid values
- **Risk/Mistakes to Avoid**: Ensure backward compatibility with existing tasks that don't have the new attributes

### Task T007: Update CLI for Priority Selection
- **Difficulty**: Medium
- **Time Estimate**: 1-2 hours
- **Testing Notes**: Test all priority levels (High, Medium, Low) and ensure they're properly stored
- **Risk/Mistakes to Avoid**: Make sure the input validation is case-insensitive for priority values

### Task T017: Implement Keyword Search
- **Difficulty**: Medium
- **Time Estimate**: 1-2 hours
- **Testing Notes**: Test with various keywords, including partial matches and case variations
- **Risk/Mistakes to Avoid**: Ensure search is case-insensitive and handles special characters properly

### Task T025: Implement Due Date Sorting
- **Difficulty**: Medium
- **Time Estimate**: 1-2 hours
- **Testing Notes**: Test with various date formats and ensure None dates are handled properly
- **Risk/Mistakes to Avoid**: Handle None/empty due dates appropriately in sorting logic

## Final Integration Step

After completing all tasks, verify that:
1. All Phase I functionality continues to work unchanged
2. New features work independently and together
3. User experience is intuitive and responsive
4. All error conditions are properly handled
5. Performance remains acceptable with larger task lists