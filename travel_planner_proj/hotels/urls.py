from django.urls import path

from . import views

app_name = 'hotels'

urlpatterns = [
    path('', views.HotelListView.as_view(), name='list'),
    path('add/', views.HotelCreateView.as_view(), name='create'),
    path('bookings/', views.MyBookingsListView.as_view(), name='my_bookings'),
    path('bookings/<int:pk>/cancel/', views.BookingCancelView.as_view(), name='cancel_booking'),
    path('<int:pk>/', views.HotelDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.HotelUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.HotelDeleteView.as_view(), name='delete'),
    path('<int:hotel_pk>/book/', views.BookingCreateView.as_view(), name='book'),
]
