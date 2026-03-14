from django.contrib import admin
from .models import Contract

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ['project', 'client', 'freelancer', 'agreed_price', 'status', 'created_at']
    list_filter  = ['status']
