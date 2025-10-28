from marshmallow import Schema, fields, validates, ValidationError
from datetime import datetime

class TimeEntrySerializer(Schema):
    id = fields.Int(required=True)
    task_id = fields.Int(required=True)
    start_time = fields.DateTime(required=True)
    end_time = fields.DateTime(required=True)

    @validates('start_time')
    def validate_start_time(self, value):
        if value >= datetime.now():
            raise ValidationError("Start time must be in the past.")

    @validates('end_time')
    def validate_end_time(self, value):
        if value <= self.context['start_time']:
            raise ValidationError("End time must be after start time.")

class TaskSerializer(Schema):
    id = fields.Int(required=True)
    name = fields.Str(required=True)
    description = fields.Str(required=False)