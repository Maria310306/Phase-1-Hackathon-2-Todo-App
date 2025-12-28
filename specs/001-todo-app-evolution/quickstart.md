# Quickstart Guide: Todo Project Evolution Phase I

## Prerequisites
- Python 3.8 or higher installed on your system

## Running the Application

1. Navigate to the project directory:
   ```bash
   cd [project-root]
   ```

2. Run the main application file:
   ```bash
   python main.py
   ```

## Using the Application

Once the application starts, you'll see a menu with the following options:

1. **Add Task** - Enter a new task description
2. **View Tasks** - See all tasks with their completion status
3. **Mark Complete** - Toggle a task's completion status
4. **Update Task** - Change a task's description
5. **Delete Task** - Remove a task from your list
6. **Exit** - Close the application

## Example Usage Flow

1. Select "Add Task" and enter "Buy groceries"
2. Select "View Tasks" to see your task list
3. Select "Mark Complete" and choose task #1 to mark it complete
4. Select "View Tasks" again to see the updated status
5. Select "Exit" when finished

## Important Notes

- All tasks are stored in memory only and will be lost when the application closes
- Task IDs are assigned automatically and increment with each new task
- You can only perform operations on tasks that exist in the list