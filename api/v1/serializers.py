from marshmallow import Schema, fields, validate, ValidationError

class UserSerializer(Schema):
    id = fields.Int(required=True)
    username = fields.Str(required=True, validate=validate.Length(min=1))
    email = fields.Str(required=True, validate=validate.Email())
    created_at = fields.DateTime(required=True)

    @staticmethod
    def validate_user(data):
        try:
            UserSerializer().load(data)
        except ValidationError as err:
            raise ValueError(f"Validation errors: {err.messages}")

class ProductSerializer(Schema):
    id = fields.Int(required=True)
    name = fields.Str(required=True, validate=validate.Length(min=1))
    price = fields.Float(required=True, validate=validate.Range(min=0))
    created_at = fields.DateTime(required=True)

    @staticmethod
    def validate_product(data):
        try:
            ProductSerializer().load(data)
        except ValidationError as err:
            raise ValueError(f"Validation errors: {err.messages}")

class OrderSerializer(Schema):
    id = fields.Int(required=True)
    user_id = fields.Int(required=True)
    product_id = fields.Int(required=True)
    quantity = fields.Int(required=True, validate=validate.Range(min=1))
    created_at = fields.DateTime(required=True)

    @staticmethod
    def validate_order(data):
        try:
            OrderSerializer().load(data)
        except ValidationError as err:
            raise ValueError(f"Validation errors: {err.messages}")

def serialize_to_csv(data, serializer):
    serialized_data = serializer.dump(data)
    csv_output = ','.join(serialized_data.keys()) + '\n'
    csv_output += ','.join(str(value) for value in serialized_data.values()) + '\n'
    return csv_output