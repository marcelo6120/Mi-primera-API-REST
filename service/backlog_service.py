from repository.backlog_repository import backlog_repository
from model.task import Task

class BacklogService:

    def create_task(self, title: str):
        task = Task(title)
        backlog_repository.add(task)
        return task

    def get_tasks(self):
        return backlog_repository.get_all()

    def get_task(self, task_id: str):
        return backlog_repository.get_by_id(task_id)

    def delete_task(self, task_id: str):
        return backlog_repository.delete(task_id)

backlog_service = BacklogService()