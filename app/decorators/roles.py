from functools import wraps
from flask_jwt_extended import get_jwt
from app.utils.responses import error_response

def roles_required(*allowed_roles):
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args , **kwargs):
            claims = get_jwt()
            user_role = claims.get("role")
            
            print("user_role" , user_role)
            print("allowed_roles" , allowed_roles)
            
            
            if not user_role:
                return error_response("Role is missing in token" , 403)
            if user_role not in allowed_roles:
                return error_response("Access Denied" , 403)
            
            return fn(*args , **kwargs)
        
        return decorator
    return wrapper