from django.shortcuts import render, redirect
from .forms import WordForm

# Create your views here.
def home_view(request):
    return render(request, 'mainApp/index.html')

def submit_view(request):
    if request.method == "POST":
        word = WordForm(request.POST)
        if word.is_valid():
            word.save()
    else:
        word = WordForm()
    return redirect('home')