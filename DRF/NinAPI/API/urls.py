from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.home),
    path('books/', views.books),
    path('books/<int:id>', views.edit_book),
]
