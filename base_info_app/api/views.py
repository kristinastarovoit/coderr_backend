from django.db.models import Avg
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from review_app.models import Review
from auth_app.models import UserProfile
from offer_app.models import Offer


class BaseInfoCountView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):
        review_count = Review.objects.count()
        average_rating = Review.objects.aggregate(avg=Avg("rating"))["avg"]
        business_profile_count = UserProfile.objects.filter(type="business").count()
        offer_count = Offer.objects.count()

        return Response(
            {
                "review_count": review_count,
                "average_rating": round(average_rating or 0, 1),
                "business_profile_count": business_profile_count,
                "offer_count": offer_count,
            }
        )
