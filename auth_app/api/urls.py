"""URL routes for the authentication API."""

from django.urls import path
from .views import RegistrationView, LoginTokenView

urlpatterns = [
    path("registration/", RegistrationView.as_view()),
    path("login/", LoginTokenView.as_view()),
]