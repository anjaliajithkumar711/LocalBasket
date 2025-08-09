from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('Farmer','Farmer'),
        ('Buyer','Buyer'),
    )
    role = models.CharField(max_length=10,choices=ROLE_CHOICES)
    phone = models.CharField(max_length=15,blank=True)
    city = models.CharField(max_length=10,blank=True)
    pincode = models.CharField(max_length=6,blank=True)

    def __str__(self):
        return f"{self.username} -> ({self.role})"

