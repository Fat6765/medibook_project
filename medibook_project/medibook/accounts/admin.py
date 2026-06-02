from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ("username", "email", "is_patient", "is_doctor", "is_staff")
    list_filter = ("is_patient", "is_doctor", "is_staff", "is_superuser")
