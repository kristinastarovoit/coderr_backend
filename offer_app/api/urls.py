"""URL routes for the offer API."""

from django.urls import path

from .views import OfferView, SingleOfferDetailView

urlpatterns = [
    path("offers/", OfferView.as_view()),
    path(
        "offerdetails/<int:pk>/",
        SingleOfferDetailView.as_view(),
        name="offerdetail",
    ),
]
