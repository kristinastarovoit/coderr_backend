"""URL routes for the base-info API."""

from django.urls import path

from .views import BaseInfoCountView

urlpatterns = [
    path("base-info/", BaseInfoCountView.as_view()),
]
