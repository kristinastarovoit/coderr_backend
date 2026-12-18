from django.db.models import Min
from rest_framework import generics
from rest_framework.permissions import BasePermission, SAFE_METHODS
from offer_app.models import Offer
from .serializers import OfferSerializer, PostDetailSerializer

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

    def get_serializer_class(self):
        if self.request.method == "POST":
            return PostDetailSerializer
        return OfferSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
