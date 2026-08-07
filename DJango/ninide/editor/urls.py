from django.urls import path
from . import views
urlpatterns = [
    path('', views.editor, name='editor'),
    path('new_project/', views.create_project, name='new_project'),
    path('terminal/', views.terminal, name='terminal'),
]
