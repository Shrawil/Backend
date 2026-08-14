from django.urls import path
from . import views
urlpatterns=[
    path('', views.index, name='index'), 
    path('show/', views.show, name="show"),
    path('delete/', views.delete, name="delete"),
    path('delete_item/<int:user_id>/', views.delete_item, name="delete_item"),
    path('registration/', views.registration, name='registration'),
]