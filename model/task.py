from datetime import datetime
import uuid

class Task:
    def __init__(self, title: str):
        self.id = str(uuid.uuid4())
        self.title = title
        self.createdAt = datetime.now()

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "createdAt": self.createdAt.isoformat()
        }