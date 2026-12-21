from django.conf import settings
from django.db import models


# Create your models here.
class Review(models.Model):
    business_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="received_reviews",
        on_delete=models.CASCADE,
    )
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="written_reviews",
        on_delete=models.CASCADE,
    )
    rating = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)])
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["business_user", "reviewer"],
                name="unique_review_per_business_user",
            )
        ]

    def __str__(self):
        return f"{self.reviewer} for {self.business_user} {self.rating}"
