from flask import Flask, request, jsonify
import logging
import traceback

logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')

def error_logging_middleware(app: Flask):
    @app.errorhandler(Exception)
    def handle_exception(e):
        logging.error(f"Unhandled Exception: {str(e)}")
        logging.error(traceback.format_exc())
        response = {
            "error": "Internal Server Error",
            "message": str(e)
        }
        return jsonify(response), 500

    return app