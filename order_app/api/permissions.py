from rest_framework import permissions


class ReadOnlyOrIsCustomer(permissions.BasePermission):
    """Allow safe requests and restrict writes to customer accounts."""

    def has_permission(self, request, view):
        """Allow safe requests or writes from customer accounts."""
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.type == "customer"


class IsOrderBusinessUser(permissions.BasePermission):
    """Allow access only to the business user assigned to an order."""

    def has_object_permission(self, request, view, obj):
        """Check whether the current user owns the business side of the order."""
        return obj.business_user == request.user