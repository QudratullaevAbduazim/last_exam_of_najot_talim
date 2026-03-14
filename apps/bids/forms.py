from django import forms
from .models import Bid

class BidForm(forms.ModelForm):
    class Meta:
        model  = Bid
        fields = ['price', 'message']
        widgets = {
            'price':   forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Narxingiz ($)', 'min': '1'}),
            'message': forms.Textarea(attrs={'class': 'form-input', 'rows': 4, 'placeholder': "O'zingiz va loyiha haqida..."}),
        }
        labels = {'price': 'Narx ($)', 'message': 'Xabar'}
