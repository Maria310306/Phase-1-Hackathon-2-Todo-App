"""
TaskList model representing a collection of tasks.
"""
from typing import List, Optional
from .task import Task


class TaskList:
    """
    Represents the collection of all tasks in the system.
    """
    
    def __init__(self):
        """
        Initialize an empty TaskList.
        """
        self._tasks: List[Task] = []
    
    @property
    def count(self) -> int:
        """
        Get the total number of tasks.
        
        Returns:
            int: Total number of tasks
        """
        return len(self._tasks)
    
    def add(self, task: Task) -> None:
        """
        Add a new task to the collection.
        
        Args:
            task (Task): The task to add
        """
        self._tasks.append(task)
    
    def remove(self, task_id: int) -> bool:
        """
        Remove a task by its ID.
        
        Args:
            task_id (int): The ID of the task to remove
            
        Returns:
            bool: True if task was removed, False if task was not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False
    
    def update(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of a task.
        
        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description
            
        Returns:
            bool: True if task was updated, False if task was not found
        """
        for task in self._tasks:
            if task.id == task_id:
                task.description = new_description
                return True
        return False
    
    def toggle(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id (int): The ID of the task to toggle
            
        Returns:
            bool: True if task status was toggled, False if task was not found
        """
        for task in self._tasks:
            if task.id == task_id:
                task.completed = not task.completed
                return True
        return False
    
    def get_all(self) -> List[Task]:
        """
        Get all tasks in the collection.
        
        Returns:
            List[Task]: List of all tasks
        """
        return self._tasks.copy()
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task or None: The task with the given ID, or None if not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None