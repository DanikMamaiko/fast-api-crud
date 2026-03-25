from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

class TaskRepository:
    def create(self, db: Session, task_in: TaskCreate) -> Task:
        task = Task(**task_in.model_dump())
        db.add(task)
        db.commit()
        db.refresh(task)
        return task

    def get_all(self, db: Session) -> list[Task]:
        stmt = select(Task).order_by(Task.id)
        return list(db.scalars(stmt).all())