from django.contrib import admin
from .models import TravelNote


@admin.register(TravelNote)
class TravelNoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'trip', 'is_pinned', 'created_at')
    list_filter = ('is_pinned', 'created_at')
    search_fields = ('title', 'content', 'trip__title')
