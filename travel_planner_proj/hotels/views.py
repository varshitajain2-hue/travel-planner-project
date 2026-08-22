from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from destinations.models import Destination
from .forms import HotelForm, BookingForm
from .models import Hotel, Booking


class HotelListView(ListView):
    """Browse hotels with search & filter by destination / star rating / price."""

    model = Hotel
    template_name = 'hotels/hotel_list.html'
    context_object_name = 'hotels'
    paginate_by = 9

    def get_queryset(self):
        queryset = Hotel.objects.select_related('destination').all()
        q = self.request.GET.get('q')
        destination_id = self.request.GET.get('destination')
        min_stars = self.request.GET.get('min_stars')
        max_price = self.request.GET.get('max_price')

        if q:
            queryset = queryset.filter(
                Q(name__icontains=q) | Q(destination__city__icontains=q) | Q(destination__country__icontains=q)
            )
        if destination_id:
            queryset = queryset.filter(destination_id=destination_id)
        if min_stars:
            queryset = queryset.filter(star_rating__gte=min_stars)
        if max_price:
            queryset = queryset.filter(price_per_night__lte=max_price)
        return queryset.order_by('-star_rating')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['destinations'] = Destination.objects.all()
        context['query'] = self.request.GET.get('q', '')
        return context


class HotelDetailView(DetailView):
    model = Hotel
    template_name = 'hotels/hotel_detail.html'
    context_object_name = 'hotel'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['booking_form'] = BookingForm(user=self.request.user)
        return context


class HotelCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Hotel
    form_class = HotelForm
    template_name = 'hotels/hotel_form.html'

    def test_func(self):
        return self.request.user.is_staff

    def form_valid(self, form):
        messages.success(self.request, f'Hotel "{form.instance.name}" added.')
        return super().form_valid(form)


class HotelUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Hotel
    form_class = HotelForm
    template_name = 'hotels/hotel_form.html'

    def test_func(self):
        return self.request.user.is_staff

    def form_valid(self, form):
        messages.success(self.request, 'Hotel updated.')
        return super().form_valid(form)


class HotelDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Hotel
    template_name = 'hotels/hotel_confirm_delete.html'
    success_url = reverse_lazy('hotels:list')

    def test_func(self):
        return self.request.user.is_staff


class BookingCreateView(LoginRequiredMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'hotels/booking_form.html'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hotel'] = get_object_or_404(Hotel, pk=self.kwargs['hotel_pk'])
        return context

    def form_valid(self, form):
        hotel = get_object_or_404(Hotel, pk=self.kwargs['hotel_pk'])
        form.instance.hotel = hotel
        form.instance.user = self.request.user
        form.instance.status = 'pending'
        messages.success(self.request, f'Booking request for {hotel.name} submitted!')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('hotels:my_bookings')


class MyBookingsListView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'hotels/booking_list.html'
    context_object_name = 'bookings'
    paginate_by = 10

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user).select_related('hotel', 'trip')


class BookingCancelView(LoginRequiredMixin, UpdateView):
    """Quickly cancel a booking (sets status to cancelled)."""
    model = Booking
    fields = []
    template_name = 'hotels/booking_confirm_cancel.html'
    success_url = reverse_lazy('hotels:my_bookings')

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def form_valid(self, form):
        form.instance.status = 'cancelled'
        messages.success(self.request, 'Booking cancelled.')
        return super().form_valid(form)
