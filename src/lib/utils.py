"""
Utility functions for search, filter, and sort operations in the todo application.
"""
import re
from datetime import datetime
from typing import List, Dict, Any, Callable, Tuple
from src.models.task import Task


def validate_task_description(description: str) -> Tuple[bool, str]:
    """
    Validate a task description.

    Args:
        description (str): The description to validate

    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if not description or not description.strip():
        return False, "Task description cannot be empty or contain only whitespace"

    if len(description) >= 500:
        return False, "Task description must be less than 500 characters"

    return True, ""


def search_tasks(tasks: List[Task], keyword: str) -> List[Task]:
    """
    Search tasks by keyword in description.

    Args:
        tasks: List of Task objects to search
        keyword: Keyword to search for

    Returns:
        List of tasks that match the keyword
    """
    if not keyword:
        return []

    keyword_lower = keyword.lower()
    matching_tasks = []

    for task in tasks:
        # Check if keyword is in the task description
        if keyword_lower in task.description.lower():
            matching_tasks.append(task)
        # Also check if keyword is in any of the tags
        elif any(keyword_lower in tag.lower() for tag in task.tags):
            matching_tasks.append(task)

    return matching_tasks


def filter_tasks_by_status(tasks: List[Task], status: str) -> List[Task]:
    """
    Filter tasks by completion status.

    Args:
        tasks: List of Task objects to filter
        status: Status to filter by ("completed", "incomplete", or None for all)

    Returns:
        List of tasks that match the status
    """
    if status is None or status.lower() not in ["completed", "incomplete"]:
        return tasks

    completed = status.lower() == "completed"
    return [task for task in tasks if task.completed == completed]


def filter_tasks_by_priority(tasks: List[Task], priority: str) -> List[Task]:
    """
    Filter tasks by priority level.

    Args:
        tasks: List of Task objects to filter
        priority: Priority level to filter by ("High", "Medium", "Low", or None for all)

    Returns:
        List of tasks that match the priority
    """
    if priority is None:
        return tasks

    priority = priority.capitalize()
    if priority not in ["High", "Medium", "Low"]:
        return tasks

    return [task for task in tasks if task.priority == priority]


def filter_tasks_by_tags(tasks: List[Task], tags: List[str]) -> List[Task]:
    """
    Filter tasks by tags.

    Args:
        tasks: List of Task objects to filter
        tags: List of tags to filter by (tasks with any of these tags will be included)

    Returns:
        List of tasks that have any of the specified tags
    """
    if not tags:
        return tasks

    filtered_tasks = []
    for task in tasks:
        # Check if the task has any of the specified tags
        if any(tag in task.tags for tag in tags):
            filtered_tasks.append(task)

    return filtered_tasks


def filter_tasks_by_due_date(tasks: List[Task], due_date: str) -> List[Task]:
    """
    Filter tasks by due date.

    Args:
        tasks: List of Task objects to filter
        due_date: Due date to filter by in YYYY-MM-DD format, or None for all

    Returns:
        List of tasks that match the due date
    """
    if due_date is None:
        return tasks

    # Validate date format
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        # Invalid date format, return empty list
        return []

    return [task for task in tasks if task.due_date == due_date]


def sort_tasks_by_priority(tasks: List[Task]) -> List[Task]:
    """
    Sort tasks by priority level (High first, then Medium, then Low).

    Args:
        tasks: List of Task objects to sort

    Returns:
        List of tasks sorted by priority
    """
    priority_order = {"High": 0, "Medium": 1, "Low": 2}

    def get_priority_value(task):
        return priority_order.get(task.priority, 3)  # Default to lowest priority if not in map

    return sorted(tasks, key=get_priority_value)


def sort_tasks_by_due_date(tasks: List[Task]) -> List[Task]:
    """
    Sort tasks by due date (earliest first).
    Tasks with no due date are placed at the end.

    Args:
        tasks: List of Task objects to sort

    Returns:
        List of tasks sorted by due date
    """
    def sort_key(task):
        if task.due_date is None:
            # Return a far future date to place tasks with no due date at the end
            return datetime.max
        try:
            return datetime.strptime(task.due_date, "%Y-%m-%d")
        except ValueError:
            # If the date format is invalid, place it at the end
            return datetime.max

    return sorted(tasks, key=sort_key)


def sort_tasks_by_description(tasks: List[Task]) -> List[Task]:
    """
    Sort tasks alphabetically by description.

    Args:
        tasks: List of Task objects to sort

    Returns:
        List of tasks sorted by description
    """
    return sorted(tasks, key=lambda task: task.description.lower())


def apply_filters(tasks: List[Task], filters: Dict[str, Any]) -> List[Task]:
    """
    Apply multiple filters to a list of tasks.

    Args:
        tasks: List of Task objects to filter
        filters: Dictionary containing filter criteria
                 Possible keys: status, priority, tags, due_date

    Returns:
        List of tasks that match all filter criteria
    """
    filtered_tasks = tasks

    # Apply status filter
    if "status" in filters and filters["status"] is not None:
        filtered_tasks = filter_tasks_by_status(filtered_tasks, filters["status"])

    # Apply priority filter
    if "priority" in filters and filters["priority"] is not None:
        filtered_tasks = filter_tasks_by_priority(filtered_tasks, filters["priority"])

    # Apply tags filter
    if "tags" in filters and filters["tags"] is not None:
        filtered_tasks = filter_tasks_by_tags(filtered_tasks, filters["tags"])

    # Apply due_date filter
    if "due_date" in filters and filters["due_date"] is not None:
        filtered_tasks = filter_tasks_by_due_date(filtered_tasks, filters["due_date"])

    return filtered_tasks


def apply_sort(tasks: List[Task], sort_by: str, order: str = "asc") -> List[Task]:
    """
    Apply sorting to a list of tasks.

    Args:
        tasks: List of Task objects to sort
        sort_by: Attribute to sort by ("priority", "due_date", "description")
        order: Sort order ("asc" for ascending, "desc" for descending)

    Returns:
        List of tasks sorted according to the specified criteria
    """
    sorted_tasks = tasks

    if sort_by == "priority":
        sorted_tasks = sort_tasks_by_priority(tasks)
    elif sort_by == "due_date":
        sorted_tasks = sort_tasks_by_due_date(tasks)
    elif sort_by == "description":
        sorted_tasks = sort_tasks_by_description(tasks)

    # Reverse the list if descending order is requested
    if order.lower() == "desc":
        sorted_tasks.reverse()

    return sorted_tasks