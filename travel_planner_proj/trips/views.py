from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import TripForm, ItineraryDayForm, ItineraryActivityForm
from .models import Trip, ItineraryDay, ItineraryActivity


class TripListView(LoginRequiredMixin, ListView):
    """A user's personal list of trips, filterable by status."""

    model = Trip
    template_name = 'trips/trip_list.html'
    context_object_name = 'trips'
    paginate_by = 9

    def get_queryset(self):
        queryset = Trip.objects.filter(user=self.request.user).select_related('destination')
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_choices'] = Trip.STATUS_CHOICES
        context['current_status'] = self.request.GET.get('status', '')
        return context


class TripDetailView(LoginRequiredMixin, DetailView):
    model = Trip
    template_name = 'trips/trip_detail.html'
    context_object_name = 'trip'

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['itinerary_days'] = self.object.itinerary_days.prefetch_related('activities')
        context['day_form'] = ItineraryDayForm()
        context['activity_form'] = ItineraryActivityForm()
        context['expenses'] = self.object.expenses.order_by('-date')[:10]
        context['packing_items'] = self.object.packing_items.all()
        context['travel_notes'] = self.object.travel_notes.order_by('-created_at')
        context['bookings'] = self.object.bookings.select_related('hotel')
        return context


class TripCreateView(LoginRequiredMixin, CreateView):
    model = Trip
    form_class = TripForm
    template_name = 'trips/trip_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, f'Trip "{form.instance.title}" created! Start building your itinerary.')
        return super().form_valid(form)


class TripUpdateView(LoginRequiredMixin, UpdateView):
    model = Trip
    form_class = TripForm
    template_name = 'trips/trip_form.html'

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Trip updated successfully.')
        return super().form_valid(form)


class TripDeleteView(LoginRequiredMixin, DeleteView):
    model = Trip
    template_name = 'trips/trip_confirm_delete.html'
    success_url = reverse_lazy('trips:list')

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Trip deleted.')
        return super().form_valid(form)


@login_required
def add_itinerary_day(request, trip_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    if request.method == 'POST':
        form = ItineraryDayForm(request.POST)
        if form.is_valid():
            day = form.save(commit=False)
            day.trip = trip
            day.save()
            messages.success(request, 'Day added to itinerary.')
        else:
            messages.error(request, 'Could not add day: ' + str(form.errors))
    return redirect('trips:detail', pk=trip.pk)


@login_required
def delete_itinerary_day(request, trip_pk, day_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    day = get_object_or_404(ItineraryDay, pk=day_pk, trip=trip)
    day.delete()
    messages.success(request, 'Day removed from itinerary.')
    return redirect('trips:detail', pk=trip.pk)


@login_required
def add_activity(request, trip_pk, day_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    day = get_object_or_404(ItineraryDay, pk=day_pk, trip=trip)
    if request.method == 'POST':
        form = ItineraryActivityForm(request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.day = day
            activity.save()
            messages.success(request, 'Activity added.')
        else:
            messages.error(request, 'Could not add activity: ' + str(form.errors))
    return redirect('trips:detail', pk=trip.pk)


@login_required
def delete_activity(request, trip_pk, activity_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    activity = get_object_or_404(ItineraryActivity, pk=activity_pk, day__trip=trip)
    activity.delete()
    messages.success(request, 'Activity removed.')
    return redirect('trips:detail', pk=trip.pk)
