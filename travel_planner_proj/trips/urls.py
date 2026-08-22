from django.urls import path

from . import views

app_name = 'trips'

urlpatterns = [
    path('', views.TripListView.as_view(), name='list'),
    path('add/', views.TripCreateView.as_view(), name='create'),
    path('<int:pk>/', views.TripDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.TripUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.TripDeleteView.as_view(), name='delete'),

    path('<int:trip_pk>/itinerary/add-day/', views.add_itinerary_day, name='add_day'),
    path('<int:trip_pk>/itinerary/day/<int:day_pk>/delete/', views.delete_itinerary_day, name='delete_day'),
    path('<int:trip_pk>/itinerary/day/<int:day_pk>/add-activity/', views.add_activity, name='add_activity'),
    path('<int:trip_pk>/itinerary/activity/<int:activity_pk>/delete/', views.delete_activity, name='delete_activity'),
]
