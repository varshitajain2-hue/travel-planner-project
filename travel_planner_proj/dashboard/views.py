import json
from datetime import date
from decimal import Decimal

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Count
from django.views.generic import TemplateView

from expenses.models import Expense
from hotels.models import Booking
from packing.models import PackingItem
from trips.models import Trip


def _decimal_default(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError


class DashboardView(LoginRequiredMixin, TemplateView):
    """Personal dashboard summarizing all of a user's travel activity, with Chart.js visuals."""

    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        trips = Trip.objects.filter(user=user)
        today = date.today()

        # Headline stats
        context['total_trips'] = trips.count()
        context['upcoming_trips'] = trips.filter(start_date__gte=today).order_by('start_date')[:5]
        context['ongoing_trips'] = trips.filter(start_date__lte=today, end_date__gte=today)
        context['total_spent'] = Expense.objects.filter(user=user).aggregate(Sum('amount'))['amount__sum'] or 0
        context['total_budget'] = trips.aggregate(Sum('total_budget'))['total_budget__sum'] or 0
        context['total_bookings'] = Booking.objects.filter(user=user).count()
        context['countries_count'] = trips.exclude(destination__isnull=True).values(
            'destination__country').distinct().count()

        # Trips by status -> doughnut chart
        status_counts = trips.values('status').annotate(count=Count('id')).order_by('status')
        status_map = dict(Trip.STATUS_CHOICES)
        context['trip_status_chart'] = json.dumps({
            'labels': [status_map.get(s['status'], s['status']) for s in status_counts],
            'values': [s['count'] for s in status_counts],
        })

        # Expenses by category across all trips -> pie chart
        category_totals = (
            Expense.objects.filter(user=user)
            .values('category__name', 'category__color')
            .annotate(total=Sum('amount'))
            .order_by('-total')
        )
        context['expense_category_chart'] = json.dumps({
            'labels': [c['category__name'] or 'Uncategorized' for c in category_totals],
            'values': [float(c['total']) for c in category_totals],
            'colors': [c['category__color'] or '#6c757d' for c in category_totals],
        }, default=_decimal_default)

        # Spending per trip -> bar chart (last 8 trips)
        recent_trips = trips.order_by('-start_date')[:8]
        context['trip_spending_chart'] = json.dumps({
            'labels': [t.title for t in recent_trips],
            'budget': [float(t.total_budget) for t in recent_trips],
            'spent': [float(t.total_spent) for t in recent_trips],
        }, default=_decimal_default)

        # Packing readiness across active trips
        active_trips = trips.exclude(status='completed').exclude(status='cancelled')
        context['packing_overview'] = [
            {'trip': t, 'progress': t.packing_progress} for t in active_trips
        ]

        return context
