from pydantic import BaseModel, ConfigDict, Field


class TodoCreate(BaseModel):
    title: str
    completed: bool = False
    priority: str = "medium"


class TodoResponse(TodoCreate):
    todo_id: int = Field(validation_alias="id", serialization_alias="todo_id")

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    model_config = ConfigDict(from_attributes=True)


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str
