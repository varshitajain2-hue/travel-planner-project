from django.contrib import admin
from .models import Trip, ItineraryDay, ItineraryActivity


class ItineraryActivityInline(admin.TabularInline):
    model = ItineraryActivity
    extra = 1


class ItineraryDayInline(admin.TabularInline):
    model = ItineraryDay
    extra = 1
    show_change_link = True


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'display_destination', 'start_date', 'end_date', 'status', 'total_budget')
    list_filter = ('status', 'start_date')
    search_fields = ('title', 'user__username', 'destination_name')
    date_hierarchy = 'start_date'
    inlines = [ItineraryDayInline]
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ItineraryDay)
class ItineraryDayAdmin(admin.ModelAdmin):
    list_display = ('trip', 'date', 'title')
    list_filter = ('date',)
    inlines = [ItineraryActivityInline]


@admin.register(ItineraryActivity)
class ItineraryActivityAdmin(admin.ModelAdmin):
    list_display = ('title', 'day', 'activity_type', 'time', 'estimated_cost')
    list_filter = ('activity_type',)
