from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse

from destinations.models import Destination
from trips.models import Trip


class Hotel(models.Model):
    """A hotel/accommodation option tied to a destination."""

    STAR_CHOICES = [(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(1, 6)]

    name = models.CharField(max_length=150)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='hotels')
    address = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='hotels/', blank=True, null=True)
    star_rating = models.PositiveSmallIntegerField(choices=STAR_CHOICES, default=3)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2,
                                           validators=[MinValueValidator(0)])
    amenities = models.CharField(max_length=400, blank=True,
                                  help_text='Comma-separated, e.g. WiFi, Pool, Breakfast, Parking')
    total_rooms = models.PositiveIntegerField(default=10)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-star_rating', 'name']

    def __str__(self):
        return f'{self.name} ({self.destination.city})'

    def get_absolute_url(self):
        return reverse('hotels:detail', kwargs={'pk': self.pk})

    @property
    def display_image_url(self):
        """Return an uploaded photo, or a destination-appropriate hotel photo."""
        if self.image:
            return self.image.url

        hotel_photos = [
            'https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1200&q=85',
            'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=1200&q=85',
            'https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?auto=format&fit=crop&w=1200&q=85',
            'https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?auto=format&fit=crop&w=1200&q=85',
            'https://images.unsplash.com/photo-1606402179428-a579de2f3c0d?auto=format&fit=crop&w=1200&q=85',
            'https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=1200&q=85',
        ]
        # A name-based index keeps the fallback consistent for a hotel.
        return hotel_photos[sum(map(ord, self.name)) % len(hotel_photos)]

    @property
    def amenities_list(self):
        return [a.strip() for a in self.amenities.split(',') if a.strip()]

    @property
    def average_rating(self):
        # simple derived rating placeholder based on star_rating; could link a review system too
        return self.star_rating


class Booking(models.Model):
    """A user's hotel reservation, optionally attached to a Trip."""

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='bookings')
    trip = models.ForeignKey(Trip, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(20)])
    rooms = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(1)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Booking #{self.pk} - {self.hotel.name} ({self.user.username})'

    def clean(self):
        if self.check_in and self.check_out and self.check_out <= self.check_in:
            raise ValidationError('Check-out date must be after the check-in date.')

    def save(self, *args, **kwargs):
        if self.check_in and self.check_out and self.hotel_id:
            nights = (self.check_out - self.check_in).days
            self.total_price = nights * self.rooms * self.hotel.price_per_night
        super().save(*args, **kwargs)

    @property
    def nights(self):
        return (self.check_out - self.check_in).days
