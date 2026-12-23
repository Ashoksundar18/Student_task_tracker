class Task:
    def __init__(self, task_id, name, priority, due_date):
        self.task_id = task_id
        self.name = name
        self.priority = priority
        self.due_date = due_date
        self.status = "Pending"