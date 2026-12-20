# 🚀 FastAPI 后端工程化实战

一个从零开始、按企业级工程规范构建的 RESTful API 后端服务。

## 🛠️ 技术栈
- **Web 框架**: FastAPI
- **数据库/ORM**: SQLite / SQLAlchemy 2.0
- **数据校验**: Pydantic v2
- **测试框架**: Pytest + HTTPX
- **代码规范**: Ruff (替代 Flake8 + Black)
- **版本控制**: Git (Conventional Commits)

## 📂 项目结构
```text
my_api/
├── routers/       # 业务路由层
├── tests/         # 自动化测试集
├── database.py    # 数据库连接与会话管理
├── models.py      # SQLAlchemy 数据库模型
├── schemas.py     # Pydantic 数据校验模型
├── exceptions.py  # 全局异常拦截器
└── main.py        # 应用入口
```

安装依赖：pip install fastapi uvicorn sqlalchemy pytest httpx

进入目录：`cd my_api`

启动服务：`uvicorn main:app --reload`

访问文档：http://127.0.0.1:8000/docs

运行测试：pytest -v

## 📂 目录说明

<details>
<summary>👉 点击查看学习日记（Day 1 - Day 10）</summary>

### Day 1：环境配置与工程初始化（2026-11-30）

**今日目标**：搭建本地开发环境，初始化 Git 仓库，配置代码规范工具。

**实际完成**：
1. **环境搭建**：安装 Git、VS Code 和 Python 3.13+；解决 Windows PowerShell 默认拦截虚拟环境脚本的问题。
2. **项目初始化**：新建 `fastapi-journey` 仓库并 `git init`。
3. **工程化配置**：编写 `pyproject.toml` 和 `.pre-commit-config.yaml`，引入 Ruff 作为代码格式化和静态检查工具。
4. **规范落地**：成功运行 `pre-commit run --all-files` 并完成首次 `git commit`。

**遇到的坑与解决**：
- **网络与代理冲突**：`pre-commit` 首次初始化环境时，因代理配置导致 SSL 证书校验失败。
- **解决方案**：将 pip 源永久配置为清华镜像源，并设置 `trusted-host`，随后在无代理环境下成功拉取依赖并缓存。




### Day 2：跑通现成 CRUD 与接口测试（2026-12-01）

**今日目标**：体验一个完整的 API 项目，建立前后端交互的“黑盒”直觉。

**实际完成**：
1. **拉取并运行**：`git clone` 示例项目 `lymanny/FastAPI-CRUD-Todo`，创建独立虚拟环境，安装依赖并启动 `uvicorn`。
2. **Swagger UI 体验**：通过 `/docs` 页面，完整测试了增（POST）、删（DELETE）、改（PUT）、查（GET）操作。
3. **数据流转观察**：观察了状态码（200/422）、请求体（JSON）以及响应数据中自动生成的 `id`。

**核心认知**：
- 理解了 FastAPI 自动生成交互式文档的能力。
- 明白了 API 的本质：接收 HTTP 请求 → 业务处理 → 返回 JSON 响应。



### Day 3：盲敲实现 CRUD API（2026-12-02）

**今日目标**：脱离教程，从零手写一套符合 RESTful 规范的 CRUD 接口。

**实际完成**：
1. **核心功能实现**：纯手敲实现了包含新增（POST）、全量查询（GET）、单条查询（GET）、修改（PUT）、删除（DELETE）的基础 API。
2. **数据校验（Pydantic）**：使用 `BaseModel` 定义了数据模型，区分了 `TodoCreate`（输入）和 `TodoResponse`（输出），并增加了 `priority` 字段及默认值处理。
3. **异常处理**：引入了 `HTTPException`，实现了：① 标题判空拦截（返回 400 错误）；② ID 找不到拦截（返回 404 错误）。
4. **接口文档测试**：在 `uvicorn` 热重载模式下，通过 Swagger UI（`/docs`）完整测试了所有接口的请求与响应。

