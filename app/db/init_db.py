from app.db.base import Base
from app.db.session import engine

# Импорт моделей обязателен, чтобы SQLAlchemy увидел таблицы
from app.models.task import Task

def init_db() -> None:
    Base.metadata.create_all(bind=engine)

