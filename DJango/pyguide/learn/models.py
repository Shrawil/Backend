from django.conf import settings
from django.db import models

class Progress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    exercise_id = models.CharField(max_length=20)
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ("user", "exercise_id")

class Resource(models.Model):
    KINDS = [("course", "Course"), ("certificate", "Certificate"), ("other", "Other")]
    title = models.CharField(max_length=150)
    url = models.URLField()
    kind = models.CharField(max_length=12, choices=KINDS, default="course")
    category = models.CharField(max_length=60, default="General")
    notes = models.CharField(max_length=250, blank=True)
    done_by_me = models.BooleanField("I completed this", default=False)
    class Meta:
        ordering = ["category", "-done_by_me", "title"]
    def __str__(self):
        return self.title
