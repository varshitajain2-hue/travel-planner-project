from django import forms

from .models import Trip, ItineraryDay, ItineraryActivity


class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = [
            'title', 'destination', 'destination_name', 'start_date', 'end_date',
            'status', 'cover_image', 'total_budget', 'notes',
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Summer in Japan'}),
            'destination': forms.Select(attrs={'class': 'form-select'}),
            'destination_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Or type a custom destination'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'cover_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'total_budget': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start_date')
        end = cleaned_data.get('end_date')
        if start and end and end < start:
            raise forms.ValidationError('End date cannot be before the start date.')
        if not cleaned_data.get('destination') and not cleaned_data.get('destination_name'):
            raise forms.ValidationError('Please select a destination or enter a custom destination name.')
        return cleaned_data


class ItineraryDayForm(forms.ModelForm):
    class Meta:
        model = ItineraryDay
        fields = ['date', 'title']
        widgets = {
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Day theme (optional)'}),
        }


class ItineraryActivityForm(forms.ModelForm):
    class Meta:
        model = ItineraryActivity
        fields = ['time', 'title', 'activity_type', 'location', 'description', 'estimated_cost']
        widgets = {
            'time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'activity_type': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'estimated_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }
