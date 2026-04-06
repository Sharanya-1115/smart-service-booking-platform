from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, ProviderProfile

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {'fields': ('role', 'phone', 'city')}),
    )
    list_display = ('username', 'email', 'role', 'city', 'is_staff')

@admin.register(ProviderProfile)
class ProviderProfileAdmin(admin.ModelAdmin):
    list_display = ('business_name', 'user', 'is_verified', 'available_now')
