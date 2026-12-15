from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Department, Student


class PortalTests(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="CS")
        alice = User.objects.create_user("alice", password="pass12345")
        bob = User.objects.create_user("bob", password="pass12345")
        Student.objects.create(user=alice, full_name="Alice Aaa", roll_number="CS001",
                               department=self.dept, semester=3, year=2)
        Student.objects.create(user=bob, full_name="Bob Bbb", roll_number="CS002",
                               department=self.dept, semester=3, year=2)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, "/login/?next=/")

    def test_student_sees_only_own_info(self):
        self.client.login(username="alice", password="pass12345")
        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "Alice Aaa")
        self.assertContains(response, "CS001")
        self.assertNotContains(response, "Bob Bbb")

    def test_wrong_password_is_rejected(self):
        response = self.client.post(reverse("login"), {"username": "alice", "password": "wrong"})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout(self):
        self.client.login(username="alice", password="pass12345")
        self.client.post(reverse("logout"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_teacher_account_without_student_profile(self):
        User.objects.create_superuser("teacher", password="pass12345")
        self.client.login(username="teacher", password="pass12345")
        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "No student profile found")

    def test_teacher_can_create_student_from_admin(self):
        User.objects.create_superuser("teacher", password="pass12345")
        self.client.login(username="teacher", password="pass12345")
        data = {
            "username": "newkid", "password1": "Str0ngPass!234", "password2": "Str0ngPass!234",
            "usable_password": "true",
            "student-TOTAL_FORMS": "1", "student-INITIAL_FORMS": "0",
            "student-MIN_NUM_FORMS": "0", "student-MAX_NUM_FORMS": "1",
            "student-0-full_name": "New Kid", "student-0-roll_number": "CS010",
            "student-0-department": self.dept.pk, "student-0-semester": 1, "student-0-year": 1,
        }
        self.client.post(reverse("admin:auth_user_add"), data)
        self.assertTrue(Student.objects.filter(roll_number="CS010", user__username="newkid").exists())

    def test_student_cannot_open_admin(self):
        self.client.login(username="alice", password="pass12345")
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 302)  # sent to admin login
