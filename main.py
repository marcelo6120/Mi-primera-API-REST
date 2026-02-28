from fastapi import FastAPI
from controller.backlog_controller import router as backlog_router
from controller.undo_controller import router as undo_router
from controller.queue_controller import router as queue_router

app = FastAPI(title="TaskFlow API")

app.include_router(backlog_router)
app.include_router(undo_router)
app.include_router(queue_router)

@app.get("/")
def root():
    return {"message": "TaskFlow API funcionando"}