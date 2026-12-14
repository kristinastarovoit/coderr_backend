"""User models for the authentication application."""

from django.contrib.auth.models import AbstractUser
from django.db import models


class UserProfile(AbstractUser):
    """Represent a user account and its profile information."""

    type = models.CharField(max_length=10, choices=[("customer", "Customer"), ("business", "Business")])
    file = models.FileField(upload_to='uploads/', null=True, blank=True)
    location = models.CharField(max_length=100, default="", blank=True)
    tel = models.CharField(max_length=30, default="", blank=True)    
    description = models.TextField(default="", blank=True)
    working_hours = models.CharField(max_length=50, blank=True, default="")
    email = models.EmailField(unique=True)

    def __str__(self):
        """Return the account type and username."""
        return f"{self.type} {self.username}"
