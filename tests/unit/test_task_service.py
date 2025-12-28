"""
Unit tests for the enhanced TaskService with Phase II features.
Tests include priority, tags, search, filter, and sort functionality.
"""
import pytest
from src.models.task import Task
from src.services.task_service import TaskService


class TestTaskServicePhaseII:
    """Test class for Phase II enhanced TaskService functionality."""

    def setup_method(self):
        """Set up a fresh TaskService instance for each test."""
        self.service = TaskService()

    def test_add_task_with_priority(self):
        """Test adding a task with priority."""
        success, message, task = self.service.add_task("Test task", priority="High")
        assert success is True
        assert task.priority == "High"
        assert task.description == "Test task"

    def test_add_task_with_tags(self):
        """Test adding a task with tags."""
        success, message, task = self.service.add_task("Test task", tags=["work", "urgent"])
        assert success is True
        assert "work" in task.tags
        assert "urgent" in task.tags
        assert task.description == "Test task"

    def test_add_task_with_due_date(self):
        """Test adding a task with due date."""
        success, message, task = self.service.add_task("Test task", due_date="2025-12-31")
        assert success is True
        assert task.due_date == "2025-12-31"
        assert task.description == "Test task"

    def test_update_task_with_priority(self):
        """Test updating a task with priority."""
        success, message, task = self.service.add_task("Test task")
        assert success is True
        original_id = task.id

        success, message = self.service.update_task(original_id, new_priority="High")
        assert success is True

        updated_task = self.service.get_task_by_id(original_id)
        assert updated_task.priority == "High"

    def test_update_task_with_tags(self):
        """Test updating a task with tags."""
        success, message, task = self.service.add_task("Test task")
        assert success is True
        original_id = task.id

        success, message = self.service.update_task(original_id, new_tags=["work", "important"])
        assert success is True

        updated_task = self.service.get_task_by_id(original_id)
        assert "work" in updated_task.tags
        assert "important" in updated_task.tags

    def test_update_task_with_due_date(self):
        """Test updating a task with due date."""
        success, message, task = self.service.add_task("Test task")
        assert success is True
        original_id = task.id

        success, message = self.service.update_task(original_id, new_due_date="2025-12-31")
        assert success is True

        updated_task = self.service.get_task_by_id(original_id)
        assert updated_task.due_date == "2025-12-31"

    def test_search_tasks_by_keyword(self):
        """Test searching tasks by keyword."""
        # Add some tasks with different content
        self.service.add_task("Buy groceries", tags=["shopping"])
        self.service.add_task("Finish project documentation", tags=["work"])
        self.service.add_task("Walk the dog", tags=["personal"])
        self.service.add_task("Prepare for meeting", tags=["work"])

        # Search for "project"
        results = self.service.search_tasks("project")
        assert len(results) == 1
        assert "project" in results[0].description.lower()

        # Search for "work" (should match both tag and description)
        results = self.service.search_tasks("work")
        assert len(results) >= 1  # At least one task contains "work"

    def test_filter_tasks_by_status(self):
        """Test filtering tasks by completion status."""
        # Add tasks with different completion statuses
        self.service.add_task("Incomplete task 1")
        self.service.add_task("Incomplete task 2")
        success, msg, completed_task = self.service.add_task("Completed task")
        self.service.toggle_task_status(completed_task.id)

        # Filter for completed tasks
        completed_tasks = self.service.filter_tasks({"status": "completed"})
        assert len(completed_tasks) == 1
        assert completed_tasks[0].completed is True

        # Filter for incomplete tasks
        incomplete_tasks = self.service.filter_tasks({"status": "incomplete"})
        assert len(incomplete_tasks) == 2
        assert all(task.completed is False for task in incomplete_tasks)

    def test_filter_tasks_by_priority(self):
        """Test filtering tasks by priority."""
        # Add tasks with different priorities
        self.service.add_task("Low priority task", priority="Low")
        self.service.add_task("High priority task", priority="High")
        self.service.add_task("Medium priority task", priority="Medium")

        # Filter for high priority tasks
        high_priority_tasks = self.service.filter_tasks({"priority": "High"})
        assert len(high_priority_tasks) == 1
        assert high_priority_tasks[0].priority == "High"

    def test_filter_tasks_by_tags(self):
        """Test filtering tasks by tags."""
        # Add tasks with different tags
        self.service.add_task("Work task", tags=["work"])
        self.service.add_task("Home task", tags=["home"])
        self.service.add_task("Both tags", tags=["work", "home"])
        self.service.add_task("Personal task", tags=["personal"])

        # Filter for tasks with "work" tag
        work_tasks = self.service.filter_tasks({"tags": ["work"]})
        assert len(work_tasks) == 2  # Both "Work task" and "Both tags" should match
        assert all("work" in task.tags for task in work_tasks)

    def test_sort_tasks_by_priority(self):
        """Test sorting tasks by priority."""
        # Add tasks with different priorities
        self.service.add_task("Medium priority", priority="Medium")
        self.service.add_task("Low priority", priority="Low")
        self.service.add_task("High priority", priority="High")

        # Sort by priority (High first)
        sorted_tasks = self.service.sort_tasks("priority")
        assert sorted_tasks[0].priority == "High"
        assert sorted_tasks[-1].priority == "Low"

    def test_sort_tasks_by_description(self):
        """Test sorting tasks alphabetically by description."""
        # Add tasks with different descriptions
        self.service.add_task("Zebra task")
        self.service.add_task("Alpha task")
        self.service.add_task("Mango task")

        # Sort alphabetically by description
        sorted_tasks = self.service.sort_tasks("description")
        descriptions = [task.description for task in sorted_tasks]
        assert descriptions == sorted(descriptions)

    def test_combined_filter_and_sort(self):
        """Test combining filtering and sorting."""
        # Add tasks with different attributes
        self.service.add_task("High priority work task", priority="High", tags=["work"])
        self.service.add_task("Low priority work task", priority="Low", tags=["work"])
        self.service.add_task("Medium priority home task", priority="Medium", tags=["home"])
        self.service.add_task("High priority personal task", priority="High", tags=["personal"])

        # Filter for work tasks and sort by priority
        filtered_sorted = self.service.filter_and_sort_tasks(
            filters={"tags": ["work"]},
            sort_by="priority"
        )
        assert len(filtered_sorted) == 2
        # Should be sorted with high priority first
        assert filtered_sorted[0].priority == "High"
        assert filtered_sorted[1].priority == "Low"

    def test_validation_for_priority(self):
        """Test validation for priority values."""
        success, message, task = self.service.add_task("Test task", priority="Invalid")
        assert success is False
        assert "priority" in message.lower()

    def test_validation_for_tags(self):
        """Test validation for tags format."""
        success, message, task = self.service.add_task("Test task", tags="invalid_tags")
        assert success is False
        assert "tags" in message.lower()

    def test_validation_for_due_date(self):
        """Test validation for due date format."""
        success, message, task = self.service.add_task("Test task", due_date="invalid_date")
        assert success is False
        assert "due date" in message.lower()

    def test_backward_compatibility(self):
        """Test that Phase I functionality still works."""
        # Add a basic task (Phase I functionality)
        success, message, task = self.service.add_task("Basic task")
        assert success is True
        assert task.description == "Basic task"
        assert task.completed is False  # Default value

        # Toggle completion status (Phase I functionality)
        success, message = self.service.toggle_task_status(task.id)
        assert success is True
        assert task.completed is True

        # Update task (Phase I functionality)
        success, message = self.service.update_task(task.id, "Updated basic task")
        assert success is True
        assert task.description == "Updated basic task"

        # Delete task (Phase I functionality)
        success, message = self.service.delete_task(task.id)
        assert success is True
        assert len(self.service.get_all_tasks()) == 0