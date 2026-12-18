"""Database models for offers and their pricing packages."""

from django.conf import settings
from django.db import models


class Offer(models.Model):
    """Represent a service offer created by a user."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="offers",
    )
    title = models.CharField(max_length=200)
    image = models.FileField(upload_to="uploads/", null=True, blank=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        """Return a readable display name for the offer."""
        return f"{self.user.username} {self.title}"


class OfferDetail(models.Model):
    """Represent one package option belonging to an offer."""

    offer = models.ForeignKey(
        Offer,
        on_delete=models.CASCADE,
        related_name="details",
    )
    offer_type = models.CharField(
        max_length=100,
        choices=[
            ("basic", "basic"),
            ("standard", "standard"),
            ("premium", "premium"),
        ],
    )
    title = models.CharField(max_length=100)
    revisions = models.PositiveIntegerField()
    delivery_time_in_days = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    features = models.JSONField(default=list)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["offer", "offer_type"],
                name="unique_offer_type_per_offer",
            )
        ]

    def __str__(self):
        """Return a readable display name for the package."""
        return f"{self.offer_type} {self.title}"
