from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.task import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate

class TaskService:
    def __init__(self) -> None:
        self.repo = TaskRepository()

    def create_task(self, db: Session, task_in: TaskCreate):
        return self.repo.create(db, task_in)

    def list_tasks(self, db: Session):
        return self.repo.get_all(db)