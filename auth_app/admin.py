from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Profil", {"fields": ("type", "file", "location", "tel", "description", "working_hours")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + ((None, {"fields": ("email", "type")}),)