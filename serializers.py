from rest_framework import serializers
from .models import Project, Client, Task, Branch, Staff, ChargeableHours, Currency, Schedule, DailySummary, TimeEntry, Invoice, InvoiceLine, UserData, JobSource, ClientUser

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'project_name', 'client_id', 'status']

    def validate_project_name(self, value):
        if not value:
            raise serializers.ValidationError("Project name cannot be empty.")
        return value

    def validate_client_id(self, value):
        if not Client.objects.filter(id=value).exists():
            raise serializers.ValidationError("Invalid client ID.")
        return value

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ['id', 'client_name', 'client_email', 'client_status']

    def validate_client_name(self, value):
        if not value:
            raise serializers.ValidationError("Client name cannot be empty.")
        return value

    def validate_client_email(self, value):
        if Client.objects.filter(client_email=value).exists():
            raise serializers.ValidationError("Client email must be unique.")
        return value

    def validate_client_status(self, value):
        if value not in ['active', 'inactive']:
            raise serializers.ValidationError("Client status must be 'active' or 'inactive'.")
        return value

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'created_at', 'updated_at']

    def validate_id(self, value):
        if not isinstance(value, int):
            raise serializers.ValidationError("ID must be an integer.")
        return value

    def create(self, validated_data):
        return Task.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.description = validated_data.get('description', instance.description)
        instance.save()
        return instance

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ['branch_id', 'job_rate']

    def validate_branch_id(self, value):
        if not isinstance(value, (int, float)):
            raise serializers.ValidationError("Branch ID must be numeric.")
        return value

    def validate_job_rate(self, value):
        if value <= 0:
            raise serializers.ValidationError("Job rate must be a positive number.")
        return value

class StaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['id', 'name', 'role', 'chargeable_hours']

    def validate_name(self, value):
        if not value:
            raise serializers.ValidationError("Name cannot be empty.")
        return value

class ChargeableHoursSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChargeableHours
        fields = ['id', 'hours', 'user_id', 'project_id']

    def validate_hours(self, value):
        if value <= 0:
            raise serializers.ValidationError("Hours must be positive.")
        return value

class CurrencySerializer(serializers.ModelSerializer):
    class Meta:
        model = Currency
        fields = ['id', 'name', 'status']

    def validate_status(self, value):
        if value.lower() not in ['active', 'inactive']:
            raise serializers.ValidationError("Status must be 'active' or 'inactive'.")
        return value

class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = ['id', 'title', 'description', 'status']

    def validate(self, data):
        if Schedule.objects.filter(title=data['title'], description=data['description']).exists():
            raise serializers.ValidationError("Duplicate schedule found.")
        return data

class DailySummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = DailySummary
        fields = ['worker_id', 'date', 'summary']

class TimeEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeEntry
        fields = ['id', 'entry_time', 'user_id', 'project_id']

    def validate_entry_time(self, value):
        if not isinstance(value, str):  # Assuming entry_time is a string representation of datetime
            raise serializers.ValidationError("Entry time must be a valid datetime string.")
        return value

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = ['id', 'client_id', 'total_amount', 'status']

    def validate_total_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Total amount must be positive.")
        return value

class InvoiceLineSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceLine
        fields = ['id', 'invoice_id', 'description', 'amount']

    def validate_description(self, value):
        if not value:
            raise serializers.ValidationError("Description cannot be empty.")
        return value

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be positive.")
        return value

class UserDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserData
        fields = ['id', 'username', 'email', 'role']

    def validate_username(self, value):
        if UserData.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username must be unique.")
        return value

    def validate_email(self, value):
        if UserData.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email must be unique.")
        return value

class JobSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobSource
        fields = ['id', 'name']

    def validate_name(self, value):
        if not value:
            raise serializers.ValidationError("Name cannot be empty.")
        if JobSource.objects.filter(name=value).exists():
            raise serializers.ValidationError("Name must be unique.")
        return value

class ClientUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClientUser
        fields = ['name', 'email']

    def validate(self, data):
        if not data.get('name') or not data.get('email'):
            raise serializers.ValidationError("Both name and email must be present and not empty.")
        return data