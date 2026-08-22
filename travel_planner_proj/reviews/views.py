from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import ListView

from destinations.models import Destination
from .forms import ReviewForm
from .models import Favorite, Review


@login_required
def add_review(request, slug):
    """Create (or update) the current user's review for a destination."""
    destination = get_object_or_404(Destination, slug=slug)
    existing = Review.objects.filter(destination=destination, user=request.user).first()

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=existing)
        if form.is_valid():
            review = form.save(commit=False)
            review.destination = destination
            review.user = request.user
            review.save()
            messages.success(request, 'Thanks! Your review has been saved.')
        else:
            messages.error(request, 'Please correct the errors in your review.')
    return redirect('destinations:detail', slug=slug)


@login_required
def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk, user=request.user)
    slug = review.destination.slug
    review.delete()
    messages.success(request, 'Your review was removed.')
    return redirect('destinations:detail', slug=slug)


@login_required
def toggle_favorite(request, slug):
    """Add or remove a destination from the user's favorites list."""
    destination = get_object_or_404(Destination, slug=slug)
    favorite, created = Favorite.objects.get_or_create(user=request.user, destination=destination)
    if not created:
        favorite.delete()
        messages.info(request, f'Removed {destination.name} from favorites.')
    else:
        messages.success(request, f'Added {destination.name} to favorites!')
    next_url = request.POST.get('next') or request.GET.get('next')
    if next_url:
        return redirect(next_url)
    return redirect('destinations:detail', slug=slug)


class FavoriteListView(ListView):
    """Shows the logged-in user's saved/favorited destinations."""

    model = Favorite
    template_name = 'reviews/favorite_list.html'
    context_object_name = 'favorites'
    paginate_by = 12

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user).select_related('destination')
