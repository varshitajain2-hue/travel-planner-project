from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'country', 'travel_style', 'phone_number', 'created_at')
    list_filter = ('travel_style', 'country')
    search_fields = ('user__username', 'user__email', 'country')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Account', {'fields': ('user',)}),
        ('Profile Details', {'fields': ('avatar', 'bio', 'phone_number', 'country', 'date_of_birth', 'travel_style')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
