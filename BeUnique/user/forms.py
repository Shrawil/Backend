from django import forms
from .models import User

class RegisterForm(forms.Form):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField()
    password = forms.CharField(max_length=100)
    repeat_password = forms.CharField(max_length=100)
    class Meta:
            model = User
            fields = ['name', 'password']

class LoginForm(forms.ModelForm):
    name = forms.CharField(max_length=100)
    password = forms.CharField(max_length=100)