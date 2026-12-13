from my_api.database import get_db
from my_api.dependencies import get_current_user
from fastapi import APIRouter, Depends, HTTPException
from my_api.models import TodoModel
from my_api.schemas import TodoCreate, TodoResponse
from sqlalchemy.orm import Session

router = APIRouter(prefix="/todos", tags=["todo管理"])


# 新增数据
@router.post("", response_model=TodoResponse, status_code=201)
def post(
    todo: TodoCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)
):
    if not todo.title.strip():
        raise HTTPException(status_code=400, detail="标题不能为空")

    new_todo = TodoModel(title=todo.title, completed=todo.completed, priority=todo.priority)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo


# 数据库全量查询
@router.get("", response_model=list[TodoResponse])
def get(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return db.query(TodoModel).all()


# 单条查询
@router.get("/{todo_id}", response_model=TodoResponse)
def only_get(
    todo_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)
):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


# 修改
@router.put("/{todo_id}", response_model=TodoResponse)
def update(
    todo_id: int,
    todo: TodoCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    old_todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not old_todo:
        raise HTTPException(status_code=404, detail="todo not found")

    old_todo.title = todo.title
    old_todo.completed = todo.completed
    old_todo.priority = todo.priority
    db.commit()
    db.refresh(old_todo)
    return old_todo


# 删除
@router.delete("/{todo_id}")
def delete(
    todo_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)
):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="todo not found")
    db.delete(todo)
    db.commit()
    return "Deleted Successfully"
