# Student Management (Django)

A small student portal. Teachers create student accounts from the admin panel;
students log in and see their own details.

## Run it

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser        # this is the teacher/admin login
python manage.py runserver
```

(Optional) `python manage.py seed_demo` adds demo data and a student `student1` / `student123`.

## Pages

| URL        | Who      | What                                   |
|------------|----------|----------------------------------------|
| `/login/`  | student  | login with username + password         |
| `/`        | student  | dashboard (all their info)             |
| `/logout/` | student  | logout (button on the dashboard)       |
| `/admin/`  | teacher  | create students, enter results, etc.   |

## Teacher workflow (admin panel)

1. Add **Department**, **Teachers** and **Subjects** (a subject holds its syllabus text; each subject belongs to a department + semester).
2. **Users -> Add user**: enter username + password, and fill the *Student* details (name, roll number, department, semester, year) on the same page. This is the student's login.
3. **Students -> open a student**: add Results, Attendance and Reports at the bottom of the page.

## What the student sees

Name, roll number, department, semester, year, syllabus (their department + semester),
results, teachers of their department, reports written by teachers, attendance.

## Files worth knowing

- `students/models.py`  - the tables (Department, Teacher, Student, Subject, Result, Report, Attendance)
- `students/admin.py`   - the teacher panel
- `students/views.py`   - one view: the student dashboard (`@login_required`)
- `students/templates/students/` - 4 simple HTML files
- `students/tests.py`   - run with `python manage.py test`