**遇到的坑与解决**：
- **语法错误**：误将 `priority` 的类型注解写成了值 `priority: 'medium'`，导致 `/docs` 页面报 `Failed to load API definition`。修正为 `priority: str = "medium"` 后解决。
- **逻辑陷阱**：在 PUT 修改逻辑中，起初参数接收了 `TodoResponse`（导致前端必须传 ID），后修正为接收 `TodoCreate`，并在函数内部拼接 ID 存入数据库。

**核心命令**：
- 启动服务：`uvicorn main:app --reload`
- 查看文档：浏览器访问 `http://127.0.0.1:8000/docs`



### Day 4：工程分层与全局异常处理（2026-12-03）
- **重构分层**：将单一 main.py 拆分为 schemas（数据模型）、routers（路由）、exceptions（异常拦截）和 main（主入口）。
- **APIRouter**：使用 APIRouter 实现了业务模块化，并统一配置 prefix 前缀。
- **全局异常拦截**：实现了 HTTPException 和未知 Exception 的全局拦截器，统一了错误响应结构（code/message/data）。
- **自定义响应头**：在全局异常中注入了 `X-Error-Handler`，通过 F12 验证成功。



### Day 5：自动化测试基础（2026-12-11）
- **工具引入**：安装 pytest 和 httpx，引入 TestClient 模拟客户端。
- **测试编写**：在 tests/ 目录下编写测试用例，覆盖了正常创建（201）、查询（200）、空标题拦截（400）和资源不存在（404）。
- **踩坑记录**：
  1. 测试文件必须命名为 test_*.py，测试函数必须以 test_ 开头，否则 pytest 无法收集。
  2. 路径必须以正斜杠 `/` 开头（如 `/todos/1`），不能写成 Windows 风格的反斜杠。
  3. 测试文件与业务文件必须解耦，避免循环导入。


### Day 6-7：工程代码质检与真实数据库接入（2026-12-11）

**今日目标**：引入 Ruff 规范代码，弃用假数据列表，接入 SQLAlchemy 实现真实数据库持久化，并实现测试环境隔离。

**实际完成**：
1. **代码格式化**：使用 `ruff check . --fix` 和 `ruff format .` 对整个项目进行了格式化和静态检查，清理了无用导入和死代码。
2. **接入 SQLAlchemy**：
   - 创建 `database.py`：配置 SQLite 引擎、会话工厂（SessionLocal）和依赖注入函数（`get_db`）。
   - 创建 `models.py`：定义 `TodoModel`，建立 ORM 映射关系，成功在本地生成 `app.db` 文件。
   - 重构 `main.py`：引入 Base 和 models，使用 `Base.metadata.create_all()` 在启动时自动建表。
   - 重构 `routers/todos.py`：全部改为通过 `db: Session = Depends(get_db)` 注入数据库会话，使用 `db.add()`、`db.commit()` 和 `db.query()` 实现真实增删改查。
3. **自动化测试隔离**：
   - 弃用内存数据库（避免多连接不共享表的问题），改用本地临时文件 `test.db`。
   - 使用 `app.dependency_overrides` 重写 `get_db`，将测试请求全部引流到测试库，彻底解决测试数据污染真实数据库的问题。
   - 使用 `@pytest.fixture(autouse=True)` 在每次测试前自动重建表，确保测试环境绝对纯净。

**核心坑点与解决**：
- **Pydantic 字段映射报错**：ORM 模型中的 `id` 与响应模型的 `todo_id` 名称不一致，导致 500 错误。通过在 `TodoResponse` 中配置 `model_config = ConfigDict(from_attributes=True)` 解决。
- **测试断言 KeyError**：全局异常返回的字典中 key 名为 `status_code`，但测试代码里去取 `code`，导致测试失败。保持全局统一规范后通过。


