from django.shortcuts import render
from django.contrib import sessions

# Create your views here.
def home(request):
    username = request.session.get("username")
    return render(
        request,
        "home.html",
        {"username":username}
    )

def create_report(request):
    return render(
        request, 
        "create_report.html"
    )