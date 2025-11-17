from flask import request, g
from functools import wraps
from typing import Callable

class BillingPermission:
    @staticmethod
    def has_permission(required_role: str) -> bool:
        user = getattr(g, 'user', None)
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

from flask import Blueprint, jsonify

billing_bp = Blueprint('billing', __name__)

@billing_bp.route('/invoices', methods=['POST'])
@billing_permission('admin')
def create_invoice():
    # Logic to create an invoice
    return jsonify({"message": "Invoice created"}), 201

@billing_bp.route('/invoices/<int:invoice_id>/approve', methods=['POST'])
@billing_permission('manager')
def approve_invoice(invoice_id: int):
    # Logic to approve an invoice
    return jsonify({"message": "Invoice approved"}), 200

@billing_bp.route('/invoices/<int:invoice_id>/clear', methods=['POST'])
@billing_permission('admin')
def clear_invoice(invoice_id: int):
    # Logic to clear an invoice
    return jsonify({"message": "Invoice cleared"}), 200