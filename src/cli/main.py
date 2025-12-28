"""
Main console interface for the todo application.
"""
import sys
import os

# Add the project root directory to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.services.task_service import TaskService


class TodoApp:

    def __init__(self):
        self.service = TaskService()

    def run(self):

        print("Welcome to the Todo Application!")

        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.mark_complete()
            elif choice == "4":
                self.update_task()
            elif choice == "5":
                self.delete_task()
            elif choice == "6":
                self.search_tasks()
            elif choice == "7":
                self.filter_tasks()
            elif choice == "8":
                self.sort_tasks()
            elif choice == "9":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1-9.")

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n--- Todo Application ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Complete")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Search Tasks")
        print("7. Filter Tasks")
        print("8. Sort Tasks")
        print("9. Exit")
        print("------------------------")

    def add_task(self):
        """
        Add a new task to the list.
        """
        description = input("Enter task description: ").strip()

        # Get priority from user
        priority = self.get_priority_input()
        if priority is None:
            return  # User cancelled or entered invalid input

        # Get tags from user
        tags = self.get_tags_input()
        if tags is None:
            return  # User cancelled or entered invalid input

        # Get due date from user
        due_date = self.get_due_date_input()
        if due_date is None:
            return  # User cancelled or entered invalid input

        success, message, task = self.service.add_task(description, priority=priority, tags=tags, due_date=due_date)

        if success:
            print(f"Task added: {task}")
        else:
            print(f"Error: {message}")

    def get_priority_input(self):
        """
        Get priority input from user.
        """
        while True:
            priority_input = input("Enter priority (High/Medium/Low) [default: Medium]: ").strip()

            if not priority_input:
                return "Medium"  # Default priority

            priority = priority_input.capitalize()
            if priority in ["High", "Medium", "Low"]:
                return priority
            else:
                print("Invalid priority. Please enter 'High', 'Medium', or 'Low'.")

    def get_tags_input(self):
        """
        Get tags input from user.
        """
        tags_input = input("Enter tags (comma-separated) [optional]: ").strip()

        if not tags_input:
            return []  # Return empty list if no tags provided

        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        return tags

    def get_due_date_input(self):
        """
        Get due date input from user in YYYY-MM-DD format.
        """
        due_date_input = input("Enter due date (YYYY-MM-DD) [optional]: ").strip()

        if not due_date_input:
            return None  # Return None if no due date provided

        # Validate date format
        import re
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', due_date_input):
            print("Invalid date format. Please use YYYY-MM-DD format.")
            return None

        return due_date_input

    def view_tasks(self):
        """
        View all tasks in the list.
        """
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks in the list.")
        else:
            print("\n--- Task List ---")
            for task in tasks:
                print(task)

    def mark_complete(self):
        """
        Mark a task as complete or toggle its status.
        """
        if not self.service.get_all_tasks():
            print("No tasks in the list.")
            return

        try:
            task_id = int(input("Enter task ID to toggle: "))
            success, message = self.service.toggle_task_status(task_id)

            if success:
                print(message)
            else:
                print(f"Error: {message}")
        except ValueError:
            print("Invalid input. Please enter a valid task ID (number).")

    def update_task(self):
        """
        Update a task's attributes.
        """
        if not self.service.get_all_tasks():
            print("No tasks in the list.")
            return

        try:
            task_id = int(input("Enter task ID to update: "))
            task = self.service.get_task_by_id(task_id)
            if not task:
                print(f"Task with ID {task_id} does not exist.")
                return

            print(f"Current task: {task}")

            # Get new description
            new_description = input("Enter new description [press Enter to keep current]: ").strip()
            if not new_description:
                new_description = None  # Keep current description

            # Get new priority
            priority_input = input("Enter new priority (High/Medium/Low) [press Enter to keep current]: ").strip()
            if not priority_input:
                new_priority = None  # Keep current priority
            else:
                new_priority = priority_input.capitalize()
                if new_priority not in ["High", "Medium", "Low"]:
                    print("Invalid priority. Keeping current priority.")
                    new_priority = None

            # Get new tags
            tags_input = input("Enter new tags (comma-separated) [press Enter to keep current]: ").strip()
            if not tags_input:
                new_tags = None  # Keep current tags
            else:
                new_tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

            # Get new due date
            due_date_input = input("Enter new due date (YYYY-MM-DD) [press Enter to keep current]: ").strip()
            if not due_date_input:
                new_due_date = None  # Keep current due date
            else:
                import re
                if not re.match(r'^\d{4}-\d{2}-\d{2}$', due_date_input):
                    print("Invalid date format. Keeping current due date.")
                    new_due_date = None
                else:
                    new_due_date = due_date_input

            success, message = self.service.update_task(
                task_id,
                new_description=new_description,
                new_priority=new_priority,
                new_tags=new_tags,
                new_due_date=new_due_date
            )

            if success:
                print(message)
            else:
                print(f"Error: {message}")
        except ValueError:
            print("Invalid input. Please enter a valid task ID (number).")

    def delete_task(self):
        """
        Delete a task from the list.
        """
        if not self.service.get_all_tasks():
            print("No tasks in the list.")
            return

        try:
            task_id = int(input("Enter task ID to delete: "))
            success, message = self.service.delete_task(task_id)

            if success:
                print(message)
            else:
                print(f"Error: {message}")
        except ValueError:
            print("Invalid input. Please enter a valid task ID (number).")

    def search_tasks(self):
        """
        Search tasks by keyword.
        """
        keyword = input("Enter keyword to search: ").strip()

        if not keyword:
            print("No keyword provided.")
            return

        results = self.service.search_tasks(keyword)

        if not results:
            print("No tasks found matching the keyword.")
        else:
            print(f"\n--- Search Results for '{keyword}' ---")
            for task in results:
                print(task)

    def filter_tasks(self):
        """
        Filter tasks by various criteria.
        """
        print("Filter options:")
        print("1. By status (completed/incomplete)")
        print("2. By priority (High/Medium/Low)")
        print("3. By tags")
        print("4. By due date")
        print("5. Combined filters")

        choice = input("Select filter option (1-5): ").strip()

        filters = {}

        if choice == "1":
            status = input("Enter status (completed/incomplete): ").strip().lower()
            if status in ["completed", "incomplete"]:
                filters["status"] = status
            else:
                print("Invalid status. Please enter 'completed' or 'incomplete'.")
                return
        elif choice == "2":
            priority = input("Enter priority (High/Medium/Low): ").strip().capitalize()
            if priority in ["High", "Medium", "Low"]:
                filters["priority"] = priority
            else:
                print("Invalid priority. Please enter 'High', 'Medium', or 'Low'.")
                return
        elif choice == "3":
            tags_input = input("Enter tags to filter by (comma-separated): ").strip()
            if tags_input:
                tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
                filters["tags"] = tags
            else:
                print("No tags provided.")
                return
        elif choice == "4":
            due_date = input("Enter due date (YYYY-MM-DD): ").strip()
            import re
            if re.match(r'^\d{4}-\d{2}-\d{2}$', due_date):
                filters["due_date"] = due_date
            else:
                print("Invalid date format. Please use YYYY-MM-DD format.")
                return
        elif choice == "5":
            # Get multiple filter criteria
            status = input("Enter status (completed/incomplete) [optional]: ").strip().lower()
            if status in ["completed", "incomplete"]:
                filters["status"] = status

            priority = input("Enter priority (High/Medium/Low) [optional]: ").strip().capitalize()
            if priority in ["High", "Medium", "Low"]:
                filters["priority"] = priority

            tags_input = input("Enter tags to filter by (comma-separated) [optional]: ").strip()
            if tags_input:
                tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
                filters["tags"] = tags

            due_date = input("Enter due date (YYYY-MM-DD) [optional]: ").strip()
            import re
            if re.match(r'^\d{4}-\d{2}-\d{2}$', due_date):
                filters["due_date"] = due_date
        else:
            print("Invalid choice.")
            return

        results = self.service.filter_tasks(filters)

        if not results:
            print("No tasks found matching the filter criteria.")
        else:
            print("\n--- Filter Results ---")
            for task in results:
                print(task)

    def sort_tasks(self):
        """
        Sort tasks by various criteria.
        """
        print("Sort options:")
        print("1. By priority")
        print("2. By due date")
        print("3. Alphabetically by description")

        choice = input("Select sort option (1-3): ").strip()

        sort_by = ""
        if choice == "1":
            sort_by = "priority"
        elif choice == "2":
            sort_by = "due_date"
        elif choice == "3":
            sort_by = "description"
        else:
            print("Invalid choice.")
            return

        order = input("Sort order (asc/desc) [default: asc]: ").strip().lower()
        if order not in ["asc", "desc"]:
            order = "asc"  # Default to ascending

        results = self.service.sort_tasks(sort_by, order)

        if not results:
            print("No tasks to sort.")
        else:
            print(f"\n--- Tasks sorted by {sort_by} ({order}) ---")
            for task in results:
                print(task)


def main():
    """
    Main function to start the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()