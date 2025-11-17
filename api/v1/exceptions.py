from flask import jsonify

class UnauthorizedAccess(Exception):
    pass

class DataNotFound(Exception):
    pass

def handle_exception(error):
    if isinstance(error, UnauthorizedAccess):
        response = jsonify({"error": "Unauthorized access"})
        response.status_code = 401
        return response
    elif isinstance(error, DataNotFound):
        response = jsonify({"error": "Data not found"})
        response.status_code = 404
        return response
    else:
        response = jsonify({"error": "Internal server error"})
        response.status_code = 500
        return response