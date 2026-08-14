from django.shortcuts import render, redirect
from .models import User

# Create your views here.
def index(request):
    return render (request,'index.html')

def registration(request):
    # If method of request is POST - 
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        ad = request.POST.get("ad")
        # User(name=, age=, address=)
        user = User(
            name=name,
            age=age,
            address=ad
        )
        # Creates a row in database's User table.
        user.save()
        return redirect("show")        
    return render(request, 'registration.html')

def show(request):
    users = User.objects.all() #Get all data from User table
    return render(
        request,
        "show.html",
        { "users":users }
    )

def delete(request):
    User.objects.all().delete()
    return redirect("show")

def delete_item(request, user_id):
    User.objects.get(id=user_id).delete()
    return redirect("show")

def edit(request, user_id):
    
    return render(
        request,
        "edit.html"
    )