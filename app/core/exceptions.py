from typing import Optional

class AppException(Exception):
    """
    所有自定义异常的基类
    """
    def __init__(
        self,
        message: str,
        *,
        code: str = "500",
        status_code: int = 500,
        data: Optional[dict] = None
    ):
        self.message = message
        self.code = code
        self.status_code = status_code
        self.data = data
        super().__init__(message)


class BusinessException(AppException):
    """业务规则错误（用户可理解）"""
    pass


class ValidationException(AppException):
    def __init__(self, message: str):
        super().__init__(message, code="400", status_code=400)


class AuthException(AppException):
    def __init__(self, message="未授权"):
        super().__init__(message, code="401", status_code=401)


class ResourceNotFoundException(AppException):
    def __init__(self, message="资源不存在"):
        super().__init__(message, code="404", status_code=404)
