"""
Unit tests for the Task model.
"""
import pytest
from datetime import datetime
from src.models.task import Task


class TestTask:

    def test_task_initialization(self):
        """Test that a Task is initialized correctly."""
        task_id = 1
        description = "Test task"
        completed = False
        created = datetime(2023, 1, 1)
        priority = "High"
        tags = ["work", "important"]
        due_date = "2023-12-31"

        task = Task(task_id, description, completed, created, priority, tags, due_date)

        assert task.id == task_id
        assert task.description == description
        assert task.completed == completed
        assert task.created == created
        assert task.priority == priority
        assert task.tags == tags
        assert task.due_date == due_date

    def test_task_default_values(self):
        """Test that a Task is initialized with default values."""
        task = Task(1, "Test task")

        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed == False
        assert isinstance(task.created, datetime)
        assert task.priority == "Medium"  # Default priority
        assert task.tags == []  # Default tags list
        assert task.due_date is None  # Default due date

    def test_task_repr(self):
        """Test the string representation of a Task."""
        task = Task(1, "Test task", True, datetime(2023, 1, 1))
        # The repr now includes priority, tags, and due_date
        expected_contains = "Task(id=1, description='Test task', completed=True"

        assert "id=1" in repr(task)
        assert "description='Test task'" in repr(task)
        assert "completed=True" in repr(task)
        assert "priority=Medium" in repr(task)  # Default priority
        assert "tags=[]" in repr(task)  # Default tags
        assert "due_date=None" in repr(task)  # Default due date

    def test_task_str(self):
        """Test the formatted string representation of a Task."""
        # Create tasks with default priority (Medium)
        completed_task = Task(1, "Completed task", True, datetime(2023, 1, 1))
        incomplete_task = Task(2, "Incomplete task", False, datetime(2023, 1, 1))

        # The string format now includes priority indicator and tags/due_date if present
        assert "[1] [X] [M]" in str(completed_task)  # Medium priority indicator
        assert "Completed task" in str(completed_task)
        assert "[2] [ ] [M]" in str(incomplete_task)  # Medium priority indicator
        assert "Incomplete task" in str(incomplete_task)

        # Test with high priority
        high_priority_task = Task(3, "High priority task", False, datetime(2023, 1, 1), priority="High")
        assert "[3] [ ] [H]" in str(high_priority_task)  # High priority indicator

    def test_task_to_dict(self):
        """Test converting a Task to dictionary."""
        task = Task(1, "Test task", True, datetime(2023, 1, 1))
        result = task.to_dict()

        assert result["id"] == 1
        assert result["description"] == "Test task"
        assert result["completed"] == True
        assert result["priority"] == "Medium"  # Default priority
        assert result["tags"] == []  # Default tags
        assert result["due_date"] is None  # Default due date
        assert result["created"].startswith("2023-01-01T00:00:00")  # The time portion might have microseconds