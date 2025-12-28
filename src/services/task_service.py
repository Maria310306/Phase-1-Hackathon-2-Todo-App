"""
TaskService providing business logic for task operations.
"""
from typing import List, Optional
from src.models.task import Task
from src.models.task_list import TaskList
from src.lib.utils import validate_task_description
from src.lib import utils


class TaskService:
    """
    Business logic for task operations.
    """

    def __init__(self):
        """
        Initialize the TaskService.
        """
        self.task_list = TaskList()
        self._next_id = 1

    def add_task(self, description: str, priority: str = "Medium",
                 tags: Optional[List[str]] = None, due_date: Optional[str] = None) -> tuple[bool, str, Optional[Task]]:
        """
        Add a new task with validation.

        Args:
            description (str): The description of the task to add
            priority (str): Priority level ("High", "Medium", "Low"; default: "Medium")
            tags (List[str]): List of tags (default: [])
            due_date (str): Due date in YYYY-MM-DD format (default: None)

        Returns:
            tuple[bool, str, Task or None]: (success, message, task or None)
        """
        is_valid, error_msg = validate_task_description(description)
        if not is_valid:
            return False, error_msg, None

        # Validate priority
        if priority not in ["High", "Medium", "Low"]:
            return False, f"Invalid priority: {priority}. Must be 'High', 'Medium', or 'Low'", None

        # Validate tags format
        if tags is not None:
            if not isinstance(tags, list) or not all(isinstance(tag, str) and tag.strip() for tag in tags):
                return False, "Tags must be a list of non-empty strings", None

        # Validate due date format if provided
        if due_date is not None:
            import re
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', due_date):
                return False, f"Invalid due date format: {due_date}. Must be YYYY-MM-DD", None

        task = Task(self._next_id, description, priority=priority, tags=tags, due_date=due_date)
        self.task_list.add(task)
        self._next_id += 1
        return True, "Task added successfully", task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List[Task]: List of all tasks
        """
        return self.task_list.get_all()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task or None: The task with the given ID, or None if not found
        """
        return self.task_list.get_by_id(task_id)

    def toggle_task_status(self, task_id: int) -> tuple[bool, str]:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            tuple[bool, str]: (success, message)
        """
        task = self.task_list.get_by_id(task_id)
        if task is None:
            return False, f"Task with ID {task_id} does not exist"

        self.task_list.toggle(task_id)
        return True, f"Task {task_id} status toggled successfully"

    def update_task(self, task_id: int, new_description: Optional[str] = None,
                    new_priority: Optional[str] = None, new_tags: Optional[List[str]] = None,
                    new_due_date: Optional[str] = None) -> tuple[bool, str]:
        """
        Update the attributes of a task.

        Args:
            task_id (int): The ID of the task to update
            new_description (str, optional): The new description
            new_priority (str, optional): The new priority level
            new_tags (List[str], optional): The new tags
            new_due_date (str, optional): The new due date

        Returns:
            tuple[bool, str]: (success, message)
        """
        task = self.task_list.get_by_id(task_id)
        if task is None:
            return False, f"Task with ID {task_id} does not exist"

        # Update description if provided
        if new_description is not None:
            is_valid, error_msg = validate_task_description(new_description)
            if not is_valid:
                return False, error_msg

            self.task_list.update(task_id, new_description)

        # Update priority if provided
        if new_priority is not None:
            if new_priority not in ["High", "Medium", "Low"]:
                return False, f"Invalid priority: {new_priority}. Must be 'High', 'Medium', or 'Low'", None
            task.priority = new_priority

        # Update tags if provided
        if new_tags is not None:
            if not isinstance(new_tags, list) or not all(isinstance(tag, str) and tag.strip() for tag in new_tags):
                return False, "Tags must be a list of non-empty strings", None
            task.tags = new_tags

        # Update due date if provided
        if new_due_date is not None:
            import re
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', new_due_date):
                return False, f"Invalid due date format: {new_due_date}. Must be YYYY-MM-DD", None
            task.due_date = new_due_date

        return True, f"Task {task_id} updated successfully"

    def delete_task(self, task_id: int) -> tuple[bool, str]:
        """
        Delete a task.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            tuple[bool, str]: (success, message)
        """
        task = self.task_list.get_by_id(task_id)
        if task is None:
            return False, f"Task with ID {task_id} does not exist"

        self.task_list.remove(task_id)
        return True, f"Task {task_id} deleted successfully"

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in description or tags.

        Args:
            keyword (str): Keyword to search for

        Returns:
            List[Task]: List of tasks that match the keyword
        """
        all_tasks = self.get_all_tasks()
        return utils.search_tasks(all_tasks, keyword)

    def filter_tasks(self, filters: dict) -> List[Task]:
        """
        Filter tasks by various criteria.

        Args:
            filters (dict): Dictionary containing filter criteria
                           Possible keys: status, priority, tags, due_date

        Returns:
            List[Task]: List of tasks that match all filter criteria
        """
        all_tasks = self.get_all_tasks()
        return utils.apply_filters(all_tasks, filters)

    def sort_tasks(self, sort_by: str, order: str = "asc") -> List[Task]:
        """
        Sort tasks by various criteria.

        Args:
            sort_by (str): Attribute to sort by ("priority", "due_date", "description")
            order (str): Sort order ("asc" for ascending, "desc" for descending)

        Returns:
            List[Task]: List of tasks sorted according to the specified criteria
        """
        all_tasks = self.get_all_tasks()
        return utils.apply_sort(all_tasks, sort_by, order)

    def filter_and_sort_tasks(self, filters: dict, sort_by: str, order: str = "asc") -> List[Task]:
        """
        Filter tasks and then sort the results.

        Args:
            filters (dict): Dictionary containing filter criteria
            sort_by (str): Attribute to sort by ("priority", "due_date", "description")
            order (str): Sort order ("asc" for ascending, "desc" for descending)

        Returns:
            List[Task]: List of tasks that match filter criteria and are sorted
        """
        filtered_tasks = self.filter_tasks(filters)
        return utils.apply_sort(filtered_tasks, sort_by, order)