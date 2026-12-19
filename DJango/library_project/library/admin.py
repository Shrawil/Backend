from django.contrib import admin

from .models import Book, Category

admin.site.site_header = "Library Archive - Admin"


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "price", "added_on")
    list_filter = ("category",)
    search_fields = ("title", "author")


admin.site.register(Category)
