from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from reviews.forms import ReviewForm
from reviews.models import Favorite, Review
from .forms import DestinationForm, DestinationSearchForm
from .models import Destination, Category


class DestinationListView(ListView):
    """Browse all destinations with search, category/budget filters, sorting, and pagination."""

    model = Destination
    template_name = 'destinations/destination_list.html'
    context_object_name = 'destinations'
    paginate_by = 9

    def get_queryset(self):
        queryset = Destination.objects.select_related('category').all()
        form = DestinationSearchForm(self.request.GET)
        if form.is_valid():
            q = form.cleaned_data.get('q')
            category = form.cleaned_data.get('category')
            budget_level = form.cleaned_data.get('budget_level')
            sort = form.cleaned_data.get('sort')

            if q:
                queryset = queryset.filter(
                    Q(name__icontains=q) | Q(city__icontains=q) | Q(country__icontains=q) | Q(description__icontains=q)
                )
            if category:
                queryset = queryset.filter(category=category)
            if budget_level:
                queryset = queryset.filter(budget_level=budget_level)
            if sort:
                queryset = queryset.order_by(sort)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = DestinationSearchForm(self.request.GET)
        context['categories'] = Category.objects.all()
        context['total_count'] = self.get_queryset().count()
        return context


class DestinationDetailView(DetailView):
    """Show full destination details, reviews, and the review submission form."""

    model = Destination
    template_name = 'destinations/destination_detail.html'
    context_object_name = 'destination'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        destination = self.object
        context['reviews'] = destination.reviews.select_related('user').order_by('-created_at')
        context['review_form'] = ReviewForm()
        user = self.request.user
        if user.is_authenticated:
            context['is_favorited'] = Favorite.objects.filter(user=user, destination=destination).exists()
            context['user_has_reviewed'] = Review.objects.filter(user=user, destination=destination).exists()
        return context


class DestinationCreateView(LoginRequiredMixin, CreateView):
    model = Destination
    form_class = DestinationForm
    template_name = 'destinations/destination_form.html'

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, f'"{form.instance.name}" was added to destinations.')
        return super().form_valid(form)


class DestinationUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Destination
    form_class = DestinationForm
    template_name = 'destinations/destination_form.html'

    def test_func(self):
        destination = self.get_object()
        return self.request.user.is_staff or destination.created_by == self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Destination updated successfully.')
        return super().form_valid(form)


class DestinationDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Destination
    template_name = 'destinations/destination_confirm_delete.html'
    success_url = reverse_lazy('destinations:list')

    def test_func(self):
        destination = self.get_object()
        return self.request.user.is_staff or destination.created_by == self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Destination deleted.')
        return super().form_valid(form)
