from django.db import models

from trips.models import Trip


class PackingItem(models.Model):
    """A single item on a trip's packing checklist."""

    CATEGORY_CHOICES = [
        ('clothing', 'Clothing'),
        ('toiletries', 'Toiletries'),
        ('electronics', 'Electronics'),
        ('documents', 'Documents'),
        ('medication', 'Medication'),
        ('accessories', 'Accessories'),
        ('other', 'Other'),
    ]

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='packing_items')
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    quantity = models.PositiveSmallIntegerField(default=1)
    is_packed = models.BooleanField(default=False)
    is_essential = models.BooleanField(default=False, help_text='Mark critical items like passport, tickets')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['is_packed', 'category', 'name']

    def __str__(self):
        return f'{self.name} ({"packed" if self.is_packed else "pending"})'