### Day 8：引入 JWT 认证与接口级权限拦截（2026-12-12）

**今日目标**：为 API 增加用户认证体系，确保只有合法登录的用户才能操作业务数据。

**实际完成**：
1. **安全配置（auth_config.py）**：
   - 引入 `passlib` + `bcrypt` 对用户密码进行哈希加密，杜绝明文存储风险。
   - 引入 `PyJWT` 实现 Token 的签发，设置 Token 过期时间（30 分钟）。
2. **用户模块开发**：
   - 新增 `UsersModel` 数据库表，并在 `schemas.py` 中分离了 `UserCreate`（注册输入）与 `UserResponse`（输出）模型，做到安全隔离。
   - 新建 `routers/users.py`，实现 `/register`（用户注册）和 `/login`（登录换 Token）接口。
3. **接口级权限拦截（依赖注入）**：
   - 新建 `dependencies.py`，利用 `OAuth2PasswordBearer` 拦截请求头中的 `Bearer Token`。
   - 编写 `get_current_user` 鉴权守卫，解码 JWT Token 并校验签名与过期时间。
   - 在 `routers/todos.py` 的写操作接口中注入 `Depends(get_current_user)`，实现未登录请求直接报 401。

**技术选型与深度踩坑记录**：
- **抛弃 python-jose 拥抱 PyJWT**：由于官方教程推荐的 `python-jose` 维护停滞且存在底层依赖安全漏洞，本项目改用社区更活跃、轻量且安全的 `PyJWT` 进行 Token 编解码。
- **Swagger 表单鉴权报 422 坑（重点）**：
  - **现象**：在 Swagger UI 右上角直接输入账号密码登录，报 `422 Unprocessable Content`。
  - **原因**：Swagger 触发表单鉴权时，发送的是 `x-www-form-urlencoded` 表单数据，而后端接口原本使用 `UserCreate` Pydantic 模型，强制要求接收 JSON 格式，导致格式不匹配被直接拒绝。
  - **解决**：引入 `python-multipart` 库，并将登录接口的参数改为 `form_data: OAuth2PasswordRequestForm = Depends()`，完美适配了 OAuth2 标准和 Swagger UI 的交互。
- **Windows PowerShell 的 JSON 传参坑**：在终端用 `curl` 测试带 Token 的 POST 请求时，PowerShell 会吞掉 JSON 里的双引号导致 `JSON decode error`。需使用 `\"` 进行转义，或者直接用 Swagger UI 测试。


### Day 9：Docker 容器化与项目工程化重构（2026-12-13）

**今日目标**：告别“本地能跑就行”的纯手工环境，将整个 API 服务打包为轻量级 Docker 镜像，实现“一次构建，处处运行”。

**实际完成**：
1. **Docker 容器化配置**：
   - 编写 `Dockerfile`，基于 `python:3.13-slim` 构建，配置了清华源加速依赖安装，并规范了容器的暴露端口与启动命令（`0.0.0.0`）。
   - 编写 `.dockerignore`，排除了 `venv`、`__pycache__`、`*.db` 等本地无用文件，减小镜像体积并避免数据泄露。
   - 使用 `pip freeze` 生成 `requirements.txt`，确保依赖的版本一致性。
2. **架构路径重构（绝对导入）**：
   - 解决了本地运行与容器运行工作目录不一致的问题。将业务代码中的相对导入（如 `from database import ...`）全部重构为包级别的绝对导入（如 `from my_api.database import ...`）。
   - 同步更新了 Pytest 测试代码中的导入路径。
3. **镜像构建与运行验证**：
   - 成功通过 `docker build -t my-fastapi-app .` 构建镜像。
   - 使用 `docker run -d -p 8000:8000` 启动容器，并在浏览器中验证 Swagger UI 与所有增删改查、JWT 认证接口均正常运行。

