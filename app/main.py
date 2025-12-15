from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.exceptions import AppException
import logging

logger = logging.getLogger("server")

def register_exception_handlers(app: FastAPI):

    @app.exception_handler(AppException)
    async def app_exception_handler(
        request: Request,
        exc: AppException
    ):
        logger.warning(
            f"[APP_EXCEPTION] {exc.message}",
            extra={"path": request.url.path}
        )
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "code": exc.code,
                "message": exc.message,
                "data": exc.data
            }
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request,
        exc: Exception
    ):
        logger.exception(
            "[UNHANDLED_EXCEPTION]",
            extra={"path": request.url.path}
        )
        return JSONResponse(
            status_code=500,
            content={
                "code": "500",
                "message": "系统内部错误，请联系管理员"
            }
        )
