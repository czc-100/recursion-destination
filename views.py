from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy.exc import SQLAlchemyError
from .models.client import Client
from .models.currency import Currency
from .models.task import Task
from .models.invoice import Invoice
from .models.user import User
from .models.project import Project
from .serializers.client_serializers import ClientSerializer
from .serializers.currency_serializers import CurrencySerializer
from .serializers.task_serializers import TaskSerializer
from .serializers.invoice_serializers import InvoiceSerializer
from .serializers.user_serializers import UserSerializer
from typing import Dict, Any

views = Blueprint('views', __name__)

@views.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard() -> Dict[str, Any]:
    current_user_id = get_jwt_identity()
    try:
        active_projects = Project.query.filter_by(user_id=current_user_id, status='active').all()
        clients = Client.query.filter_by(user_id=current_user_id).all()
        task_statistics = Task.query.filter_by(user_id=current_user_id).count()
        return jsonify({
            'active_projects': [project.to_dict() for project in active_projects],
            'clients': [client.to_dict() for client in clients],
            'task_statistics': task_statistics
        }), 200
    except SQLAlchemyError as e:
        return jsonify({'error': str(e)}), 500

@views.route('/api/v1/currencies', methods=['GET'])
@jwt_required()
def list_currencies() -> Dict[str, Any]:
    try:
        currencies = Currency.query.all()
        return jsonify([CurrencySerializer(currency).data for currency in currencies]), 200
    except SQLAlchemyError as e:
        return jsonify({'error': str(e)}), 500

@views.route('/api/v1/clients', methods=['POST'])
@jwt_required()
def create_client() -> Dict[str, Any]:
    data = request.get_json()
    serializer = ClientSerializer(data=data)
    if serializer.is_valid():
        client = serializer.save()
        return jsonify(ClientSerializer(client).data), 201
    return jsonify(serializer.errors), 400

@views.route('/api/v1/invoices', methods=['POST'])
@jwt_required()
def create_invoice() -> Dict[str, Any]:
    data = request.get_json()
    serializer = InvoiceSerializer(data=data)
    if serializer.is_valid():
        invoice = serializer.save()
        return jsonify(InvoiceSerializer(invoice).data), 201
    return jsonify(serializer.errors), 400

@views.route('/api/v1/tasks', methods=['GET'])
@jwt_required()
def list_tasks() -> Dict[str, Any]:
    current_user_id = get_jwt_identity()
    try:
        tasks = Task.query.filter_by(user_id=current_user_id).all()
        return jsonify([TaskSerializer(task).data for task in tasks]), 200
    except SQLAlchemyError as e:
        return jsonify({'error': str(e)}), 500

@views.route('/api/v1/users', methods=['GET'])
@jwt_required()
def list_users() -> Dict[str, Any]:
    try:
        users = User.query.all()
        return jsonify([UserSerializer(user).data for user in users]), 200
    except SQLAlchemyError as e:
        return jsonify({'error': str(e)}), 500

@views.route('/api/v1/user-projects', methods=['POST'])
@jwt_required()
def manage_user_projects() -> Dict[str, Any]:
    data = request.get_json()
    # Implement logic for managing user-project associations
    return jsonify({'message': 'User-project association managed successfully'}), 200

@views.route('/api/v1/budget-statistics', methods=['GET'])
@jwt_required()
def budget_statistics() -> Dict[str, Any]:
    # Implement logic for retrieving budget statistics
    return jsonify({'message': 'Budget statistics retrieved successfully'}), 200

@views.route('/api/v1/active-projects', methods=['GET'])
@jwt_required()
def active_projects() -> Dict[str, Any]:
    current_user_id = get_jwt_identity()
    try:
        projects = Project.query.filter_by(user_id=current_user_id, status='active').all()
        return jsonify([project.to_dict() for project in projects]), 200
    except SQLAlchemyError as e:
        return jsonify({'error': str(e)}), 500

@views.route('/api/v1/archived-clients', methods=['GET'])
@jwt_required()
def archived_clients() -> Dict[str, Any]:
    current_user_id = get_jwt_identity()
    try:
        clients = Client.query.filter_by(user_id=current_user_id, status='archived').all()
        return jsonify([client.to_dict() for client in clients]), 200
    except SQLAlchemyError as e:
        return jsonify({'error': str(e)}), 500

@views.route('/api/v1/project-status-reports', methods=['GET'])
@jwt_required()
def project_status_reports() -> Dict[str, Any]:
    # Implement logic for handling project status reports
    return jsonify({'message': 'Project status reports retrieved successfully'}), 200

@views.route('/api/v1/time-entries', methods=['GET'])
@jwt_required()
def time_entries() -> Dict[str, Any]:
    # Implement logic for retrieving time entries
    return jsonify({'message': 'Time entries retrieved successfully'}), 200