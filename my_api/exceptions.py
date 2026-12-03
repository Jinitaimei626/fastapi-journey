from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

# 统一的错误响应格式
def create_error_response(status_code: int, message: str, custom_headers: dict = None):
    headers = {"X-Error-Handler": "GlobalException"} # 自定义响应头
    if custom_headers:
        headers.update(custom_headers)
        
    return JSONResponse(
        status_code=status_code,
        content={
            "code": status_code,
            "message": message,
            "data": None
        },
        headers=headers
    )

# 拦截所有 HTTPException
async def http_exception_handler(request: Request, exc: HTTPException):
    return create_error_response(exc.status_code, exc.detail)

# 拦截所有未知的服务器内部错误（500）
async def global_exception_handler(request: Request, exc: Exception):
    # 真实开发中这里会用 logging 记录 exc 的堆栈信息
    return create_error_response(500, "服务器内部错误，请联系管理员")