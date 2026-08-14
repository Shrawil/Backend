from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TestViewSet

router = DefaultRouter()

router.register("test", TestViewSet, basename="test")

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