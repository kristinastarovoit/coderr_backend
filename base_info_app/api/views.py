"""API views for platform base information."""

from django.db.models import Avg

from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from auth_app.models import UserProfile
from offer_app.models import Offer
from review_app.models import Review


class BaseInfoCountView(APIView):
    """Provide aggregate platform statistics."""

    permission_classes = [AllowAny]

    def get(self, request):
        """Return review, profile, offer, and rating statistics."""
        review_count = Review.objects.count()
        average_rating = Review.objects.aggregate(avg=Avg("rating"))["avg"]
        business_profile_count = UserProfile.objects.filter(
            type="business"
        ).count()
        offer_count = Offer.objects.count()

        return Response(
            {
                "review_count": review_count,
                "average_rating": round(average_rating or 0, 1),
                "business_profile_count": business_profile_count,
                "offer_count": offer_count,
            }
        )
