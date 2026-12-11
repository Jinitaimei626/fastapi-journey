from pydantic import BaseModel


class TodoCreate(BaseModel):
    title: str
    completed: bool = False
    priority: str = "medium"


class TodoResponse(TodoCreate):
    todo_id: int
