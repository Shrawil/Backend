from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.core.management import call_command
from .models import Project, File
import subprocess
import os

def sync_project_files(project):

    project_path = settings.PROJECTS_DIR / project.name

    for file_path in project_path.rglob("*"):

        if not file_path.is_file():
            continue

        relative_path = str(
            file_path.relative_to(project_path)
        )

        try:
            content = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # Ignore binary files
            continue

        File.objects.update_or_create(
            project=project,
            path=relative_path,
            defaults={
                "name": file_path.name,
                "content": content
            }
        )

def save_file(request, file_id):

    file = get_object_or_404(
        File,
        id=file_id
    )

    if request.method == "POST":

        content = request.POST.get("content", "")

        # Update database copy
        file.content = content
        file.save()

        # Update actual file
        file_path = (
            settings.PROJECTS_DIR
            / file.project.name
            / file.path
        )

        file_path.write_text(
            content,
            encoding="utf-8"
        )

    return redirect(
        "open_file",
        file_id=file.id
    )

def project_list(request):
    projects = Project.objects.all()
    for project in projects:
        project_path = settings.PROJECTS_DIR / project.name
        if not project_path.exists():
            project.delete()
    projects = Project.objects.all()
    return render(
        request,
        "project_list.html",
        {"projects": projects}
    )

def open_file(request, file_id):
    file = get_object_or_404(
        File,
        id=file_id
    )

    return render(
        request,
        "editor.html",
        {
            "project": file.project,
            "files": file.project.file_set.all(),
            "selected_file": file,
        }
    )

def terminal(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project_path = settings.PROJECTS_DIR / project.name
    output = ""

    if request.method == "POST":
        command = request.POST.get("command")
        env = os.environ.copy()
        env.pop("DJANGO_SETTINGS_MODULE", None)
        env["PYTHONPATH"] = str(project_path)

        result = subprocess.run(
            command.split(),
            cwd=project_path,
            capture_output=True,
            text=True,
            env=env
        )

        sync_project_files(project)

        output = result.stdout + result.stderr

    return render(
        request,
        "terminal.html",
        {
            "output": output,
            "project": project,
        }
    )

def create_project(request):
    if request.method == "POST":
        projectname = request.POST.get("projectname")
        project = Project.objects.create(
            name=projectname
        )
        project_path = settings.PROJECTS_DIR / projectname
        project_path.mkdir(
            parents=True,
            exist_ok=True
        )

        call_command(
            "startproject",
            projectname,
            project_path
        )

        for file_path in project_path.rglob("*"):

            # Ignore directories
            if file_path.is_file():

                File.objects.create(
                    project=project,
                    name=file_path.name,
                    path=str(
                        file_path.relative_to(project_path)
                    ),
                    content=file_path.read_text()
                )
        return redirect(
            "editor",
            project_id=project.id
        )
    return render(request, "new_project.html")

def editor(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id
    )

    files = project.file_set.all()

    return render(
        request,
        "editor.html",
        {
            "project": project,
            "files": files,
        }
    )