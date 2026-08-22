from django.shortcuts import render
from destinations.models import Destination


def custom_404(request, exception=None):
    return render(request, '404.html', status=404)


def custom_500(request):
    return render(request, '500.html', status=500)


def home(request):
    featured = Destination.objects.filter(is_featured=True)[:6]
    if featured.count() < 3:
        featured = Destination.objects.all()[:6]
    return render(request, 'home.html', {'featured_destinations': featured})
