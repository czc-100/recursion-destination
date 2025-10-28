from flask import request, jsonify
from functools import wraps
from typing import Callable, Any
from .models import User, TimeEntry

def role_required(role: str) -> Callable:
    def decorator(f: Callable) -> Callable:
        @wraps(f)
        def decorated_function(*args: Any, **kwargs: Any) -> Any:
            user_id = request.headers.get('User-ID')
            user = User.query.get(user_id)
            if user is None or user.role != role:
                return jsonify({"message": "Access denied"}), 403
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def own_time_entry_required(f: Callable) -> Callable:
    @wraps(f)
    def decorated_function(entry_id: int, *args: Any, **kwargs: Any) -> Any:
        user_id = request.headers.get('User-ID')
        time_entry = TimeEntry.query.get(entry_id)
        if time_entry is None or time_entry.user_id != user_id:
            return jsonify({"message": "Access denied"}), 403
        return f(entry_id, *args, **kwargs)
    return decorated_function