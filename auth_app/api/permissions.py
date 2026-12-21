
from rest_framework import permissions


class IsOwnUser(permissions.BasePermission):
    """Allow users to modify only their own profile."""

    def has_object_permission(self, request, view, obj):
        """Allow safe requests or changes made by the object's owner."""
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj == request.user