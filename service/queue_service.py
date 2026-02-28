from repository.queue_repository import queue_repository
from repository.backlog_repository import backlog_repository

class QueueService:

    # enqueue usando id de task existente
    def enqueue_task(self, task_id: str):

        task = backlog_repository.get_by_id(task_id)

        if not task:
            return None

        queue_repository.enqueue(task)

        return task

    def dequeue_task(self):
        return queue_repository.dequeue()

    def peek_task(self):
        return queue_repository.peek()

queue_service = QueueService()