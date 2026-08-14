from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet

router = DefaultRouter()

router.register("book", BookViewSet, basename="book")

urlpatterns = [
    path("", include(router.urls)),
]


'''
from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.BookView.as_view()),
    path('books/<int:pk>/', views.BookDetail.as_view()),
]
'''

'''
urlpatterns = [
    path('hello/', views.home),
    path('books/', views.books),
    path('books/edit/<int:id>', views.edit_book),
    path('books/delete/<int:id>', views.delete_book),
]
'''