FastAPI 压缩版 3 周实战通关手册
每日固定节奏：2 小时看概念/写代码 + 3 小时推进核心任务 + 1 小时补测试/记文档（每周留 1 天休息）。

🗓️ 第 1 周：跑通 CRUD + 重写 + 测试
核心目的：建立对 API 的肌肉记忆，脱离教程独立写出接口。

Day 4：异常处理升级与路由拆解

任务：把 main.py 里的代码拆分。新建 schemas.py 存 Pydantic 模型，新建 routers/todos.py 存路由（使用 APIRouter），main.py 只保留初始化和注册路由。

加料：写一个全局异常处理器，统一错误返回格式。

验收：项目结构分层清晰，uvicorn 启动正常，/docs 正常可用。

Day 5：引入 pytest 自动化测试

任务：安装 pytest 和 httpx。新建 tests/test_api.py，用 TestClient 给你的“创建”和“查询”写自动化测试。

要求：覆盖正常输入（200/201）、缺字段（422）、空标题（400）、查不到（404）。

验收：终端运行 pytest，所有测试用例全部通过。

Day 6：代码 Review 与优化

任务：通读自己写的代码，利用 Ruff 检查格式；回头看一眼 git diff，把命名不规范的变量改名，把太长（超过 50 行）的函数拆小。

验收：代码简洁易读，再次运行 pytest 依然全绿。

🗓️ 第 2 周：接真实数据库 + 分层 + JWT + 并发
核心目的：从“玩具代码”升级为“企业级工程”。

Day 7：接入 PostgreSQL 与 SQLAlchemy

任务：本地安装 PostgreSQL。引入 SQLAlchemy 2.0（异步），把假数据库 fake_db 替换成真实的表。建立 database.py 和 models.py。

验收：重启服务后，数据不会丢失；增删改查直接操作真实数据库。

Day 8：Service 层重构

任务：把数据库操作和业务逻辑从路由中抽离出来，新建 services/todo_service.py。路由（Router）只负责接收参数和返回响应。

验收：清晰讲出 router -> service -> crud 的调用链路。

Day 9：用户认证 (JWT)

任务：新增 User 模型。实现注册、登录接口；使用 passlib 对密码进行哈希加密；实现 JWT token 签发，并加上受保护的路由（必须带 token 才能访问）。

验收：在 /docs 里能注册、登录拿到 token，并且能用 token 访问私有接口。

Day 10：并发入门 (asyncio)

任务：用 httpx.AsyncClient 写一个脚本，并发请求两个外部 API（如天气、汇率）；用 asyncio.gather 合并返回结果。

验收：能解释清楚“为什么 I/O 密集场景适合用异步”。

Day 11：并发进阶与 GIL

任务：用 asyncio.Semaphore(5) 限制批量请求的并发数；用 asyncio.wait_for 给请求加超时。学习 GIL（全局解释器锁）的概念。

验收：能向面试官讲清楚“CPU 密集用多进程，I/O 密集用异步/多线程”以及 GIL 的影响。

Day 12：技术决策记录

任务：新建 docs/decisions/ 文件夹。写第一篇文档，记录“为什么用 async session”、“为什么并发方案这么选”。

🗓️ 第 3 周：Docker 部署 + 文档完善 + 面试话术
核心目的：项目公网可访问，准备面试。

Day 13：Alembic 数据库迁移

任务：引入 Alembic（数据库版本控制）。禁用 create_all()，学会“修改模型 -> 生成迁移脚本 -> 应用迁移”的标准流程。

验收：能成功执行 alembic upgrade head。

Day 14：Docker 容器化

任务：编写 Dockerfile（注意 --host 0.0.0.0）；编写 docker-compose.yml，把 FastAPI 服务和 PostgreSQL 数据库一键编排启动。

验收：在本地运行 docker compose up 能直接跑通项目。

Day 15：部署上线

任务：将代码推到 GitHub，在 Render / Railway / Fly.io 注册并部署你的项目。

验收：获得一个公网可访问的 URL。

Day 16：完善 README 与架构图

任务：重写项目 README。加上项目背景、技术栈、架构图（手画拍照也行）、API 文档链接、请求示例。

验收：让一个陌生人（朋友）看着 README，能 5 分钟把项目跑起来。

Day 17：补全决策记录与全量 Review

任务：补 docs/decisions/ 到至少 3 篇。跑一遍 ruff check，用 git diff 全量 review 一遍历史代码。

Day 18：准备面试话术

任务：准备 3 个“踩坑故事”（如：没加索引查询慢、JWT 过期处理、Docker 端口不通）；准备 2 个“扩展回答”（如：流量涨 10 倍怎么办、加权限管理怎么改）。

Day 19：模拟讲解答辩

任务：对着自己做好的公网项目，用手机录音，讲 10 分钟。回放听听哪里卡壳，继续优化。

Day 20：最终复盘

任务：写一篇项目总结，把这个项目写到简历里。

💡 给新对话的 Prompt 建议（你保存好）：
“我正在按照这份 3 周计划学习 FastAPI。我目前进行到了 Day X，我当前的代码结构是 xxx，遇到了 xxx 报错。请帮我分析……”
（附上这份计划和我之前的代码）

把这份文档保存好，你就可以安心去休息了。明天随时开始 Day 4！