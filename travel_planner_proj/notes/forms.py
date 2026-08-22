from django import forms

from .models import TravelNote


class TravelNoteForm(forms.ModelForm):
    class Meta:
        model = TravelNote
        fields = ['title', 'content', 'is_pinned']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Note title'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Write your note...'}),
            'is_pinned': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
