from django.contrib import admin
from .models import GFG


@admin.register(GFG)
class GFGAdmin(admin.ModelAdmin):
    list_display = ('hotel_name', 'location', 'hotel_price')
    list_filter = ('location',)
    search_fields = ('hotel_name', 'location', 'hotel_price')