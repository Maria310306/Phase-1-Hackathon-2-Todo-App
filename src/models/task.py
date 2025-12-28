"""
Task model representing a single todo item.
"""
from datetime import datetime
from typing import Optional, List


class Task:
    """
    Represents a single todo item with properties: ID, description, completion status, creation timestamp, priority, tags, and due date.
    """

    def __init__(self, task_id: int, description: str, completed: bool = False, created: Optional[datetime] = None,
                 priority: str = "Medium", tags: Optional[List[str]] = None, due_date: Optional[str] = None):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            description (str): Content of the task
            completed (bool): Completion status (default: False)
            created (datetime): Timestamp of when the task was added (default: current time)
            priority (str): Priority level of the task (default: "Medium")
            tags (List[str]): List of tags associated with the task (default: [])
            due_date (str): Due date in YYYY-MM-DD format (default: None)
        """
        self.id = task_id
        self.description = description
        self.completed = completed
        self.created = created if created is not None else datetime.now()
        self.priority = priority
        self.tags = tags if tags is not None else []
        self.due_date = due_date

    def __repr__(self):
        return (f"Task(id={self.id}, description='{self.description}', completed={self.completed}, "
                f"created={self.created}, priority={self.priority}, tags={self.tags}, due_date={self.due_date})")

    def __str__(self):
        status = "X" if self.completed else " "
        priority_indicator = self.priority[0].upper()  # Use first letter of priority
        tags_str = f" [{', '.join(self.tags)}]" if self.tags else ""
        due_str = f" (due: {self.due_date})" if self.due_date else ""
        return f"[{self.id}] [{status}] [{priority_indicator}] {self.description}{tags_str}{due_str}"

    def to_dict(self):
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed,
            "created": self.created.isoformat(),
            "priority": self.priority,
            "tags": self.tags,
            "due_date": self.due_date
        }