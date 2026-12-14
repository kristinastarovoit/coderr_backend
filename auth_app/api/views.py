"""Views for the authentication API."""

from rest_framework import status, generics, permissions
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from .serializers import RegistrationSerializer, ProfileSerializer, CustomerProfileSerializer, BusinessProfileSerializer
from auth_app.models import UserProfile

# AUSLAGERN:


class IsOwnUser(permissions.BasePermission):
    """Allow users to modify only their own profile."""

    def has_object_permission(self, request, view, obj):
        """Allow safe requests or changes made by the object's owner."""
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj == request.user


class RegistrationView(APIView):
    """Create user accounts and issue authentication tokens."""

    permission_classes = [AllowAny]

    def post(self, request):
        """Validate registration data and return the new account details."""
        serializer = RegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        saved_account = serializer.save()
        token, created = Token.objects.get_or_create(user=saved_account)
        data = {
            "token": token.key,
            "username": saved_account.username,
            "email": saved_account.email,
            "user_id": saved_account.id,
        }
        return Response(data, status=status.HTTP_201_CREATED)


class LoginTokenView(ObtainAuthToken):
    """Authenticate users and return an authentication token."""

    def post(self, request, *args, **kwargs):
        """Validate credentials and return the user's token and details."""
        serializer = self.serializer_class(
            data=request.data, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        token, created = Token.objects.get_or_create(user=user)
        return Response(
            {
                "token": token.key,
                "username": user.username,
                "email": user.email,
                "user_id": user.pk,
            }
        )


class ProfileView(generics.RetrieveUpdateAPIView):
    """Retrieve or partially update the authenticated user's profile."""

    permission_classes = [IsAuthenticated, IsOwnUser]
    serializer_class = ProfileSerializer
    queryset = UserProfile.objects.all()
    http_method_names = ["get", "patch", "options"]


class BusinessProfilesView(generics.ListAPIView):
    """List profiles belonging to business accounts."""

    serializer_class = BusinessProfileSerializer
    queryset = UserProfile.objects.filter(type="business")


class CustomerProfilesView(generics.ListAPIView):
    """List profiles belonging to customer accounts."""

    serializer_class = CustomerProfileSerializer
    queryset = UserProfile.objects.filter(type="customer")
