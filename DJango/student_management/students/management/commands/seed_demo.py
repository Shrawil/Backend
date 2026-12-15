from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from students.models import Attendance, Department, Report, Result, Student, Subject, Teacher


class Command(BaseCommand):
    help = "Create a little demo data (1 department, teachers, subjects, 1 student) for testing."

    def handle(self, *args, **options):
        dept, _ = Department.objects.get_or_create(name="Computer Applications")

        t1, _ = Teacher.objects.get_or_create(
            name="Dr. Sharma", department=dept,
            defaults={"subject": "Python", "email": "sharma@example.com"})
        Teacher.objects.get_or_create(
            name="Ms. Verma", department=dept,
            defaults={"subject": "Databases", "email": "verma@example.com"})

        py, _ = Subject.objects.get_or_create(
            code="BCA301", department=dept, semester=3,
            defaults={"name": "Python Programming",
                      "syllabus": "Variables and data types\nFunctions\nOOP\nFile handling"})
        db, _ = Subject.objects.get_or_create(
            code="BCA302", department=dept, semester=3,
            defaults={"name": "DBMS",
                      "syllabus": "ER model\nSQL queries\nNormalization\nTransactions"})

        user, created = User.objects.get_or_create(username="student1")
        if created:
            user.set_password("student123")
            user.save()

        student, _ = Student.objects.get_or_create(
            user=user,
            defaults={"full_name": "Demo Student", "roll_number": "BCA001",
                      "department": dept, "semester": 3, "year": 2})

        Result.objects.get_or_create(student=student, subject=py, defaults={"marks": 82})
        Result.objects.get_or_create(student=student, subject=db, defaults={"marks": 35})
        Attendance.objects.get_or_create(student=student, subject=py,
                                         defaults={"classes_held": 40, "classes_attended": 36})
        Attendance.objects.get_or_create(student=student, subject=db,
                                         defaults={"classes_held": 40, "classes_attended": 26})
        Report.objects.get_or_create(student=student, teacher=t1,
                                     defaults={"remark": "Good in practicals. Needs to improve in DBMS."})

        self.stdout.write(self.style.SUCCESS("Demo data ready. Login: student1 / student123"))
