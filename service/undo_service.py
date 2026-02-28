from repository.undo_repository import undo_repository
from model.action import Action

class UndoService:

    def push_action(self, description: str):
        action = Action(description)
        undo_repository.push(action)
        return action

    def pop_action(self):
        return undo_repository.pop()

    def peek_action(self):
        return undo_repository.peek()

undo_service = UndoService()