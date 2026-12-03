from fastapi import FastAPI,HTTPException
from exception import http_exception_handler,global_exception_handler
from routers import todos

app = FastAPI()

app.include_router(todos.router)

app.add_exception_handler(HTTPException,http_exception_handler)
app.add_exception_handler(Exception,global_exception_handler)

@app.get('/')
def root():
    return{'message':'API is running'}