from django.shortcuts import render, redirect
from django.conf import settings
from django.core.management import call_command
from .models import Project, File
import subprocess
import os

def terminal(request):

    output = ""

    if request.method == "POST":

        command = request.POST.get("command")

        project_path = settings.PROJECTS_DIR / "project1"

        env = os.environ.copy()

        # Don't let NinIDE's Django settings leak
        # into the user's Django project.
        env.pop("DJANGO_SETTINGS_MODULE", None)

        env["PYTHONPATH"] = str(project_path)

        result = subprocess.run(
            command.split(),
            cwd=project_path,
            capture_output=True,
            text=True,
            env=env
        )

        output = result.stdout + result.stderr

    return render(
        request,
        "terminal.html",
        {"output": output}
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
        return redirect("editor")
    return render(request, "new_project.html")

def editor(request):
    return render(request, "editor.html")