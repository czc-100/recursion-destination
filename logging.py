import logging
from django.utils.log import AdminEmailHandler

logger = logging.getLogger(__name__)

class CustomEmailHandler(AdminEmailHandler):
    def emit(self, record):
        try:
            super().emit(record)
        except Exception:
            self.handleError(record)

def setup_logging():
    logging.basicConfig(level=logging.INFO)
    logger.setLevel(logging.INFO)

    handler = CustomEmailHandler()
    handler.setLevel(logging.ERROR)

    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)

    logger.addHandler(handler)

def log_client_creation(email: str, status: str):
    if status == 'success':
        logger.info(f'Client created successfully: {email}')
    else:
        logger.error(f'Failed to create client: {email} - Status: {status}')