from django import forms

class RegisterForm(forms.ModelForm):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField()
    password = forms.CharField(max_length=100)
    repeat_password = forms.CharField(max_length=100)

class LoginForm(forms.ModelForm):
    name = forms.CharField(max_length=100)
    password = forms.CharField(max_length=100)