from django.db.models import Q
from rest_framework import generics, permissions
from rest_framework.permissions import IsAuthenticated
from .serializers import OrderSerializer
from order_app.models import Order

class ReadOnlyOrIsCustomer(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.type == "customer"


class OrderView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, ReadOnlyOrIsCustomer]

    def get_queryset(self):
        return Order.objects.filter(Q(customer_user=self.request.user) |  Q(business_user=self.request.user))
