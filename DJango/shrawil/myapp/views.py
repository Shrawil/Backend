from django.shortcuts import render, redirect
from .models import Image

# Create your views here.
def home(request):
    query = request.GET.get("q", "")
    if query:
        images = Image.objects.filter(
            name__icontains=query
        )
        return render(
            request,
            "home.html",
            { 
                "images":images,
                "query":query
            }
        )
    images = Image.objects.all()
    return render(
        request,
        "home.html",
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
        return redirect("home")
    return render(
        request,
        "upload_form.html"
    )

def delete(request, id):
    item = Image.objects.get(id=id)
    item.delete()
    return redirect("home")