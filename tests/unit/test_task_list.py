"""
Unit tests for the TaskList model.
"""
import pytest
from datetime import datetime
from src.models.task import Task
from src.models.task_list import TaskList


class TestTaskList:
    
    def test_initial_count(self):
        """Test that a new TaskList has zero tasks."""
        task_list = TaskList()
        
        assert task_list.count == 0
    
    def test_add_task(self):
        """Test adding a task to the TaskList."""
        task_list = TaskList()
        task = Task(1, "Test task")
        
        task_list.add(task)
        
        assert task_list.count == 1
        assert task_list.get_all()[0] == task
    
    def test_remove_task_exists(self):
        """Test removing an existing task from the TaskList."""
        task_list = TaskList()
        task = Task(1, "Test task")
        task_list.add(task)
        
        result = task_list.remove(1)
        
        assert result is True
        assert task_list.count == 0
    
    def test_remove_task_not_exists(self):
        """Test removing a non-existing task from the TaskList."""
        task_list = TaskList()
        
        result = task_list.remove(999)
        
        assert result is False
        assert task_list.count == 0
    
    def test_update_task_exists(self):
        """Test updating an existing task in the TaskList."""
        task_list = TaskList()
        task = Task(1, "Old description")
        task_list.add(task)
        
        result = task_list.update(1, "New description")
        
        assert result is True
        assert task_list.get_by_id(1).description == "New description"
    
    def test_update_task_not_exists(self):
        """Test updating a non-existing task in the TaskList."""
        task_list = TaskList()
        
        result = task_list.update(999, "New description")
        
        assert result is False
    
    def test_toggle_task_exists(self):
        """Test toggling an existing task in the TaskList."""
        task_list = TaskList()
        task = Task(1, "Test task", completed=False)
        task_list.add(task)
        
        result = task_list.toggle(1)
        
        assert result is True
        assert task_list.get_by_id(1).completed is True
    
    def test_toggle_task_not_exists(self):
        """Test toggling a non-existing task in the TaskList."""
        task_list = TaskList()
        
        result = task_list.toggle(999)
        
        assert result is False
    
    def test_get_all_tasks(self):
        """Test getting all tasks from the TaskList."""
        task_list = TaskList()
        task1 = Task(1, "Task 1")
        task2 = Task(2, "Task 2")
        task_list.add(task1)
        task_list.add(task2)
        
        all_tasks = task_list.get_all()
        
        assert len(all_tasks) == 2
        assert task1 in all_tasks
        assert task2 in all_tasks
    
    def test_get_by_id_exists(self):
        """Test getting an existing task by ID from the TaskList."""
        task_list = TaskList()
        task = Task(1, "Test task")
        task_list.add(task)
        
        result = task_list.get_by_id(1)
        
        assert result == task
    
    def test_get_by_id_not_exists(self):
        """Test getting a non-existing task by ID from the TaskList."""
        task_list = TaskList()
        
        result = task_list.get_by_id(999)
        
        assert result is None