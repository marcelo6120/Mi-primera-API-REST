from model.action import Action

class UndoRepository:

    def __init__(self):
        self.stack = []  # esta es la PILA

    # PUSH
    def push(self, action: Action):
        self.stack.append(action)

    # POP
    def pop(self):
        if len(self.stack) == 0:
            return None
        return self.stack.pop()

    # PEEK
    def peek(self):
        if len(self.stack) == 0:
            return None
        return self.stack[-1]

undo_repository = UndoRepository()