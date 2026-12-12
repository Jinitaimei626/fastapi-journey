from database import Base, engine
from exception import global_exception_handler, http_exception_handler
from fastapi import FastAPI, HTTPException
from routers import todos, users

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(todos.router)
app.include_router(users.router)

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)


@app.get("/")
def root():
    return {"message": "API is running"}
