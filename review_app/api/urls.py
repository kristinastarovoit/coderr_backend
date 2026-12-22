"""URL routes for the review API."""

from django.urls import path

from .views import ReviewView, PatchDeleteReviewView

urlpatterns = [
    path("reviews/", ReviewView.as_view()),
    path("reviews/<int:pk>/", PatchDeleteReviewView.as_view()),
]