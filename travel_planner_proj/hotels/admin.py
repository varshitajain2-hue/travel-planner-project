from django.contrib import admin
from .models import Hotel, Booking


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'star_rating', 'price_per_night', 'total_rooms')
    list_filter = ('star_rating', 'destination__country')
    search_fields = ('name', 'destination__name', 'address')
    readonly_fields = ('created_at',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'hotel', 'user', 'check_in', 'check_out', 'nights', 'status', 'total_price')
    list_filter = ('status', 'check_in')
    search_fields = ('hotel__name', 'user__username')
    list_editable = ('status',)
    readonly_fields = ('total_price', 'created_at')
    date_hierarchy = 'check_in'
