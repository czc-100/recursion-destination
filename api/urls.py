from flask import Blueprint, request, jsonify
from .views import UserAccountView
from werkzeug.exceptions import BadRequest

api = Blueprint('api', __name__)

def validate_user_data(data):
    if 'username' not in data or not isinstance(data['username'], str):
        raise BadRequest("Invalid username")
    if 'email' not in data or not isinstance(data['email'], str):
        raise BadRequest("Invalid email")
    if 'password' not in data or not isinstance(data['password'], str):
        raise BadRequest("Invalid password")

@api.route('/user/account', methods=['GET', 'POST', 'PUT', 'DELETE'])
def user_account():
    if request.method in ['POST', 'PUT']:
        try:
            validate_user_data(request.json)
        except BadRequest as e:
            return jsonify({"error": str(e)}), 400

    return UserAccountView.as_view('user_account')()