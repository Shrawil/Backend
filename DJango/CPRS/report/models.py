from django.db import models
from user.models import User

# Create your models here.
class Report(models.Model):
    subject = models.CharField(max_length=25)
    description = models.TextField()
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )
    issue_date = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False)