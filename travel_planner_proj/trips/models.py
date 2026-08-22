from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse

from destinations.models import Destination


class Trip(models.Model):
    """A user-planned trip, optionally linked to a catalog Destination."""

    STATUS_CHOICES = [
        ('planning', 'Planning'),
        ('booked', 'Booked'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='trips')
    title = models.CharField(max_length=150)
    destination = models.ForeignKey(Destination, on_delete=models.SET_NULL, null=True, blank=True, related_name='trips')
    destination_name = models.CharField(max_length=150, blank=True, help_text='Used if not linked to a catalog destination')
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planning')
    cover_image = models.ImageField(upload_to='trips/', blank=True, null=True)
    total_budget = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f'{self.title} ({self.start_date} - {self.end_date})'

    def clean(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError('End date cannot be before the start date.')

    def get_absolute_url(self):
        return reverse('trips:detail', kwargs={'pk': self.pk})

    @property
    def duration_days(self):
        return (self.end_date - self.start_date).days + 1

    @property
    def display_destination(self):
        return self.destination.name if self.destination else self.destination_name

    @property
    def total_spent(self):
        return self.expenses.aggregate(models.Sum('amount'))['amount__sum'] or 0

    @property
    def budget_remaining(self):
        return self.total_budget - self.total_spent

    @property
    def packing_progress(self):
        total = self.packing_items.count()
        if total == 0:
            return 0
        packed = self.packing_items.filter(is_packed=True).count()
        return round((packed / total) * 100)


class ItineraryDay(models.Model):
    """One calendar day within a trip's itinerary."""

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='itinerary_days')
    date = models.DateField()
    title = models.CharField(max_length=150, blank=True, help_text='e.g. "Arrival & City Tour"')

    class Meta:
        ordering = ['date']
        unique_together = ('trip', 'date')

    def __str__(self):
        return f'{self.trip.title} - Day {self.date}'


class ItineraryActivity(models.Model):
    """A single scheduled activity within an itinerary day."""

    ACTIVITY_TYPE_CHOICES = [
        ('sightseeing', 'Sightseeing'),
        ('food', 'Food & Dining'),
        ('transport', 'Transport'),
        ('accommodation', 'Accommodation'),
        ('activity', 'Activity / Adventure'),
        ('other', 'Other'),
    ]

    day = models.ForeignKey(ItineraryDay, on_delete=models.CASCADE, related_name='activities')
    time = models.TimeField(blank=True, null=True)
    title = models.CharField(max_length=200)
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPE_CHOICES, default='sightseeing')
    location = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    estimated_cost = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    class Meta:
        ordering = ['time']

    def __str__(self):
        return self.title
