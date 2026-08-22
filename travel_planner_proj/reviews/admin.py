from django.contrib import admin
from .models import Review, Favorite


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('destination', 'user', 'rating', 'title', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('destination__name', 'user__username', 'title', 'comment')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'destination', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'destination__name')
