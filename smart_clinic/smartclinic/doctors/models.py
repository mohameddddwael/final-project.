from django.db import models
from django.contrib.auth.models import User

class Doctor(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    license = models.CharField(max_length=50) 
    clinic_address = models.TextField(help_text="salah salem street")
    schedule = models.TextField(help_text="sunday_tuesday,5pm_12am")
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    

    def __str__(self):
        return self.name

