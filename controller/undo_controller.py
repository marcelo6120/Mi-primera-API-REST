from fastapi import APIRouter, HTTPException
from service.undo_service import undo_service

router = APIRouter(prefix="/undo")

# PUSH
@router.post("", status_code=201)
def push_action(body: dict):

    if "description" not in body:
        raise HTTPException(status_code=400, detail="description requerida")

    action = undo_service.push_action(body["description"])
    return action.to_dict()


# PEEK
@router.get("/peek", status_code=200)
def peek_action():

    action = undo_service.peek_action()

    if not action:
        raise HTTPException(status_code=404, detail="No hay acciones")

    return action.to_dict()


# POP
@router.delete("", status_code=200)
def pop_action():

    action = undo_service.pop_action()

    if not action:
        raise HTTPException(status_code=404, detail="No hay acciones")

    return action.to_dict()