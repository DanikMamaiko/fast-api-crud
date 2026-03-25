from pydantic import BaseModel, ConfigDict, Field

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="Название задачи")
    description: str | None = Field(default=None, max_length=2000)
    is_done: bool = False


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    is_done: bool | None = None


class TaskResponse(TaskBase):
    id: int

    model_config = ConfigDict(from_attributes=True)