from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('library.urls')),
]

# Serves the uploaded PDFs while DEBUG = True (fine for a practical / local use)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
