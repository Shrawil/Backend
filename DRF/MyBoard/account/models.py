from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    username = models.CharField(max_length=20, unique=True)
    pfp = models.ImageField(upload_to="profile_pics/", blank=True, null=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    role = models.CharField(max_length=20, default="member")
    bio = models.TextField(blank=True)