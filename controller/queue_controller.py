from fastapi import APIRouter, HTTPException
from service.queue_service import queue_service

router = APIRouter(prefix="/queue")

# ENQUEUE
@router.post("", status_code=201)
def enqueue_task(body: dict):

    if "task_id" not in body:
        raise HTTPException(status_code=400, detail="task_id requerido")

    task = queue_service.enqueue_task(body["task_id"])

    if not task:
        raise HTTPException(status_code=404, detail="Task no encontrada")

    return task.to_dict()


# PEEK
@router.get("/next", status_code=200)
def peek_task():

    task = queue_service.peek_task()

    if not task:
        raise HTTPException(status_code=404, detail="Queue vacía")

    return task.to_dict()


# DEQUEUE
@router.delete("", status_code=200)
def dequeue_task():

    task = queue_service.dequeue_task()

    if not task:
        raise HTTPException(status_code=404, detail="Queue vacía")

    return task.to_dict()