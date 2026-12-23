from task import Task

class TaskManager:

    def __init__(self):
        self.tasks = []
        self.task_id = 1

    # Add Task
    def add_task(self):
        name = input("Enter task name: ")
        priority = input("Enter priority (High/Medium/Low): ")
        due_date = input("Enter due date (DD-MM-YYYY): ")

        task = Task(self.task_id, name, priority, due_date)

        self.tasks.append(task)
        self.task_id += 1

        print("Task added successfully!")

    # List Tasks
    def list_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for task in self.tasks:
            print("\nTask ID:", task.task_id)
            print("Name:", task.name)
            print("Priority:", task.priority)
            print("Due Date:", task.due_date)
            print("Status:", task.status)

    # Mark Complete
    def complete_task(self):
        task_id = int(input("Enter task ID: "))

        for task in self.tasks:
            if task.task_id == task_id:
                task.status = "Completed"
                print("Task completed!")
                return

        print("Task not found.")

    # Delete Task
    def delete_task(self):
        task_id = int(input("Enter task ID: "))

        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                print("Task deleted!")
                return

        print("Task not found.")

    # Search Task
    def search_task(self):
        name = input("Enter task name to search: ").lower()

        for task in self.tasks:
            if name in task.name.lower():
                print(task.task_id, task.name, task.status)
                return

        print("Task not found.")