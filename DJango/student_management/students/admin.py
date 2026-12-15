from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import Attendance, Department, Report, Result, Student, Subject, Teacher

admin.site.site_header = "Student Management - Teacher Panel"


# --- Creating a student account -------------------------------------------
# Admin -> Users -> Add user: the login details AND the student details
# are filled in on the same page.
class StudentInline(admin.StackedInline):
    model = Student
    extra = 1
    max_num = 1
    can_delete = False


class CustomUserAdmin(UserAdmin):
    inlines = [StudentInline]


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


# --- Managing a student's results / attendance / reports -------------------
class ResultInline(admin.TabularInline):
    model = Result
    extra = 1


class AttendanceInline(admin.TabularInline):
    model = Attendance
    extra = 1


class ReportInline(admin.TabularInline):
    model = Report
    extra = 1


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_number", "full_name", "department", "semester", "year")
    list_filter = ("department", "semester", "year")
    search_fields = ("roll_number", "full_name")
    inlines = [ResultInline, AttendanceInline, ReportInline]


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("name", "department", "subject", "email")
    list_filter = ("department",)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "department", "semester")
    list_filter = ("department", "semester")


admin.site.register(Department)
