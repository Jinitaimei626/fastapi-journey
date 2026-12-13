# 1. 指定基础镜像（精简版 Python 3.13）
FROM python:3.13-slim

# 2. 设置容器内的工作目录
WORKDIR /app

# 3. 复制依赖清单
COPY pyproject.toml requirements.txt ./

# 4. 安装项目依赖（使用清华源加速，并把包也装进容器里）
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt

# 5. 把本地 my_api 目录下的所有代码复制到容器的 /app/my_api 里
COPY my_api/ ./my_api/

# 6. 暴露 8000 端口
EXPOSE 8000

# 7. 启动服务（注意 host 必须写 0.0.0.0，否则容器外部访问不到）
CMD ["uvicorn", "my_api.main:app", "--host", "0.0.0.0", "--port", "8000"]