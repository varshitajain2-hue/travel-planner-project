from django.contrib import admin
from .models import Expense, Budget, ExpenseCategory


@admin.register(ExpenseCategory)
class ExpenseCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'color')
    search_fields = ('name',)


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('title', 'trip', 'user', 'category', 'amount', 'date')
    list_filter = ('category', 'date')
    search_fields = ('title', 'trip__title', 'user__username')
    date_hierarchy = 'date'


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ('trip', 'category', 'planned_amount', 'actual_spent', 'percent_used')
    list_filter = ('category',)
    search_fields = ('trip__title',)
