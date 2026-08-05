from django import forms
from .models import Words

class WordForm(forms.ModelForm):
    word = forms.CharField(max_length=100)
    class Meta:
        model = Words
        fields = ["word"]