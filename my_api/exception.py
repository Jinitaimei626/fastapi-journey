from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse


def error_format(status_code: int, message: str, custom_header: dict = None):
    headers = {"X-Exception-Handler": "GlobalException"}
    if custom_header:
        headers.update(custom_header)

    return JSONResponse(
        status_code=status_code,
        content={"status_code": status_code, "message": message, "data": None},
        headers=headers,
    )


async def http_exception_handler(request: Request, exc: HTTPException):
    return error_format(exc.status_code, exc.detail)


async def global_exception_handler(request: Request, exc: Exception):
    return error_format(500, "服务器内部异常，请联系管理员")
