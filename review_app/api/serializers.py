"""Serializers for review API resources."""

from rest_framework import serializers

from review_app.models import Review


class ReviewSerializer(serializers.ModelSerializer):
    """Serialize reviews and validate their submitted values."""

    class Meta:
        model = Review
        fields = [
            "id",
            "business_user",
            "reviewer",
            "rating",
            "description",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "reviewer", "created_at", "updated_at"]

    def validate_business_user(self, value):
        """Require the reviewed account to be a business user."""
        if value.type != "business":
            raise serializers.ValidationError(
                "Reviews are only allowed for business users."
            )
        return value

    def validate(self, attrs):
        """Prevent an authenticated customer from reviewing twice."""
        reviewer = self.context["request"].user
        if Review.objects.filter(
            business_user=attrs["business_user"], reviewer=reviewer
        ).exists():
            raise serializers.ValidationError(
                "You already reviewed this business user."
            )
        return attrs


class PatchReviewSerializer(ReviewSerializer):
    """Serialize review updates restricted to editable content fields."""

    class Meta(ReviewSerializer.Meta):
        read_only_fields = [
            "id",
            "business_user",
            "reviewer",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        """Allow updates only for rating and description."""
        for field in self.initial_data:
            if field not in ("rating", "description"):
                raise serializers.ValidationError(
                    "Only rating and description can be updated."
                )
        return attrs
