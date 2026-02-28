from fastapi import APIRouter, HTTPException
from service.backlog_service import backlog_service

router = APIRouter(prefix="/backlog/tasks")

@router.post("", status_code=201)
def create_task(body: dict):
    if "title" not in body:
        raise HTTPException(status_code=400, detail="title requerido")

    task = backlog_service.create_task(body["title"])
    return task.to_dict()


@router.get("", status_code=200)
def get_tasks():
    tasks = backlog_service.get_tasks()
    return [task.to_dict() for task in tasks]


@router.get("/{task_id}", status_code=200)
def get_task(task_id: str):
    task = backlog_service.get_task(task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task no encontrada")

    return task.to_dict()


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: str):
    success = backlog_service.delete_task(task_id)

    if not success:
        raise HTTPException(status_code=404, detail="Task no encontrada")