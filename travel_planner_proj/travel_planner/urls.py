"""
travel_planner URL Configuration
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from . import views

# ---- Admin site customization ----
admin.site.site_header = 'Travel Planner Administration'
admin.site.site_title = 'Travel Planner Admin'
admin.site.index_title = 'Manage Destinations, Trips, Hotels & More'

urlpatterns = [
    path('admin/', admin.site.urls),

    # Public landing page
    path('', views.home, name='home'),

    # Apps
    path('accounts/', include('accounts.urls')),
    path('destinations/', include('destinations.urls')),
    path('trips/', include('trips.urls')),
    path('hotels/', include('hotels.urls')),
    path('expenses/', include('expenses.urls')),
    path('packing/', include('packing.urls')),
    path('notes/', include('notes.urls')),
    path('reviews/', include('reviews.urls')),
    path('dashboard/', include('dashboard.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

# Custom error handlers (optional, used when DEBUG=False)
handler404 = 'travel_planner.views.custom_404'
handler500 = 'travel_planner.views.custom_500'
