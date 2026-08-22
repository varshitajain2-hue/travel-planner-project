from django.urls import path

from . import views

app_name = 'reviews'

urlpatterns = [
    path('favorites/', views.FavoriteListView.as_view(), name='favorite_list'),
    path('destination/<slug:slug>/review/', views.add_review, name='add_review'),
    path('review/<int:pk>/delete/', views.delete_review, name='delete_review'),
    path('destination/<slug:slug>/favorite/', views.toggle_favorite, name='toggle_favorite'),
]
