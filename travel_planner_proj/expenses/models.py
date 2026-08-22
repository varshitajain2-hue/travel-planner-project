from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.db import models

from trips.models import Trip


class ExpenseCategory(models.Model):
    """Reusable expense categories, e.g. Food, Transport, Lodging, Shopping."""

    name = models.CharField(max_length=50, unique=True)
    icon = models.CharField(max_length=50, default='bi-wallet2', help_text='Bootstrap Icons class name')
    color = models.CharField(max_length=7, default='#0d6efd', help_text='Hex color used in charts')

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Expense Categories'

    def __str__(self):
        return self.name


class Expense(models.Model):
    """A single recorded expense linked to a trip."""

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='expenses')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='expenses')
    category = models.ForeignKey(ExpenseCategory, on_delete=models.SET_NULL, null=True, related_name='expenses')
    title = models.CharField(max_length=150)
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.01)])
    date = models.DateField()
    notes = models.TextField(blank=True)
    receipt_image = models.ImageField(upload_to='receipts/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f'{self.title} - ${self.amount}'


class Budget(models.Model):
    """Planned spend per category for a trip, compared against actual Expense totals."""

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='budgets')
    category = models.ForeignKey(ExpenseCategory, on_delete=models.CASCADE, related_name='budgets')
    planned_amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])

    class Meta:
        unique_together = ('trip', 'category')
        ordering = ['category__name']

    def __str__(self):
        return f'{self.trip.title} - {self.category.name}: ${self.planned_amount}'

    @property
    def actual_spent(self):
        return self.trip.expenses.filter(category=self.category).aggregate(
            models.Sum('amount'))['amount__sum'] or 0

    @property
    def remaining(self):
        return self.planned_amount - self.actual_spent

    @property
    def percent_used(self):
        if self.planned_amount == 0:
            return 0
        return min(round((self.actual_spent / self.planned_amount) * 100), 999)
