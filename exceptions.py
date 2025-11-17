from rest_framework.exceptions import APIException
from rest_framework import status
from rest_framework.views import exception_handler


class CustomAPIException(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'A server error occurred.'
    default_code = 'error'


class NotFoundException(CustomAPIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'The requested resource was not found.'
    default_code = 'not_found'


class ValidationException(CustomAPIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Validation error occurred.'
    default_code = 'validation_error'


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        response = response or {}
        response.data = {
            'error': {
                'message': str(exc),
                'code': getattr(exc, 'default_code', 'unknown_error')
            }
        }
        response.status_code = getattr(exc, 'status_code', status.HTTP_500_INTERNAL_SERVER_ERROR)

    return response