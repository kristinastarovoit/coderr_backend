from rest_framework import filters, generics, permissions
from rest_framework.permissions import (IsAuthenticated)
from .serializers import ReviewSerializer
from review_app.models import Review


class ReadOnlyOrIsCustomer(permissions.BasePermission):
    """Allow read access to everyone and writes to business users."""

    def has_permission(self, request, view):
        """Return whether the request has permission to proceed."""
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.type == "customer"



# Create your views here.
class ReviewView(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer
    queryset = Review.objects.all()
    permission_classes = [IsAuthenticated,ReadOnlyOrIsCustomer]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["updated_at", "rating"]
    ordering = ["updated_at"]


    def get_queryset(self):
        queryset = super().get_queryset()

        business_user_id = self.request.query_params.get("business_user_id")
        if business_user_id is not None:
            try:
                queryset = queryset.filter(business_user_id=int(business_user_id))
            except ValueError:
                raise ValidationError({"business_user_id": "Must be an integer."})
        
        reviewer_id = self.request.query_params.get("reviewer_id")
        if reviewer_id is not None:
            try:
                queryset = queryset.filter(reviewer_id=int(reviewer_id))
            except ValueError:
                raise ValidationError({"reviewer_id": "Must be an integer."})

        return queryset

    def perform_create(self, serializer):
        serializer.save(reviewer=self.request.user)



