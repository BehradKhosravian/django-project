from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):

    list_display = ("username", "email", "first_name", "last_name", "is_staff", "role")

    fieldsets = UserAdmin.fieldsets + (("اطلاعات تکمیلی", {"fields": ("role",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("اطلاعات تکمیلی", {"fields": ("role",)}),
    )

admin.site.register(User, CustomUserAdmin)
