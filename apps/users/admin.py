from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as Base
from .models import User

@admin.register(User)
class UserAdmin(Base):
    list_display   = ['username', 'email', 'phone', 'role', 'is_active', 'created_at']
    list_filter    = ['role', 'is_active']
    search_fields  = ['username', 'email', 'phone']
    ordering       = ['-created_at']
    fieldsets = (
        ('Asosiy',    {'fields': ('username', 'email', 'phone', 'password')}),
        ('Shaxsiy',   {'fields': ('role', 'bio', 'avatar')}),
        ('Huquqlar',  {'fields': ('is_active', 'is_staff', 'is_superuser')}),
        ('Reset kod', {'fields': ('reset_code', 'reset_code_expires')}),
    )
    add_fieldsets = ((None, {'classes': ('wide',), 'fields': ('username', 'email', 'phone', 'role', 'password1', 'password2')}),)
