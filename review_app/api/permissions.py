from rest_framework import permissions

class ReadOnlyOrIsCustomer(permissions.BasePermission):
    """Allow read access to everyone and writes only to customers."""

    def has_permission(self, request, view):
        """Check whether the request may access the review endpoint."""
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.type == "customer"


class IsReviewer(permissions.BasePermission):
    """Allow object access only to the user who created the review."""

    def has_object_permission(self, request, view, obj):
        """Check whether the request user owns the review object."""
        return obj.reviewer == request.user