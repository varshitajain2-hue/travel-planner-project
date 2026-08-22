import json
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render

from trips.models import Trip
from .forms import ExpenseForm, BudgetForm
from .models import Expense, Budget, ExpenseCategory


def _decimal_default(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError


@login_required
def expense_summary(request, trip_pk):
    """Full expense tracker + budget planner dashboard for one trip, with Chart.js data."""
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    expenses = trip.expenses.select_related('category').order_by('-date')
    budgets = trip.budgets.select_related('category')

    category_totals = (
        expenses.values('category__name', 'category__color')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )
    chart_labels = [c['category__name'] or 'Uncategorized' for c in category_totals]
    chart_values = [float(c['total']) for c in category_totals]
    chart_colors = [c['category__color'] or '#6c757d' for c in category_totals]

    budget_labels = [b.category.name for b in budgets]
    budget_planned = [float(b.planned_amount) for b in budgets]
    budget_actual = [float(b.actual_spent) for b in budgets]

    context = {
        'trip': trip,
        'expenses': expenses,
        'budgets': budgets,
        'expense_form': ExpenseForm(),
        'budget_form': BudgetForm(),
        'total_spent': trip.total_spent,
        'chart_data': json.dumps({
            'labels': chart_labels, 'values': chart_values, 'colors': chart_colors,
        }, default=_decimal_default),
        'budget_chart_data': json.dumps({
            'labels': budget_labels, 'planned': budget_planned, 'actual': budget_actual,
        }, default=_decimal_default),
    }
    return render(request, 'expenses/expense_summary.html', context)


@login_required
def add_expense(request, trip_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, request.FILES)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.trip = trip
            expense.user = request.user
            expense.save()
            messages.success(request, f'Expense "{expense.title}" recorded.')
        else:
            messages.error(request, 'Please correct the errors in the expense form.')
    return redirect('expenses:summary', trip_pk=trip.pk)


@login_required
def edit_expense(request, trip_pk, pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    expense = get_object_or_404(Expense, pk=pk, trip=trip)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, request.FILES, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated.')
            return redirect('expenses:summary', trip_pk=trip.pk)
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'expenses/expense_form.html', {'form': form, 'trip': trip, 'expense': expense})


@login_required
def delete_expense(request, trip_pk, pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    expense = get_object_or_404(Expense, pk=pk, trip=trip)
    expense.delete()
    messages.success(request, 'Expense deleted.')
    return redirect('expenses:summary', trip_pk=trip.pk)


@login_required
def add_budget(request, trip_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    if request.method == 'POST':
        form = BudgetForm(request.POST)
        if form.is_valid():
            budget = form.save(commit=False)
            budget.trip = trip
            try:
                budget.save()
                messages.success(request, 'Budget category added.')
            except Exception:
                messages.error(request, 'A budget for that category already exists on this trip.')
        else:
            messages.error(request, 'Please correct the errors in the budget form.')
    return redirect('expenses:summary', trip_pk=trip.pk)


@login_required
def delete_budget(request, trip_pk, pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    budget = get_object_or_404(Budget, pk=pk, trip=trip)
    budget.delete()
    messages.success(request, 'Budget category removed.')
    return redirect('expenses:summary', trip_pk=trip.pk)
