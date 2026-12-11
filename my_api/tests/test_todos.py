import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import app
from database import Base, get_db
from models import TodoModel
import os

#创建测试数据库，防止数据库污染
TEST_DB_FILE = "./test.db"
SQLALCHEMY_DATABASE_URL = f"sqlite:///{TEST_DB_FILE}"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# 创建模拟客户端
Client = TestClient(app)

#每次跑测试前清空表，保证干净
@pytest.fixture(autouse=True)
def clean_db():
    # 测试开始前建表
    Base.metadata.create_all(bind=engine)
    yield
    # 测试结束后，删除所有表，并断开引擎
    Base.metadata.drop_all(bind=engine)
    engine.dispose()
    if os.path.exists(TEST_DB_FILE):
        os.remove(TEST_DB_FILE)

def test_create_and_get_todos():
    # 测试新增
    response = Client.post("/todos", json={"title": "自动化测试todo", "priority": "high"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "自动化测试todo"
    assert data["todo_id"] == 1

    # 测试查询
    response = Client.get("/todos/1")
    assert response.status_code == 200
    assert response.json()["title"] == "自动化测试todo"

    # 测试非空
def test_empty_title():
    response = Client.post("/todos", json={"title": "  ", "priority": "high"})
    assert response.status_code == 400
    # 测试全局拦截
    assert response.json()["code"] == 400
    assert response.json()["message"] == "标题不能为空"

    # 测试查询不存在的item


def test_none_todo():
    response = Client.get("/todos/999")
    assert response.status_code == 404
    assert response.headers["X-Exception-Handler"] == "GlobalException"
