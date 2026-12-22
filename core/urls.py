"""
URL configuration for the core project.

Routes requests to the admin, authentication, and user registration views.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth", include("rest_framework.urls")),
    path("api/", include("auth_app.api.urls")),
    path("api/", include("offer_app.api.urls")),
    path("api/", include("order_app.api.urls")),
    path("api/", include("review_app.api.urls")),
    path("api/", include("base_info_app.api.urls"))
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
