from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    rating = forms.ChoiceField(
        choices=[(i, f'{i} — ' + ['','Juda yomon','Yomon',"O'rtacha",'Yaxshi',"A'lo"][i]) for i in range(1,6)],
        widget=forms.RadioSelect(attrs={'class': 'rating-radio'}),
        label='Baho'
    )
    class Meta:
        model  = Review
        fields = ['rating', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'class': 'form-input', 'rows': 4, 'placeholder': 'Freelancer haqida fikringiz...'}),
        }
        labels = {'comment': 'Izoh'}
