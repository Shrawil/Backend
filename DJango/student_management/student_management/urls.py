from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),   # teachers use this
    path('', include('students.urls')),  # students use this
]
