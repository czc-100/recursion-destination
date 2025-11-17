from flask import request, jsonify
from functools import wraps
from typing import Callable, List

class RoleBasedPermission:
    def __init__(self, allowed_roles: List[str]):
        self.allowed_roles = allowed_roles

    def __call__(self, f: Callable) -> Callable:
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user = request.user  # Assuming user is set in request context
            if not user or user.role not in self.allowed_roles:
                return jsonify({"message": "Access denied"}), 403
            return f(*args, **kwargs)
        return decorated_function

def requires_roles(*roles: str) -> Callable:
    return RoleBasedPermission(allowed_roles=roles)