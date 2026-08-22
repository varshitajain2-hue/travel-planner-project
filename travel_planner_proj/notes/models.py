from django.db import models

from trips.models import Trip


class TravelNote(models.Model):
    """A free-form note attached to a trip (journal entry, reminders, tips...)."""

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='travel_notes')
    title = models.CharField(max_length=150)
    content = models.TextField()
    is_pinned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_pinned', '-created_at']

    def __str__(self):
        return self.title
