from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import sessions
from .models import User

# Create your views here.
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = get_object_or_404(
            User,
            username=username
        )
        if user.password == password:
            request.sessions["username"] = user.username
            return redirect("home")        
    return render(
        request, 
        "login.html"
    )

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        repeat_password = request.POST.get("repeat_password")
        department = request.POST.get("department")
        year = request.POST.get("year")
        if User.objects.filter(username=username).first():
            return render(
                request,
                "register.html",
                {
                    "error":"Username already exists!",
                }
            )
        else:
            if password != repeat_password:
                return render(
                    request,
                    "register.html",
                    {
                        "error":"Password did not match!",
                    }
                )
            User.objects.create(
                username=username,
                password=password,
                department=department,
                year=year
            )
            request.session["user"] = username
            return redirect("home")
    return render(
        request,
        "register.html"
    )