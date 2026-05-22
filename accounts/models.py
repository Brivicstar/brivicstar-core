from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

class User(AbstractUser):
    ROLE_CHOICES = [
        ('PROPRIETOR', 'School Proprietor/Owner'),
        ('TEACHER', 'School Teacher/Administrator'),
        ('STUDENT', 'Online Academy Student'),
        ('PARENT', 'Parent/Guardian'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(max_length=15, choices=ROLE_CHOICES, default='STUDENT')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    whatsapp_linked = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.username} - {self.role}"