**核心坑点与解决**：
- **拉取基础镜像超时**：因国内网络原因拉取 `registry-1.docker.io` 镜像失败。通过修改 Docker Desktop 的 `daemon.json`，配置国内镜像加速器（`registry-mirrors`）解决。
- **构建时报找不到 `requirements.txt`**：因为文件放在子目录中，而 `Dockerfile` 的 `COPY` 指令按根目录执行。将其移至根目录并在 `COPY` 指令中显式声明解决。
- **容器闪退报 `ModuleNotFoundError`**：排查发现是在修改绝对导入时，误将第三方库（如 `sqlalchemy`）也加了 `my_api.` 前缀。重新梳理本地自定义模块与第三方库的导入路径后修复。


### Day 10：异步并发实战与性能压测（2026-12-14）

**今日目标**：掌握 `asyncio` 异步编程，并使用压测工具定位接口性能瓶颈。

**实际完成**：
1. **异步并发验证**：新增 `/test/concurrent` 路由，通过 `asyncio.gather` 并发执行多个 I/O 任务，验证了异步在 I/O 密集型场景下的性能优势（3个2秒任务总耗时仅2秒）。
2. **Locust 压测登录接口**：使用 Locust 对 `POST /users/login` 进行压测。发现因 `bcrypt` 哈希计算属于 CPU 密集型任务，导致单进程下事件循环阻塞，RPS 约为 12.5。
3. **多进程优化**：通过 `uvicorn --workers 4` 启动多进程，成功绕过 GIL 的限制。压测数据显示，RPS 提升至 17.3，中位数响应时间从 2100ms 降至 1200ms，有效分摊了 CPU 计算压力。

**核心认知**：
- 深入理解了 Python 的 GIL（全局解释器锁）机制。
- 明确了“I/O 密集型用异步（asyncio），CPU 密集型用多进程（multiprocessing）”的架构选择。


### Day 11：PostgreSQL 升级与 Docker Compose 编排（2026-12-20）

**今日目标**：将项目从单文件 SQLite 升级为企业级 PostgreSQL，并使用 Docker Compose 编排 API 与数据库双服务，实现一键启动与数据持久化。

**实际完成**：
1. **PostgreSQL 驱动与配置改造**：
   - 安装 `psycopg[binary]` 驱动，并在 `requirements.txt` 中锁定版本。
   - 改造 `database.py`：通过环境变量 `DATABASE_URL` 动态切换数据库。本地默认 SQLite，容器内注入 PostgreSQL 连接串，实现开发/部署环境解耦。
2. **编写 `docker-compose.yml`**：
   - 编排 `db`（postgres:16）与 `api` 两个服务。
   - 配置 `healthcheck` 与 `depends_on: condition: service_healthy`，确保 API 在数据库健康后再启动。
   - 使用 `pgdata` volume 实现 PostgreSQL 数据持久化。
   - 通过环境变量将 `DATABASE_URL=postgresql+psycopg://...` 注入 API 容器。
3. **构建与验证**：
   - 解决镜像拉取超时（配置国内 registry-mirrors）。
   - 无缓存重建 API 镜像，双容器成功启动（`db` healthy、`api` Up）。
   - 验证 `/docs` 注册、登录、JWT 鉴权与 CRUD 全流程正常，并确认重启后数据持久化。

**核心坑点与解决**：
- **Windows 依赖混入 `requirements.txt`**：`pip freeze` 导出了 Windows 专属的 `pywin32`，在 Linux 容器中无对应包导致构建失败。删除该行或加平台标记 `; sys_platform == "win32"` 后解决。
- **Docker 构建缓存未刷新**：修改 `requirements.txt` 后仍复用旧缓存。使用 `docker compose build --no-cache api` 强制重建解决。
- **容器内缺少 PostgreSQL 驱动**：报 `ModuleNotFoundError: No module named 'psycopg'`。重新 `pip install "psycopg[binary]"` 并更新 `requirements.txt` 后重建镜像解决。
</details>
