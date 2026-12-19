from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Book, Category

# key used in the URL -> (label shown in the dropdown, ordering)
SORT_OPTIONS = {
    "newest": ("Newest first", ["-added_on", "-id"]),
    "oldest": ("Oldest first", ["added_on", "id"]),
    "price_low": ("Price: low to high", ["price", "title"]),
    "price_high": ("Price: high to low", ["-price", "title"]),
}


def home(request):
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    sort = request.GET.get("sort", "newest")

    books = Book.objects.select_related("category")

    if q:
        books = books.filter(Q(title__icontains=q) | Q(author__icontains=q))
    if category.isdigit():
        books = books.filter(category_id=category)
    if sort not in SORT_OPTIONS:
        sort = "newest"
    books = books.order_by(*SORT_OPTIONS[sort][1])

    context = {
        "books": books,
        "categories": Category.objects.all(),
        "sort_options": [(key, label) for key, (label, _) in SORT_OPTIONS.items()],
        "q": q,
        "category": category,
        "sort": sort,
    }
    return render(request, "library/home.html", context)


def book_detail(request, pk):
    book = get_object_or_404(Book.objects.select_related("category"), pk=pk)
    return render(request, "library/book_detail.html", {"book": book})
