from django.contrib import admin
from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "email", "direccion", "is_active", "created_at")
    search_fields = ("nombre", "email")
    list_filter = ("is_active", "is_admin")
    ordering = ("-created_at",)
