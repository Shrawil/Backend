from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('login/', views.login_view, name="login"),
    path('register/', views.register_view, name="register"),
    path('logout/', views.logout_view, name="logout"),
    path('user_info/', views.user_info, name="user_info"),
    path('edit_user/', views.edit_user, name="edit_user"),
]
