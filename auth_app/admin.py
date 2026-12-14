"""Admin configuration for authentication models."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(UserAdmin):
    """Customize the admin interface for user profiles."""

    fieldsets = UserAdmin.fieldsets + (
        ("Profil", {"fields": ("type", "file", "location", "tel", "description", "working_hours")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + ((None, {"fields": ("email", "type")}),)