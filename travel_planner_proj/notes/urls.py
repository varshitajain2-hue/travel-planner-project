from django.urls import path

from . import views

app_name = 'notes'

urlpatterns = [
    path('trip/<int:trip_pk>/', views.note_list, name='list'),
    path('trip/<int:trip_pk>/<int:pk>/edit/', views.edit_note, name='edit'),
    path('trip/<int:trip_pk>/<int:pk>/delete/', views.delete_note, name='delete'),
]
