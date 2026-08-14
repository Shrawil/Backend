from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.id}: {self.name} | {self.age} | {self.address}"