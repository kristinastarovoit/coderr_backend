"""API views for reviews."""

from rest_framework import filters, generics, permissions
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from .serializers import ReviewSerializer, PatchReviewSerializer
from review_app.models import Review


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


class ReviewView(generics.ListCreateAPIView):
    """List reviews or create a review for a business user."""

    serializer_class = ReviewSerializer
    queryset = Review.objects.all()
    permission_classes = [IsAuthenticated, ReadOnlyOrIsCustomer]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["updated_at", "rating"]
    ordering = ["updated_at"]

    def get_queryset(self):
        """Apply optional business-user and reviewer ID filters."""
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
        """Associate a newly created review with the authenticated reviewer."""
        serializer.save(reviewer=self.request.user)


class PatchDeleteReviewView(generics.RetrieveUpdateDestroyAPIView):
    """Allow reviewers to update or delete their own reviews."""

    serializer_class = PatchReviewSerializer
    queryset = Review.objects.all()
    permission_classes = [IsAuthenticated, IsReviewer]
    http_method_names = ["patch", "delete", "options"]
