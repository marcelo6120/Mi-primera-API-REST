from datetime import datetime

class Action:

    def __init__(self, description: str):
        self.description = description
        self.createdAt = datetime.now()

    def to_dict(self):
        return {
            "description": self.description,
            "createdAt": self.createdAt.isoformat()
        }