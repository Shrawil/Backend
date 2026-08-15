from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import User

# Create your views here.
def home(request):
    return render(
        request,
        "home.html"
    )

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:    
            login(request, user)   
    return render(
        request, 
        "login.html"
    )

def register_view(request):
    return render(
        request,
        "register.html"
    )