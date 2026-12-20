from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("lesson/<slug:slug>/", views.lesson, name="lesson"),
    path("progress/", views.progress, name="progress"),
    path("resources/", views.resources, name="resources"),
    path("signup/", views.signup, name="signup"),
]
