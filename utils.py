from flask import jsonify

def error_response(message: str, status_code: int) -> tuple:
    response = jsonify({"error": message})
    response.status_code = status_code
    return response

def handle_not_found(entity: str) -> tuple:
    return error_response(f"{entity} not found", 404)

def handle_invalid_data(message: str) -> tuple:
    return error_response(f"Invalid data: {message}", 400)

def handle_internal_error(message: str) -> tuple:
    return error_response(f"Internal server error: {message}", 500)

def handle_preflight_error(message: str) -> tuple:
    return error_response(f"Preflight check failed: {message}", 403)