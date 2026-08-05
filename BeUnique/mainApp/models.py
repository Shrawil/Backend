from django.db import models

# Create your models here.
class Words(models.Model):
    word = models.CharField(max_length=100)
    created_at = models.TimeField(auto_created=True)