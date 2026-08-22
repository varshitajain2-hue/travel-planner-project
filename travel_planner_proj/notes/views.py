from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from trips.models import Trip
from .forms import TravelNoteForm
from .models import TravelNote


@login_required
def note_list(request, trip_pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    notes = trip.travel_notes.all()
    if request.method == 'POST':
        form = TravelNoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.trip = trip
            note.save()
            messages.success(request, 'Note saved.')
            return redirect('notes:list', trip_pk=trip.pk)
    else:
        form = TravelNoteForm()
    return render(request, 'notes/note_list.html', {'trip': trip, 'notes': notes, 'form': form})


@login_required
def edit_note(request, trip_pk, pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    note = get_object_or_404(TravelNote, pk=pk, trip=trip)
    if request.method == 'POST':
        form = TravelNoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, 'Note updated.')
            return redirect('notes:list', trip_pk=trip.pk)
    else:
        form = TravelNoteForm(instance=note)
    return render(request, 'notes/note_form.html', {'trip': trip, 'form': form, 'note': note})


@login_required
def delete_note(request, trip_pk, pk):
    trip = get_object_or_404(Trip, pk=trip_pk, user=request.user)
    note = get_object_or_404(TravelNote, pk=pk, trip=trip)
    note.delete()
    messages.success(request, 'Note deleted.')
    return redirect('notes:list', trip_pk=trip.pk)
