from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from trips.models import Trip
from .forms import PackingItemForm
from .models import PackingItem


@login_required
def packing_list(request, trip_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    items = trip.packing_items.all()
    form = PackingItemForm()

    if request.method == 'POST':
        form = PackingItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.trip = trip
            item.save()
            messages.success(request, f'"{item.name}" added to your packing list.')
            return redirect('packing:list', trip_pk=trip.pk)

    context = {
        'trip': trip,
        'items': items,
        'form': form,
        'packed_count': items.filter(is_packed=True).count(),
        'total_count': items.count(),
        'essential_pending': items.filter(is_essential=True, is_packed=False),
    }
    return render(request, 'packing/packing_list.html', context)


@login_required
@require_POST
def toggle_packed(request, trip_pk, pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    item = get_object_or_404(PackingItem, pk=pk, trip=trip)
    item.is_packed = not item.is_packed
    item.save(update_fields=['is_packed'])
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'is_packed': item.is_packed, 'progress': trip.packing_progress})
    return redirect('packing:list', trip_pk=trip.pk)


@login_required
def delete_item(request, trip_pk, pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    item = get_object_or_404(PackingItem, pk=pk, trip=trip)
    item.delete()
    messages.success(request, 'Item removed from packing list.')
    return redirect('packing:list', trip_pk=trip.pk)
