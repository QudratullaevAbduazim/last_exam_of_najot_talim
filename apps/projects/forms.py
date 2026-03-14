from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model  = Project
        fields = ['title', 'description', 'budget', 'deadline']
        widgets = {
            'title':       forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Loyiha sarlavhasi'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 5, 'placeholder': 'Batafsil tavsif...'}),
            'budget':      forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'min': '1'}),
            'deadline':    forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
        }
        labels = {'title': 'Sarlavha', 'description': 'Tavsif', 'budget': 'Byudjet ($)', 'deadline': 'Muddat'}
