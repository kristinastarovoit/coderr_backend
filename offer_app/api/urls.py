"""URL routes for the offer API."""

from django.urls import path

from .views import OfferView, SingleOfferDetailView, SingleOfferView

urlpatterns = [
    path("offers/", OfferView.as_view()),
    path(
        "offerdetails/<int:pk>/",
        SingleOfferDetailView.as_view(),
        name="offerdetail",
    ),
    path(
        "offers/<int:pk>/",
        SingleOfferView.as_view()
    )
]
