from rest_framework import permissions


class ReadOnlyOrIsBusiness(permissions.BasePermission):
    """Allow read access to everyone and writes to business users."""

    def has_permission(self, request, view):
        """Return whether the request has permission to proceed."""
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.type == "business"


class IsOwner(permissions.BasePermission):
    """Allow read access to everyone and writes only to the object owner."""

    def has_object_permission(self, request, view, obj):
        """Allow safe requests or changes made by the object's owner."""
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user