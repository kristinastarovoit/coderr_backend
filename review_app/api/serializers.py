from rest_framework import serializers
from review_app.models import Review


class ReviewSerializer(serializers.ModelSerializer):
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
        if value.type != "business":
            raise serializers.ValidationError(
                "Reviews are only allowed for business users."
            )
        return value

    def validate(self, attrs):
        reviewer = self.context["request"].user
        if Review.objects.filter(
            business_user=attrs["business_user"], reviewer=reviewer
        ).exists():
            raise serializers.ValidationError(
                "You already reviewed this business user."
            )
        return attrs
