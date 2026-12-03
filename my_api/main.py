from fastapi import FastAPI, HTTPException
from routers import todos
from exceptions import http_exception_handler, global_exception_handler

app = FastAPI(title="My First API - 企业级结构")

# 1. 注册路由（把子路由挂载到主应用上）
app.include_router(todos.router)

# 2. 注册全局异常处理器
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

# 3. 根路径测试
@app.get("/")
def root():
    return {"message": "API is running!"}
    
