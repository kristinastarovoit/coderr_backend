"""URL routes for the authentication API."""

from django.urls import path
from .views import RegistrationView, LoginTokenView, ProfileView

urlpatterns = [
    path("registration/", RegistrationView.as_view()),
    path("login/", LoginTokenView.as_view()),
    path("profile/<int:pk>/", ProfileView.as_view())
]