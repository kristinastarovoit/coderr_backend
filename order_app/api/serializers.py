"""Serializers for order API data."""

from rest_framework import serializers
from rest_framework.exceptions import NotFound
from order_app.models import Order
from offer_app.models import OfferDetail


class OrderSerializer(serializers.ModelSerializer):
    """Serialize order data and create orders from offer details."""

    offer_detail_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "customer_user",
            "business_user",
            "title",
            "revisions",
            "delivery_time_in_days",
            "price",
            "features",
            "offer_type",
            "status",
            "created_at",
            "updated_at",
            "offer_detail_id",
        ]
        read_only_fields = [
            "customer_user",
            "business_user",
            "title",
            "revisions",
            "delivery_time_in_days",
            "price",
            "features",
            "offer_type",
            "status",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):
        """Create an order using the selected offer detail's values."""
        detail_id = validated_data.pop("offer_detail_id")
        try:
            offer_detail = OfferDetail.objects.get(pk=detail_id)
        except OfferDetail.DoesNotExist:
            raise NotFound("Offer detail not found.")

        order = Order.objects.create(
            customer_user=self.context["request"].user,
            business_user=offer_detail.offer.user,
            offer_detail=offer_detail,
            title=offer_detail.title,
            revisions=offer_detail.revisions,
            delivery_time_in_days=offer_detail.delivery_time_in_days,
            price=offer_detail.price,
            features=offer_detail.features,
            offer_type=offer_detail.offer_type,
        )
        return order


class PatchOrderSerializer(OrderSerializer):
    """Serialize order updates that may change only the status."""

    class Meta:
        model = Order
        fields = [
            "id",
            "customer_user",
            "business_user",
            "title",
            "revisions",
            "delivery_time_in_days",
            "price",
            "features",
            "offer_type",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "customer_user",
            "business_user",
            "title",
            "revisions",
            "delivery_time_in_days",
            "price",
            "features",
            "offer_type",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        """Reject update payloads containing fields other than status."""
        for field in self.initial_data:
            if field != "status":
                raise serializers.ValidationError("Only status can be updated.")
        return attrs
