from django.contrib import admin
from .models import Destination, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')
    search_fields = ('name',)


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'country', 'category', 'budget_level', 'average_cost_per_day', 'is_featured', 'created_at')
    list_filter = ('category', 'budget_level', 'is_featured', 'country')
    search_fields = ('name', 'city', 'country', 'description')
    prepopulated_fields = {'slug': ('name', 'city')}
    list_editable = ('is_featured',)
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {'fields': ('name', 'slug', 'city', 'country', 'category')}),
        ('Details', {'fields': ('description', 'image', 'best_season')}),
        ('Pricing', {'fields': ('average_cost_per_day', 'budget_level')}),
        ('Coordinates', {'fields': ('latitude', 'longitude'), 'classes': ('collapse',)}),
        ('Meta', {'fields': ('is_featured', 'created_by', 'created_at', 'updated_at')}),
    )
