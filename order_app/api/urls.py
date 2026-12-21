"""URL routes for the order API."""

from django.urls import path

from .views import OrderView

urlpatterns = [
    path("orders/", OrderView.as_view())
]

