from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.service.task import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])
service = TaskService()

@router.post(
"",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_task(task_in: TaskCreate, db: Session = Depends(get_db)):
    return service.create_task(db, task_in)

@router.get(
    "",
    response_model=list[TaskResponse],
)
def list_tasks(db: Session = Depends(get_db)):
    return service.list_tasks(db)