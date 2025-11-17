from flask import Blueprint
from .views import (
    DeferralsView,
    FundsViewSet,
    SupplierViewSet,
    NotesView,
    ApiKeyViewSet,
    ExportView,
    ClientViewSet,
    PurchaseOrderViewSet,
    ExpensesViewSet,
    JobsView,
    SummarizedJobsView,
    SuppliersView,
    ExpenseItemsView
)

api_bp = Blueprint('api', __name__)

@api_bp.route('/v1/deferrals', methods=['GET', 'POST'])
def deferrals():
    return DeferralsView.as_view('deferrals')

@api_bp.route('/v1/funds', methods=['GET', 'POST', 'PUT', 'DELETE'])
def funds():
    return FundsViewSet.as_view('funds')

@api_bp.route('/v1/suppliers', methods=['GET', 'POST', 'PUT', 'DELETE'])
def suppliers():
    return SupplierViewSet.as_view('suppliers')

@api_bp.route('/v1/notes', methods=['GET', 'POST', 'PUT', 'DELETE'])
def notes():
    return NotesView.as_view('notes')

@api_bp.route('/key/', methods=['GET', 'POST'])
def api_key():
    return ApiKeyViewSet.as_view('api_key')

@api_bp.route('/v1/export/', methods=['GET', 'POST'])
def export():
    return ExportView.as_view('export')

@api_bp.route('/clients', methods=['GET', 'POST', 'PUT', 'DELETE'])
def clients():
    return ClientViewSet.as_view('clients')

@api_bp.route('/v1/purchase_orders', methods=['GET', 'POST', 'PUT', 'DELETE'])
def purchase_orders():
    return PurchaseOrderViewSet.as_view('purchase_orders')

@api_bp.route('/v1/expenses/', methods=['GET', 'POST', 'PUT', 'DELETE'])
def expenses():
    return ExpensesViewSet.as_view('expenses')

@api_bp.route('/v1/expenses/jobs/', methods=['GET'])
def jobs():
    return JobsView.as_view('jobs')

@api_bp.route('/v1/expenses/jobs/summarised/', methods=['GET'])
def summarized_jobs():
    return SummarizedJobsView.as_view('summarized_jobs')

@api_bp.route('/v1/expenses/suppliers/', methods=['GET'])
def expense_suppliers():
    return SuppliersView.as_view('expense_suppliers')

@api_bp.route('/v1/expenses/items/', methods=['GET', 'POST'])
def expense_items():
    return ExpenseItemsView.as_view('expense_items')