from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. 数据库连接地址（SQLite 会直接在当前目录生成一个 app.db 文件）
SQLALCHEMY_DATABASE_URL = "sqlite:///./app.db"

# 2. 创建引擎（connect_args 仅针对 SQLite 必填，防止多线程报错）
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. 创建会话工厂（每个请求来，我们就拿一个 session 去操作数据库）
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. 创建 ORM 基类（后面定义的数据表都要继承它）
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()