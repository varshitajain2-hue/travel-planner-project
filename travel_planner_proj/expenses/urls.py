from django.urls import path

from . import views

app_name = 'expenses'

urlpatterns = [
    path('trip/<int:trip_pk>/', views.expense_summary, name='summary'),
    path('trip/<int:trip_pk>/add/', views.add_expense, name='add'),
    path('trip/<int:trip_pk>/<int:pk>/edit/', views.edit_expense, name='edit'),
    path('trip/<int:trip_pk>/<int:pk>/delete/', views.delete_expense, name='delete'),

    path('trip/<int:trip_pk>/budget/add/', views.add_budget, name='add_budget'),
    path('trip/<int:trip_pk>/budget/<int:pk>/delete/', views.delete_budget, name='delete_budget'),
]
