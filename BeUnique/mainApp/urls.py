from django.urls import path 
from . import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("submit/", views.submit_view, name="submit"),
]
