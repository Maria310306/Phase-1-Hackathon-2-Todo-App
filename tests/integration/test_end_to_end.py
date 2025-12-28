"""
Integration tests for the todo application end-to-end functionality.
"""
import pytest
from src.services.task_service import TaskService


class TestEndToEnd:

    def test_add_task_end_to_end(self):
        """Test the complete flow of adding a task."""
        service = TaskService()

        # Add a task
        success, message, task = service.add_task("Buy groceries")

        # Verify the task was added successfully
        assert success is True
        assert message == "Task added successfully"
        assert task is not None
        assert task.id == 1
        assert task.description == "Buy groceries"
        assert task.completed is False

        # Verify the task exists in the task list
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0] == task

        # Verify the task count is correct
        assert service.task_list.count == 1

    def test_add_multiple_tasks_end_to_end(self):
        """Test adding multiple tasks and verifying they all exist."""
        service = TaskService()

        # Add multiple tasks
        success1, msg1, task1 = service.add_task("Task 1")
        success2, msg2, task2 = service.add_task("Task 2")
        success3, msg3, task3 = service.add_task("Task 3")

        # Verify all tasks were added successfully
        assert all([success1, success2, success3])
        assert all([task is not None for task in [task1, task2, task3]])

        # Verify all tasks exist in the task list
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 3

        # Verify each task has a unique ID
        task_ids = [task.id for task in all_tasks]
        assert len(set(task_ids)) == 3  # All IDs should be unique
        assert task_ids == [1, 2, 3]  # IDs should be sequential

        # Verify the task count is correct
        assert service.task_list.count == 3

    def test_add_task_invalid_input_end_to_end(self):
        """Test that invalid input is properly rejected when adding a task."""
        service = TaskService()

        # Try to add a task with empty description
        success, message, task = service.add_task("")

        # Verify the task was not added
        assert success is False
        assert task is None
        assert "cannot be empty" in message

        # Verify the task list is still empty
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 0
        assert service.task_list.count == 0

    def test_view_tasks_end_to_end(self):
        """Test the complete flow of viewing tasks."""
        service = TaskService()

        # Add some tasks
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        # Get all tasks
        all_tasks = service.get_all_tasks()

        # Verify we have 3 tasks
        assert len(all_tasks) == 3

        # Verify each task exists and has correct properties
        descriptions = [task.description for task in all_tasks]
        assert "Task 1" in descriptions
        assert "Task 2" in descriptions
        assert "Task 3" in descriptions

        # Verify all tasks are initially incomplete
        for task in all_tasks:
            assert task.completed is False

    def test_mark_task_complete_end_to_end(self):
        """Test the complete flow of marking a task as complete."""
        service = TaskService()

        # Add a task
        service.add_task("Complete this task")

        # Verify the task is initially incomplete
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].completed is False

        # Toggle the task status to mark it complete
        success, message = service.toggle_task_status(1)
        assert success is True
        assert "Task 1 status toggled successfully" in message

        # Verify the task is now complete
        task = service.task_list.get_by_id(1)
        assert task is not None
        assert task.completed is True

        # Toggle the task status again to mark it incomplete
        success, message = service.toggle_task_status(1)
        assert success is True
        assert "Task 1 status toggled successfully" in message

        # Verify the task is now incomplete again
        task = service.task_list.get_by_id(1)
        assert task is not None
        assert task.completed is False

    def test_mark_task_complete_not_exists_end_to_end(self):
        """Test attempting to mark a non-existent task as complete."""
        service = TaskService()

        # Try to toggle a task that doesn't exist
        success, message = service.toggle_task_status(999)
        assert success is False
        assert "does not exist" in message

    def test_update_task_end_to_end(self):
        """Test the complete flow of updating a task."""
        service = TaskService()

        # Add a task
        service.add_task("Old description")

        # Verify the task exists with the original description
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].description == "Old description"

        # Update the task description
        success, message = service.update_task(1, "New description")
        assert success is True
        assert "Task 1 updated successfully" in message

        # Verify the task has the new description
        task = service.task_list.get_by_id(1)
        assert task is not None
        assert task.description == "New description"

    def test_update_task_invalid_input_end_to_end(self):
        """Test attempting to update a task with invalid input."""
        service = TaskService()

        # Add a task
        service.add_task("Test task")

        # Try to update the task with an empty description
        success, message = service.update_task(1, "")
        assert success is False
        assert "cannot be empty" in message

        # Verify the original description remains unchanged
        task = service.task_list.get_by_id(1)
        assert task is not None
        assert task.description == "Test task"

    def test_update_task_not_exists_end_to_end(self):
        """Test attempting to update a non-existent task."""
        service = TaskService()

        # Try to update a task that doesn't exist
        success, message = service.update_task(999, "New description")
        assert success is False
        assert "does not exist" in message

    def test_delete_task_end_to_end(self):
        """Test the complete flow of deleting a task."""
        service = TaskService()

        # Add multiple tasks
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        # Verify all tasks exist
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 3

        # Delete one task
        success, message = service.delete_task(2)
        assert success is True
        assert "Task 2 deleted successfully" in message

        # Verify the task list is updated
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 2

        # Verify the correct task was deleted
        descriptions = [task.description for task in all_tasks]
        assert "Task 1" in descriptions
        assert "Task 3" in descriptions
        assert "Task 2" not in descriptions

        # Verify the task count is correct
        assert service.task_list.count == 2

    def test_delete_task_not_exists_end_to_end(self):
        """Test attempting to delete a non-existent task."""
        service = TaskService()

        # Add one task
        service.add_task("Task 1")

        # Try to delete a task that doesn't exist
        success, message = service.delete_task(999)
        assert success is False
        assert "does not exist" in message

        # Verify the existing task is still there
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].description == "Task 1"