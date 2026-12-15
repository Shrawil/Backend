from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render

from .models import Student, Subject


@login_required
def dashboard(request):
    # Always built from request.user, so a student can only ever see their own data.
    student = Student.objects.filter(user=request.user).select_related("department").first()
    if student is None:
        return render(request, "students/no_profile.html")

    attendance = student.attendance_records.select_related("subject")
    totals = attendance.aggregate(held=Sum("classes_held"), attended=Sum("classes_attended"))
    overall_attendance = None
    if totals["held"]:
        overall_attendance = round(totals["attended"] * 100 / totals["held"], 1)

    context = {
        "student": student,
        "subjects": Subject.objects.filter(department=student.department, semester=student.semester),
        "results": student.results.select_related("subject"),
        "teachers": student.department.teachers.all(),
        "reports": student.reports.select_related("teacher"),
        "attendance": attendance,
        "overall_attendance": overall_attendance,
    }
    return render(request, "students/dashboard.html", context)
