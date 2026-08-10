from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=255) # Due to Hashing password size can reach above 100
    department = models.CharField(
        max_length=4,
        choices = [
            ('BCA', 'BCA'), 
            ('BBA', 'BBA'), 
            ('BCOM', 'BCOM'), 
            ('BSC', 'BSC'),
        ]
    )
    year = models.IntegerField(
        choices = [
            (1, '1'),
            (2, '2'),
            (3, '3'),
        ]
    )