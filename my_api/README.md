# fastapi-journey

## 项目目标
从零学习 FastAPI 工程化开发，最终产出一个可部署、可讲清楚的 RESTful API 服务。

## 学习计划
- 第 1 周：跑通 CRUD + 重写 + 测试
- 第 2 周：数据库 + 分层 + JWT + 并发
- 第 3 周：Docker + 部署 + 文档

## 目录说明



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