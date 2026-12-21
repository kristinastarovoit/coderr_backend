"""URL routes for the order API."""

from django.urls import path

from .views import OrderView, PatchOrderView

urlpatterns = [
    path("orders/", OrderView.as_view()),
    path("orders/<int:pk>/", PatchOrderView.as_view())
]

