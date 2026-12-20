import re

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import Http404, JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from .content import ALL_IDS, BY_SLUG, LESSONS
from .models import Progress, Resource

def split_topics(body):
    """Split a lesson body on <!--topic:Title--> markers into [{title, html}, ...]."""
    parts = re.split(r"<!--topic:(.*?)-->", body)
    topics = []
    if parts[0].strip():
        topics.append({"title": "Introduction", "html": parts[0]})
    for i in range(1, len(parts), 2):
        topics.append({"title": parts[i], "html": parts[i + 1]})
    return topics

def _done(user):
    return set(Progress.objects.filter(user=user).values_list("exercise_id", flat=True))

def signup(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "registration/signup.html", {"form": form})

@login_required
def home(request):
    done = _done(request.user)
    rows = []
    for l in LESSONS:
        d = sum(e["id"] in done for e in l["exercises"])
        t = len(l["exercises"])
        rows.append({"lesson": l, "done": d, "total": t, "complete": d == t})
    n = len(done & ALL_IDS)
    return render(request, "home.html", {"rows": rows, "n": n, "total": len(ALL_IDS), "pct": int(100 * n / len(ALL_IDS))})

@login_required
def lesson(request, slug):
    l = BY_SLUG.get(slug)
    if not l:
        raise Http404
    done = _done(request.user)
    exercises = [{**e, "done": e["id"] in done} for e in l["exercises"]]
    i = LESSONS.index(l)
    return render(request, "lesson.html", {
        "lesson": l, "topics": split_topics(l["body"]), "exercises": exercises,
        "cases": {e["id"]: e["cases"] for e in l["exercises"]},
        "next": LESSONS[i + 1] if i + 1 < len(LESSONS) else None,
    })

@login_required
@require_POST
def progress(request):
    ex = request.POST.get("exercise")
    if ex in ALL_IDS:
        Progress.objects.get_or_create(user=request.user, exercise_id=ex)
    return JsonResponse({"ok": True})

def resources(request):
    cats = {}
    for r in Resource.objects.all():
        cats.setdefault(r.category, []).append(r)
    return render(request, "resources.html", {"cats": cats})
