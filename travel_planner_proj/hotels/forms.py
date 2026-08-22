from django import forms

from .models import Hotel, Booking


class HotelForm(forms.ModelForm):
    class Meta:
        model = Hotel
        fields = [
            'name', 'destination', 'address', 'description', 'image',
            'star_rating', 'price_per_night', 'amenities', 'total_rooms',
            'contact_email', 'contact_phone',
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'destination': forms.Select(attrs={'class': 'form-select'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'star_rating': forms.Select(attrs={'class': 'form-select'}),
            'price_per_night': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'amenities': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'WiFi, Pool, Breakfast...'}),
            'total_rooms': forms.NumberInput(attrs={'class': 'form-control'}),
            'contact_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control'}),
        }


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['trip', 'check_in', 'check_out', 'guests', 'rooms', 'special_requests']
        widgets = {
            'trip': forms.Select(attrs={'class': 'form-select'}),
            'check_in': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'check_out': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'guests': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'rooms': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'special_requests': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields['trip'].queryset = user.trips.all()
        self.fields['trip'].required = False
        self.fields['trip'].empty_label = 'No linked trip'

    def clean(self):
        cleaned_data = super().clean()
        check_in = cleaned_data.get('check_in')
        check_out = cleaned_data.get('check_out')
        if check_in and check_out and check_out <= check_in:
            raise forms.ValidationError('Check-out date must be after check-in date.')
        return cleaned_data
