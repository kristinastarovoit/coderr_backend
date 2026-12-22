"""Serializers for offer API resources."""

from rest_framework import serializers

from offer_app.models import Offer, OfferDetail
from auth_app.models import UserProfile


class UserDetailSerializer(serializers.ModelSerializer):
    """Serialize the public profile fields of an offer creator."""

    class Meta:
        model = UserProfile
        fields = ["first_name", "last_name", "username"]


class OfferDetailLinkSerializer(serializers.HyperlinkedModelSerializer):
    """Serialize links to individual offer details."""

    class Meta:
        model = OfferDetail
        fields = ["id", "url"]
        extra_kwargs = {"url": {"view_name": "offerdetail"}}


class OfferSerializer(serializers.ModelSerializer):
    """Serialize an offer and its derived listing values."""

    user_details = UserDetailSerializer(read_only=True, source="user")
    details = OfferDetailLinkSerializer(read_only=True, many=True)
    min_price = serializers.IntegerField(read_only=True)
    min_delivery_time = serializers.IntegerField(read_only=True)

    class Meta:
        model = Offer
        fields = [
            "id",
            "user",
            "title",
            "image",
            "description",
            "created_at",
            "updated_at",
            "details",
            "min_price",
            "min_delivery_time",
            "user_details",
        ]
        extra_kwargs = {"id": {"read_only": True}}


class OfferDetailSerializer(serializers.ModelSerializer):
    """Serialize the fields of a single offer package."""

    class Meta:
        model = OfferDetail
        fields = [
            "id",
            "title",
            "revisions",
            "delivery_time_in_days",
            "price",
            "features",
            "offer_type",
        ]


class PostDetailSerializer(serializers.ModelSerializer):
    """Create an offer together with exactly three package details."""

    details = OfferDetailSerializer(many=True)

    class Meta:
        model = Offer
        fields = ["id", "title", "image", "description", "details"]

    def create(self, validated_data):
        """Create the offer and each nested offer detail."""
        details_data = validated_data.pop("details")
        offer = Offer.objects.create(**validated_data)
        for detail in details_data:
            OfferDetail.objects.create(offer=offer, **detail)
        return offer

    def validate_details(self, value):
        """Require three distinct offer types."""
        if len(value) != 3 or len({d["offer_type"] for d in value}) != 3:
            raise serializers.ValidationError(
                "An offer needs exactly 3 details with different types."
            )
        return value


class RetrieveSingleOfferSerializer(OfferSerializer):
    """Serialize a single offer without nested creator details."""

    user_details = None

    class Meta:
        model = Offer
        fields = [
            "id",
            "user",
            "title",
            "image",
            "description",
            "created_at",
            "updated_at",
            "details",
            "min_price",
            "min_delivery_time",
        ]


class PatchSingleOfferSerializer(serializers.ModelSerializer):
    """Update an existing offer and its package details."""

    details = OfferDetailSerializer(many=True)

    class Meta:
        model = Offer
        fields = ["id", "title", "image", "description", "details"]

    def validate_details(self, value):
        """Require every package update to identify its offer type."""
        for detail in value:
            if "offer_type" not in detail:
                raise serializers.ValidationError("Each detail needs an offer_type.")
        return value

    def update(self, instance, validated_data):
        """Update the offer fields and its existing package details."""
        details_data = validated_data.pop("details")
        instance.title = validated_data.get("title", instance.title)
        instance.image = validated_data.get("image", instance.image)
        instance.description = validated_data.get("description", instance.description)
        instance.save()

        for detail_data in details_data:
            try:
                detail = instance.details.get(offer_type=detail_data["offer_type"])
            except OfferDetail.DoesNotExist:
                raise serializers.ValidationError(
                    {"details": "Unknown offer_type for this offer."}
                )
            detail.title = detail_data.get("title", detail.title)
            detail.revisions = detail_data.get("revisions", detail.revisions)
            detail.delivery_time_in_days = detail_data.get(
                "delivery_time_in_days", detail.delivery_time_in_days
            )
            detail.price = detail_data.get("price", detail.price)
            detail.features = detail_data.get("features", detail.features)
            detail.save()

        return instance
