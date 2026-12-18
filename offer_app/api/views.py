from django.db.models import Min
from rest_framework import generics, filters
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import BasePermission, SAFE_METHODS, IsAuthenticated
from offer_app.models import Offer, OfferDetail
from .serializers import OfferSerializer, PostDetailSerializer, OfferDetailSerializer
from .pagination import OffersSetPagination


class ReadOnlyOrIsBusiness(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.type == "business"


class OfferView(generics.ListCreateAPIView):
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
        if self.request.method == "POST":
            return PostDetailSerializer
        return OfferSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class SingleOfferDetailView(generics.RetrieveAPIView):
    serializer_class = OfferDetailSerializer
    permission_classes = [IsAuthenticated]
    queryset = OfferDetail.objects.all()
