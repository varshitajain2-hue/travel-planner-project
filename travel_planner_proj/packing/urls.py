from django.urls import path

from . import views

app_name = 'packing'

urlpatterns = [
    path('trip/<int:trip_pk>/', views.packing_list, name='list'),
    path('trip/<int:trip_pk>/<int:pk>/toggle/', views.toggle_packed, name='toggle'),
    path('trip/<int:trip_pk>/<int:pk>/delete/', views.delete_item, name='delete'),
]
