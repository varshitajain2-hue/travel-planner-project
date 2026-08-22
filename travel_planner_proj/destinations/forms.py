from django import forms

from .models import Destination, Category


class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = [
            'name', 'city', 'country', 'category', 'description', 'image',
            'best_season', 'average_cost_per_day', 'budget_level',
            'latitude', 'longitude', 'is_featured',
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Santorini'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'best_season': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Apr - Jun'}),
            'average_cost_per_day': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'budget_level': forms.Select(attrs={'class': 'form-select'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control', 'step': 'any'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control', 'step': 'any'}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_average_cost_per_day(self):
        cost = self.cleaned_data['average_cost_per_day']
        if cost < 0:
            raise forms.ValidationError('Average cost cannot be negative.')
        return cost


class DestinationSearchForm(forms.Form):
    """Search & filter form used on the destination list page."""

    q = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'form-control', 'placeholder': 'Search destinations, cities, countries...'
    }))
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(), required=False, empty_label='All Categories',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    budget_level = forms.ChoiceField(
        choices=[('', 'Any Budget')] + Destination.BUDGET_LEVEL_CHOICES, required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    sort = forms.ChoiceField(
        choices=[
            ('name', 'Name (A-Z)'),
            ('-created_at', 'Newest First'),
            ('average_cost_per_day', 'Price: Low to High'),
            ('-average_cost_per_day', 'Price: High to Low'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
