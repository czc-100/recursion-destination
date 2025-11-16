from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ACCOUNT_STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended'),
    ]

    ACTIVATION_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('activated', 'Activated'),
        ('deactivated', 'Deactivated'),
    ]

    account_status = models.CharField(max_length=10, choices=ACCOUNT_STATUS_CHOICES, default='active')
    activation_status = models.CharField(max_length=10, choices=ACTIVATION_STATUS_CHOICES, default='pending')
    password_expiration = models.DateTimeField(null=True, blank=True)
    employee_information = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.username