from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display  = ['title', 'client', 'budget', 'status', 'deadline', 'created_at']
    list_filter   = ['status']
    search_fields = ['title', 'client__username']
