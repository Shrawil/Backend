from django.shortcuts import render
from .models import Image

# Create your views here.
def home(request):
    return render(
        request,
        "home.html"
    )

def upload(request):
    images = Image.objects.all()
    return render(
        request,
        "upload.html",
        { "images":images }
    )

def upload_form(request):
    if request.method == "POST":
        # No signal
        name = request.POST.get("name")
        file = request.FILES.get("file")
        Image.objects.create(
            name=name,
            file=file
        )
    return render(
        request,
        "upload_form.html"
    )