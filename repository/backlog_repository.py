from model.task import Task

class BacklogRepository:

    def __init__(self):
        self.tasks = []   # aquí vive la lista enlazada (simulada)

    def add(self, task: Task):
        self.tasks.append(task)

    def get_all(self):
        return self.tasks

    def get_by_id(self, task_id: str):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def delete(self, task_id: str):
        task = self.get_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

backlog_repository = BacklogRepository()