from django.db import models
from django.contrib.auth.models import AbstractUser

class Client(models.Model):
    id = models.AutoField(primary_key=True)
    client_name = models.CharField(max_length=255)
    client_email = models.EmailField(unique=True)
    client_status = models.CharField(default='active', max_length=50)

    def __str__(self):
        return self.client_name

class User(AbstractUser):
    role_choices = [
        ('staff', 'Staff'),
        ('management', 'Management'),
        ('administrative', 'Administrative'),
    ]
    role = models.CharField(max_length=50, choices=role_choices)

class Project(models.Model):
    id = models.AutoField(primary_key=True)
    project_name = models.CharField(max_length=255)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    status = models.CharField(default='active', max_length=50)

class Task(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title

class Invoice(models.Model):
    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('APPROVED', 'Approved'),
        ('VOID', 'Void'),
    ]
    id = models.AutoField(primary_key=True)
    status = models.CharField(choices=STATUS_CHOICES, max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def is_active(self):
        return self.status == 'APPROVED'

class InvoiceLine(models.Model):
    id = models.AutoField(primary_key=True)
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()

class Branch(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    job_rate = models.DecimalField(max_digits=10, decimal_places=2)

class Currency(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    status_choices = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ]
    status = models.CharField(choices=status_choices, max_length=50)

    def __str__(self):
        return self.name

class Schedule(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status_choices = [
        ('active', 'Active'),
        ('deleted', 'Deleted'),
    ]
    status = models.CharField(choices=status_choices, max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def soft_delete(self):
        self.status = 'deleted'
        self.save()

class ChargeableHours(models.Model):
    id = models.AutoField(primary_key=True)
    staff = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    hours = models.DecimalField(max_digits=5, decimal_places=2)

class Staff(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    role_choices = [
        ('staff', 'Staff'),
        ('management', 'Management'),
        ('administrative', 'Administrative'),
    ]
    role = models.CharField(choices=role_choices, max_length=50)

class TimeRecord(models.Model):
    worker = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    hours_worked = models.DecimalField(max_digits=5, decimal_places=2)
    summary = models.TextField()

class TimeEntry(models.Model):
    date = models.DateField()
    duration = models.DecimalField(max_digits=5, decimal_places=2)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    tags = models.CharField(max_length=255, blank=True)

class JobSource(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class ArchivedClient(models.Model):
    id = models.AutoField(primary_key=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    archived_at = models.DateTimeField(auto_now_add=True)