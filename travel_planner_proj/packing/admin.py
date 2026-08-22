from django.contrib import admin
from .models import PackingItem


@admin.register(PackingItem)
class PackingItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'trip', 'category', 'quantity', 'is_packed', 'is_essential')
    list_filter = ('category', 'is_packed', 'is_essential')
    search_fields = ('name', 'trip__title')
    list_editable = ('is_packed',)
