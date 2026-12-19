from django.core.validators import FileExtensionValidator
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="books")
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0, help_text="Enter 0 for a free book")
    description = models.TextField(blank=True)
    pdf = models.FileField(upload_to="books/", validators=[FileExtensionValidator(["pdf"])])
    added_on = models.DateTimeField(auto_now_add=True)  # used for newest / oldest

    def __str__(self):
        return self.title
