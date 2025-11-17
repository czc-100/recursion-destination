from flask import request
from functools import wraps
from typing import Callable, Optional
from flask import g

class BillingPermission:
    @staticmethod
    def has_permission(required_role: str) -> bool:
        user = getattr(g, 'user', None)  # Retrieve user from Flask's global context
        return user is not None and user.role == required_role

def billing_permission(required_role: str) -> Callable:
    def decorator(f: Callable) -> Callable:
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not BillingPermission.has_permission(required_role):
                return {"message": "Access denied"}, 403
            return f(*args, **kwargs)
        return decorated_function
    return decorator