"""URL routes for the order API."""

from django.urls import path

from .views import OrderView, PatchOrderView, OrderCountView, CompletedOrderCountView

urlpatterns = [
    path("orders/", OrderView.as_view()),
    path("orders/<int:pk>/", PatchOrderView.as_view()),
    path("order-count/<int:business_user_id>/", OrderCountView.as_view()),
    path("completed-order-count/<int:business_user_id>/", CompletedOrderCountView.as_view())
]

