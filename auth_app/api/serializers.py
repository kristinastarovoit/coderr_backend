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
            raise serializers.ValidationError(
                {"repeated_password": "passwords do not match"}
            )
        return data


class ProfileSerializer(serializers.ModelSerializer):
    """Serialize profile details and expose read-only account metadata."""

    user = serializers.IntegerField(source="id", read_only=True)
    created_at = serializers.DateTimeField(source="date_joined", read_only=True)

    class Meta:
        model = UserProfile
        fields = [
            "user",
            "username",
            "first_name",
            "last_name",
            "file",
            "location",
            "tel",
            "description",
            "working_hours",
            "type",
            "email",
            "created_at",
        ]
        extra_kwargs = {
            "username": {"read_only": True},
            "type": {"read_only": True},
        }


class CustomerProfileSerializer(ProfileSerializer):
    """Serialize the public profile fields for customer accounts."""

    uploaded_at = serializers.DateTimeField(source="date_joined", read_only=True)

    class Meta:
        model = UserProfile
        fields = [
            "user",
            "username",
            "first_name",
            "last_name",
            "file",
            "uploaded_at",
            "type",
        ]


class BusinessProfileSerializer(ProfileSerializer):
    """Serialize the public profile fields for business accounts."""

    class Meta:
        model = UserProfile
        fields = [
            "user",
            "username",
            "first_name",
            "last_name",
            "file",
            "location",
            "tel",
            "description",
            "working_hours",
            "type",
        ]
