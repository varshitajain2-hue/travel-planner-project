from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    """Groups destinations, e.g. Beach, Mountain, City, Adventure."""

    name = models.CharField(max_length=50, unique=True)
    icon = models.CharField(max_length=50, default='bi-geo-alt', help_text='Bootstrap Icons class name')

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class Destination(models.Model):
    """A travel destination that users can browse, favorite, and add to trips."""

    BUDGET_LEVEL_CHOICES = [
        ('$', 'Budget Friendly'),
        ('$$', 'Moderate'),
        ('$$$', 'Premium'),
        ('$$$$', 'Luxury'),
    ]

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='destinations')
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/', blank=True, null=True)
    best_season = models.CharField(max_length=100, blank=True, help_text='e.g. Oct - Mar')
    average_cost_per_day = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    budget_level = models.CharField(max_length=4, choices=BUDGET_LEVEL_CHOICES, default='$$')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='destinations_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', 'name']
        indexes = [models.Index(fields=['city', 'country'])]

    def __str__(self):
        return f'{self.name}, {self.country}'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f'{self.name}-{self.city}')
            slug = base_slug
            counter = 1
            while Destination.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('destinations:detail', kwargs={'slug': self.slug})

    @property
    def average_rating(self):
        agg = self.reviews.aggregate(models.Avg('rating'))['rating__avg']
        return round(agg, 1) if agg else 0

    @property
    def review_count(self):
        return self.reviews.count()
