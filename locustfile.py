from locust import HttpUser, task, between

class QuickStartUser(HttpUser):
    host = "http://127.0.0.1:8000"
    wait_time = between(1, 2) # 每个虚拟用户请求间隔 1~2 秒

    @task
    def get_todos(self):
        self.client.post("/users/login", data={
            "username": "testuser",
            "password": "testpassword"
        })