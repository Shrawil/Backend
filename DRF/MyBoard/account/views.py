from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import User
from .forms import UserForm

@login_required
def user_info(request):
    return render(
        request,
        "user_info.html",
        {"user":request.user}
    )

@login_required
def edit_user(request):
    return render(
        request,
        "edit_user.html",
        {"user":request.user}
    )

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
            return redirect("home") 
    return render(
        request, 
        "login.html"
    )

def register_view(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    form = UserForm()
    return render(
        request,
        "register.html",
        {"form":form}
    )

@login_required
def logout_view(request):
    logout(request)
    return redirect("home")