from django.urls import path
from . import views 

urlpatterns = [
    path(
        '',
        views.home,
        name='home'
    ),
    path(
        'reports/',
        views.reports,
        name='reports'
    ),
    path(
        'create_report/',
        views.create_report,
        name='create_report'
    ),
]
