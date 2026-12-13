import os

import pytest
from my_api.database import Base, get_db
from fastapi.testclient import TestClient
from my_api.main import app
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# 创建测试数据库，防止数据库污染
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


# 每次跑测试前清空表，保证干净
@pytest.fixture(autouse=True)
def clean_db():
    # 测试开始前清理表数据并重新建表
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    # 测试结束后，删除所有表
    Base.metadata.drop_all(bind=engine)


#每次测试前注册/登录/获取token
@pytest.fixture
def auth_client():
    Client.post('/users/register',json={"username":"testuser","password":"testpassword"})#注册函数签名为usercreate 所以用json
    response = Client.post('/users/login',data={"username":"testuser","password":"testpassword"})#登录函数签名为oauth2表单。所以用data
    token = response.json()["access_token"]#返回信息里面格式为class token，所以用json

    Client.headers.update({"Authorization":f"Bearer {token}"})
    yield Client
    Client.headers.pop("Authorization")



def test_create_and_get_todos(auth_client):
    # 测试新增
    response = auth_client.post("/todos", json={"title": "自动化测试todo", "priority": "high"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "自动化测试todo"
    assert data["todo_id"] == 1

    # 测试查询
    response = auth_client.get("/todos/1")
    assert response.status_code == 200
    assert response.json()["title"] == "自动化测试todo"

    # 测试非空


def test_empty_title(auth_client):
    response = auth_client.post("/todos", json={"title": "  ", "priority": "high"})
    assert response.status_code == 400
    # 测试全局拦截
    assert response.json()["code"] == 400
    assert response.json()["message"] == "标题不能为空"

    # 测试查询不存在的item


def test_none_todo(auth_client):
    response = auth_client.get("/todos/999")
    assert response.status_code == 404
    assert response.headers["X-Exception-Handler"] == "GlobalException"
