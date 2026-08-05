from django.shortcuts import render
from .forms import WordForm
from .models import Words

# Create your views here.
def home_view(request):
    message = ""
    if request.method == "POST":
        word = request.POST.get("word")
        if Words.objects.filter(word=word).exists():
            message = "The word already exists! Try harder."
        else:
            Words.objects.create(word=word)
            message = "A new word has been added!"
    else:
        word = WordForm()
    return render(request, 'mainApp/index.html', {"message":message})