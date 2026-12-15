from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator
from django.db import models

SEMESTERS = [(i, f"Semester {i}") for i in range(1, 9)]
YEARS = [(i, f"Year {i}") for i in range(1, 5)]
PASS_MARKS = 40


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="teachers")
    subject = models.CharField(max_length=100, blank=True, help_text="Subject they teach")
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    # The login account (username + password) lives in Django's built-in User.
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="students")
    semester = models.PositiveSmallIntegerField(choices=SEMESTERS)
    year = models.PositiveSmallIntegerField(choices=YEARS)

    def __str__(self):
        return f"{self.roll_number} - {self.full_name}"


class Subject(models.Model):
    """One subject of one department in one semester. The syllabus is just text."""
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="subjects")
    semester = models.PositiveSmallIntegerField(choices=SEMESTERS)
    syllabus = models.TextField(help_text="Topics, one per line")

    class Meta:
        ordering = ["department", "semester", "code"]

    def __str__(self):
        return f"{self.code} - {self.name}"


class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="results")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)], help_text="Out of 100")

    class Meta:
        unique_together = ("student", "subject")

    @property
    def passed(self):
        return self.marks >= PASS_MARKS

    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.code}: {self.marks}"


class Report(models.Model):
    """A remark written by a teacher about a student."""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="reports")
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    remark = models.TextField()
    created_at = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    def __str__(self):
        return f"Report for {self.student.roll_number} ({self.created_at})"


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance_records")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    classes_held = models.PositiveIntegerField()
    classes_attended = models.PositiveIntegerField()

    class Meta:
        unique_together = ("student", "subject")
        verbose_name_plural = "attendance"

    def clean(self):
        if self.classes_attended is not None and self.classes_held is not None:
            if self.classes_attended > self.classes_held:
                raise ValidationError("Classes attended cannot be more than classes held.")

    @property
    def percentage(self):
        if not self.classes_held:
            return 0
        return round(self.classes_attended * 100 / self.classes_held, 1)

    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.code}: {self.percentage}%"
