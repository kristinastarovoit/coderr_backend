"""API views for offers and offer details."""

from django.db.models import Min
from rest_framework import filters, generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import (
    SAFE_METHODS,
    BasePermission,
    IsAuthenticated,
)

from offer_app.models import Offer, OfferDetail

from .pagination import OffersSetPagination
from .serializers import (
    OfferDetailSerializer,
    OfferSerializer,
    PostDetailSerializer,
    RetrieveSingleOfferSerializer,
    PatchSingleOfferSerializer,
)


class ReadOnlyOrIsBusiness(BasePermission):
    """Allow read access to everyone and writes to business users."""

    def has_permission(self, request, view):
        """Return whether the request has permission to proceed."""
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.type == "business"


class IsOwner(BasePermission):
    """Allow read access to everyone and writes only to the object owner."""

    def has_object_permission(self, request, view, obj):
        """Allow safe requests or changes made by the object's owner."""
        if request.method in SAFE_METHODS:
            return True
        return obj.user == request.user


class OfferView(generics.ListCreateAPIView):
    """List offers or create an offer with all of its details."""

    queryset = Offer.objects.annotate(
        min_price=Min("details__price"),
        min_delivery_time=Min("details__delivery_time_in_days"),
    )
    permission_classes = [ReadOnlyOrIsBusiness]
    pagination_class = OffersSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description"]
    ordering_fields = ["updated_at", "min_price"]
    ordering = ["min_price"]

    def get_queryset(self):
        """Apply request filters and return the matching offer queryset."""
        queryset = super().get_queryset()

        creator_id = self.request.query_params.get("creator_id")
        if creator_id is not None:
            try:
                queryset = queryset.filter(user_id=int(creator_id))
            except ValueError:
                raise ValidationError({"creator_id": "Must be an integer."})

        min_price = self.request.query_params.get("min_price")
        if min_price is not None:
            try:
                queryset = queryset.filter(min_price__gte=float(min_price))
            except ValueError:
                raise ValidationError({"min_price": "Must be a float."})

        max_delivery_time = self.request.query_params.get("max_delivery_time")
        if max_delivery_time is not None:
            try:
                queryset = queryset.filter(
                    min_delivery_time__lte=int(max_delivery_time)
                )
            except ValueError:
                raise ValidationError({"max_delivery_time": "Must be an integer."})

        return queryset

    def get_serializer_class(self):
        """Use the creation serializer for POST requests."""
        if self.request.method == "POST":
            return PostDetailSerializer
        return OfferSerializer

    def perform_create(self, serializer):
        """Associate a newly created offer with the authenticated user."""
        serializer.save(user=self.request.user)


class SingleOfferDetailView(generics.RetrieveAPIView):
    """Retrieve a single offer detail."""

    serializer_class = OfferDetailSerializer
    permission_classes = [IsAuthenticated]
    queryset = OfferDetail.objects.all()


class SingleOfferView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete one offer."""

    serializer_class = RetrieveSingleOfferSerializer
    queryset = Offer.objects.annotate(
        min_price=Min("details__price"),
        min_delivery_time=Min("details__delivery_time_in_days"),
    )
    permission_classes = [IsAuthenticated, IsOwner]
    http_method_names = ["get", "patch", "delete", "options"]

    def get_serializer_class(self):
        """Use the update serializer for PATCH requests."""
        if self.request.method == "PATCH":
            return PatchSingleOfferSerializer
        return RetrieveSingleOfferSerializer
