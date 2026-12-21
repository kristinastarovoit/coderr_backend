"""Database models for customer orders."""

from django.conf import settings
from django.db import models
from offer_app.models import OfferDetail


class Order(models.Model):
    """Represent an order based on an offer detail."""

    customer_user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="customer_orders", on_delete=models.CASCADE)
    business_user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="business_orders", on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    revisions = models.PositiveIntegerField()
    delivery_time_in_days = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    features = models.JSONField(default=list)
    offer_type = models.CharField(
        max_length=100,
        choices=[
            ("basic", "basic"),
            ("standard", "standard"),
            ("premium", "premium"),
        ],
    )
    status = models.CharField(
        max_length=100,
        choices=[
            ("in_progress", "in_progress"),
            ("completed", "completed"),
            ("cancelled", "cancelled"),
        ],
        default="in_progress"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    offer_detail = models.ForeignKey(OfferDetail, related_name="orders", on_delete=models.SET_NULL, null=True)


    def __str__(self):
        """Return the order title for its string representation."""
        return self.title