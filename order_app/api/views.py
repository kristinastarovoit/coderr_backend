"""API views for customer orders."""

from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import OrderSerializer, PatchOrderSerializer
from .permissions import IsOrderBusinessUser, ReadOnlyOrIsCustomer
from order_app.models import Order
from auth_app.models import UserProfile


class OrderView(generics.ListCreateAPIView):
    """List the current user's orders or create a new order."""

    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, ReadOnlyOrIsCustomer]

    def get_queryset(self):
        """Return orders where the current user is either party."""
        return Order.objects.filter(
            Q(customer_user=self.request.user) | Q(business_user=self.request.user)
        )


class PatchOrderView(generics.UpdateAPIView):
    """Allow the assigned business user to update an order's status."""

    serializer_class = PatchOrderSerializer
    permission_classes = [IsOrderBusinessUser]
    queryset = Order.objects.all()
    http_method_names = ["patch", "options"]


class OrderCountView(APIView):
    """Return the number of in-progress orders for a business user."""

    permission_classes = [IsAuthenticated]

    def get(self, request, business_user_id):
        """Validate the business profile and return its active order count."""
        get_object_or_404(UserProfile, pk=business_user_id, type="business")
        count = Order.objects.filter(
            business_user_id=business_user_id, status="in_progress"
        ).count()
        return Response({"order_count": count})


class CompletedOrderCountView(APIView):
    """Return the number of completed orders for a business user."""

    permission_classes = [IsAuthenticated]

    def get(self, request, business_user_id):
        """Validate the business profile and return its completed order count."""
        get_object_or_404(UserProfile, pk=business_user_id, type="business")
        count = Order.objects.filter(
            business_user_id=business_user_id, status="completed"
        ).count()
        return Response({"completed_order_count": count})
