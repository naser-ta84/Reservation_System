from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User

@admin.register(User)
class UserAdmin(UserAdmin):
    list_display = ('phone_number', 'first_name', 'last_name', 'access_level', 'is_staff', 'is_active')

    list_filter = ('access_level', 'is_staff', 'is_active')

    search_fields = ('phone_number', 'first_name', 'last_name')

    list_editable = ('access_level', 'is_active')

    ordering = ('-phone_number',)