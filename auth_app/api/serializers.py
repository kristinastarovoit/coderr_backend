"""Serializers for authentication API data."""

from rest_framework import serializers
from auth_app.models import UserProfile


class RegistrationSerializer(serializers.ModelSerializer):
    """Validate registration data and create user accounts."""

    repeated_password = serializers.CharField(write_only=True)

    class Meta:
        model = UserProfile
        fields = ["username", "email", "password", "repeated_password", "type"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        """Create a user account from validated registration data."""
        validated_data.pop("repeated_password")
        return UserProfile.objects.create_user(**validated_data)

    def validate(self, data):
        """Validate that password and repeated_password match."""
        pw = data["password"]
        repeated_password = data["repeated_password"]
        if pw != repeated_password:
            raise serializers.ValidationError({"repeated_password": "passwords do not match"})
        return data

