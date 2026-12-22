"""API views for reviews."""

from rest_framework import filters, generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from .serializers import ReviewSerializer, PatchReviewSerializer
from .permissions import ReadOnlyOrIsCustomer, IsReviewer
from review_app.models import Review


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
