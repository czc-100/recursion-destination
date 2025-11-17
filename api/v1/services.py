from flask import Blueprint, request, jsonify
from sqlalchemy.exc import SQLAlchemyError
import pandas as pd
import logging
from .models import db, YourModel  # Adjust import based on your actual model

services_bp = Blueprint('services', __name__)

class CSVExportService:
    def __init__(self, model):
        self.model = model

    def sanitize_input(self, params):
        # Implement sanitization logic
        return params

    def query_database(self, filters):
        try:
            return self.model.query.filter_by(**filters).all()
        except SQLAlchemyError as e:
            logging.error(f"Database query error: {e}")
            raise

    def generate_csv(self, data):
        df = pd.DataFrame([item.to_dict() for item in data])
        csv_file = df.to_csv(index=False)
        return csv_file

    def export_data(self, params):
        sanitized_params = self.sanitize_input(params)
        data = self.query_database(sanitized_params)
        return self.generate_csv(data)

@services_bp.route('/export/csv', methods=['GET'])
def export_csv():
    try:
        service = CSVExportService(YourModel)
        params = request.args.to_dict()
        csv_data = service.export_data(params)
        response = jsonify({"csv_data": csv_data})
        response.headers["Content-Disposition"] = "attachment; filename=export.csv"
        response.headers["Content-Type"] = "text/csv"
        return response
    except Exception as e:
        logging.error(f"Error exporting CSV: {e}")
        return jsonify({"error": "Failed to export CSV"}), 500