from django.contrib import admin
from .models import Progress, Resource

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "kind", "category", "done_by_me")
    list_filter = ("kind", "category", "done_by_me")

admin.site.register(Progress)
