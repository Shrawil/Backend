from django.shortcuts import render
from django.shortcuts import get_object_or_404
from .models import User

# Create your views here.
def home(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = get_object_or_404(
            User,
            username=username
        )
        print(user)

        User.objects.create(
            username=username,
            password=password,
        )
        return render(
            request,
            'home.html',
            {
                "username":username
            }
        )

    return render(
        request,
        'home.html'
    )

