from .serializers import BookSerializer
from .models import Book
from rest_framework.response import Response
# from rest_framework.decorators import api_view
# from django.shortcuts import get_object_or_404
# from rest_framework.views import APIView
# from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
# from rest_framework.viewsets import ViewSet
#from rest_framework.viewsets import ModelViewSet

# Working with ModelViewSet
'''
class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
'''

# Working with ViewSet and Router
'''
class TestViewSet(ViewSet):
    def list(self, request):
        return Response({"message":"This is list endpoint!"})

    def create(self, request):
        return Response({"message":"This is create endpoint!"})'''


# Working with generics
'''
class BookView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookDetail(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
'''

# Working with APIView class.
'''
class BookView(APIView):
    def get(self, request):
        books = Book.objects.all()
        s = BookSerializer(
            books,
            many=True
        )
        return Response(s.data)

    def post(self, request):
        s = BookSerializer(
            Book,
            data=request.data
        )
        if s.is_valid():
            return Response(s.data)
        else:
            return Response(s.error)

class BookDetail(APIView):
    def put(self, request, id):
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

    def delete(self, request, id):
        book = get_object_or_404(Book, id=id)
        book.delete()

        return Response({
            "message": "Book deleted successfully!"
        })

'''
# Working api_view decorators
'''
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

@api_view(["GET", "DELETE"])
def delete_book(request, id):
    book = get_object_or_404(
        Book,
        id=id
    )
    book.delete()
    return Response(
        {
            "message":"Book deleted successfully."
        }
    )
'''