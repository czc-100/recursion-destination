from marshmallow import Schema, fields, validate, ValidationError
import datetime

class UserAccountSerializer(Schema):
    account_status = fields.String(required=True, validate=validate.OneOf(["active", "inactive", "suspended"]))
    activation_status = fields.Boolean(required=True)
    password_expiration = fields.Date(required=True)
    employee_info = fields.Dict(keys=fields.String(), values=fields.String(), required=True)

    @staticmethod
    def validate_account_status(value):
        if value not in ["active", "inactive", "suspended"]:
            raise ValidationError("Invalid account status.")

    @staticmethod
    def validate_password_expiration(value):
        if value < datetime.date.today():
            raise ValidationError("Password expiration date must be in the future.")

    @staticmethod
    def validate_activation_status(value):
        if not isinstance(value, bool):
            raise ValidationError("Activation status must be a boolean.")

    @staticmethod
    def validate_employee_info(value):
        if not isinstance(value, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in value.items()):
            raise ValidationError("Employee information must be a dictionary with string keys and values.")