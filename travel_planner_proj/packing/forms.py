from django import forms

from .models import PackingItem


class PackingItemForm(forms.ModelForm):
    class Meta:
        model = PackingItem
        fields = ['name', 'category', 'quantity', 'is_essential']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Passport, Sunscreen, Charger'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'is_essential': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
