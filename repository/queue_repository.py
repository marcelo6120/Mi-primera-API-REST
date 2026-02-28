from model.task import Task

class QueueRepository:

    def __init__(self):
        self.queue = []  # esta es la COLA

    # ENQUEUE
    def enqueue(self, task: Task):
        self.queue.append(task)

    # DEQUEUE
    def dequeue(self):
        if len(self.queue) == 0:
            return None
        return self.queue.pop(0)

    # PEEK / FRONT
    def peek(self):
        if len(self.queue) == 0:
            return None
        return self.queue[0]

queue_repository = QueueRepository()