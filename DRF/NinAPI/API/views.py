from django.shortcuts import render, get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view

# Create your views here.
@api_view(["GET", "POST"])
def home(request):
    if request.method == "GET":
        return Response(
            {
                "message":"Welcome to NinAPI",
                "method":request.method
            }
        )
    if request.method == "POST":
        return Response(
            {
                "message":"Hello " + request.data["name"],
                "method":request.method
            }
        )

from .models import Book
from .serializers import BookSerializer

@api_view(["GET", "POST"])
def books(request):
    if request.method == "POST":
        s = BookSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data)
        else:
            return Response(s.error)
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(["PUT"])
def edit_book(request, id):
    book = get_object_or_404(
        Book,
        id=id
    )
    s = BookSerializer(book, data=request.data)
    if s.is_valid():
        s.save()
        return Response(s.data)
    else:
        return Response(s.error)
