from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel
from typing import List

app = FastAPI()

class TodoCreate(BaseModel):
    title: str
    completed: bool = False
    priority: str = 'medium'

class TodoResponse(TodoCreate):
    todo_id: int

fake_db: List[TodoResponse] = []
current_id = 1
#新增数据
@app.post('/todos',response_model = TodoResponse,status_code = 201)
def post(todo:TodoCreate):
    if not todo.title.strip():
        raise HTTPException(status_code=400,detail='标题不能为空')
    global current_id
    new_todo = TodoResponse(todo_id = current_id,**todo.model_dump())
    fake_db.append(new_todo)
    current_id += 1
    return new_todo
#数据库全量查询
@app.get('/todos',response_model = List[TodoResponse])
def get():
    return fake_db
#单条查询
@app.get('/todos/{todo_id}',response_model=TodoResponse)
def only_get(todo_id:int):
    for index,item in enumerate(fake_db):
            if item.todo_id == todo_id:
                return fake_db[index]
    raise HTTPException(status_code=404,detail='Todo not found')
#修改
@app.put('/todos/{todo_id}',response_model = TodoResponse)
def update(todo_id:int,todo:TodoCreate):
    for index,update_todo in enumerate(fake_db):
        if update_todo.todo_id == todo_id:
            new_todo = TodoResponse(todo_id=todo_id,**todo.model_dump())
            fake_db[index] = new_todo
            return fake_db[index]
    raise HTTPException(status_code = 404,detail = 'todo not found')
#删除
@app.delete('/todos/{todo_id}')
def delete(todo_id:int):
    for index,item in enumerate(fake_db):
        if item.todo_id == todo_id:
            fake_db.pop(index)
            return 'Deleted Successfully'
    raise HTTPException(status_code = 404,detail = 'todo not found')


    
