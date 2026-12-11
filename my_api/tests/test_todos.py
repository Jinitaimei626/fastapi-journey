from fastapi.testclient import TestClient
from main import app

# 创建模拟客户端
Client = TestClient(app)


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
    response = Client.post("/todos", json={"title": "", "priority": "high"})
    assert response.status_code == 400
    # 测试全局拦截
    assert response.json()["status_code"] == 400
    assert response.json()["message"] == "标题不能为空"

    # 测试查询不存在的item


def test_none_todo():
    response = Client.get("/todos/999")
    assert response.status_code == 404
    assert response.headers["X-Exception-Handler"] == "GlobalException"
