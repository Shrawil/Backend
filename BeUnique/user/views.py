from django.shortcuts import redirect, render
from .forms import RegisterForm, LoginForm
from .models import User

# Create your views here.
def register_view(request):
    if request.method == "POST":
        user = RegisterForm(request.POST)
        if user.is_valid():
            user.save()
            return render(request, 'mainApp/index.html', {'loggedIn':True})
    else:
        user = RegisterForm()
    return render(request, 'user/register.html', {'user':user})


def login_view(request):
    pass 
