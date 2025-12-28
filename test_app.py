#!/usr/bin/env python3
"""
Test script to verify the functionality of the todo application.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.services.task_service import TaskService


def test_app_functionality():
    """Test the core functionality of the todo application."""
    print("Testing Todo Application functionality...")
    
    # Create a service instance
    service = TaskService()
    
    # Test adding tasks
    print("\n1. Testing adding tasks:")
    success, msg, task = service.add_task("Buy groceries")
    print(f"   Added task: {task} - Success: {success}")
    
    success, msg, task = service.add_task("Walk the dog")
    print(f"   Added task: {task} - Success: {success}")
    
    success, msg, task = service.add_task("Finish report")
    print(f"   Added task: {task} - Success: {success}")
    
    # Test viewing tasks
    print("\n2. Testing viewing tasks:")
    tasks = service.get_all_tasks()
    print(f"   Total tasks: {len(tasks)}")
    for task in tasks:
        status = "X" if task.completed else " "
        print(f"   [{task.id}] [{status}] {task.description}")
    
    # Test toggling task status
    print("\n3. Testing toggling task status:")
    if tasks:
        task_id = tasks[0].id
        print(f"   Toggling task {task_id}...")
        success, msg = service.toggle_task_status(task_id)
        print(f"   Toggle result: {msg} - Success: {success}")
        
        # Check if status changed
        updated_task = service.get_all_tasks()[0]
        status = "X" if updated_task.completed else " "
        print(f"   Updated status: [{status}] {updated_task.description}")
    
    # Test updating task
    print("\n4. Testing updating task:")
    if tasks:
        task_id = tasks[0].id
        print(f"   Updating task {task_id}...")
        success, msg = service.update_task(task_id, "Buy groceries and cook dinner")
        print(f"   Update result: {msg} - Success: {success}")
        
        # Check if description changed
        updated_task = service.get_all_tasks()[0]
        print(f"   Updated description: {updated_task.description}")
    
    # Test deleting task
    print("\n5. Testing deleting task:")
    if tasks:
        task_id = tasks[0].id
        print(f"   Deleting task {task_id}...")
        success, msg = service.delete_task(task_id)
        print(f"   Delete result: {msg} - Success: {success}")
        
        # Check remaining tasks
        remaining_tasks = service.get_all_tasks()
        print(f"   Remaining tasks: {len(remaining_tasks)}")
    
    print("\n6. Testing validation:")
    # Test adding invalid task (empty description)
    success, msg, task = service.add_task("")
    print(f"   Adding empty task: Success: {success}, Message: {msg}")
    
    # Test adding invalid task (too long description)
    long_desc = "A" * 501  # More than 500 characters
    success, msg, task = service.add_task(long_desc)
    print(f"   Adding long task: Success: {success}, Message: {msg}")
    
    print("\nTodo Application functionality test completed!")


if __name__ == "__main__":
    test_app_functionality()