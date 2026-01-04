class AppException(Exception):
    status_code = 400
    error_code = "APP_ERROR"
    
    def __init__(self, message=None):
        self.message = message or "Something went wrong !"
        super().__init__(self.message)
        
class NotFoundException(AppException):
    status_code = 404
    error_code = "NOT_FOUND"
    
class UnauthorizedException(AppException):
    status_code = 401
    error_code = "UNAUTHORIZED"
    
class ConflictException(AppException):
    status_code = 409
    error_code = "CONFLICT"