from django.urls import path
from . import views 

urlpatterns = [
    path(
        '',
        views.home,
        name='home'
    ),
    path(
        'create_report/',
        views.create_report,
        name='create_report'
    ),
]
