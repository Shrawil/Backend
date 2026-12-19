from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from library.models import Book, Category


def make_pdf(text):
    """Builds a tiny valid one-page PDF so the demo books can be opened."""
    stream = f"BT /F1 24 Tf 40 150 Td ({text}) Tj ET".encode()
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 400 300] /Contents 4 0 R "
        b"/Resources << /Font << /F1 5 0 R >> >> >>",
        b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    out = b"%PDF-1.4\n"
    offsets = []
    for number, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out += f"{number} 0 obj\n".encode() + body + b"\nendobj\n"
    xref_start = len(out)
    out += f"xref\n0 {len(objects) + 1}\n".encode() + b"0000000000 65535 f \n"
    for offset in offsets:
        out += f"{offset:010d} 00000 n \n".encode()
    out += (f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_start}\n%%EOF\n").encode()
    return out


DEMO_BOOKS = [
    ("Python Crash Notes", "Demo Author", "Programming", 0),
    ("Django for Beginners", "Demo Author", "Programming", 299),
    ("The Silent Garden", "Sample Writer", "Fiction", 150),
    ("Basics of Physics", "Sample Scientist", "Science", 499),
    ("Focus and Habits", "Demo Coach", "Self Help", 99),
]


class Command(BaseCommand):
    help = "Adds a few demo categories and books (with tiny dummy PDFs) for testing."

    def handle(self, *args, **options):
        for title, author, category_name, price in DEMO_BOOKS:
            category, _ = Category.objects.get_or_create(name=category_name)
            Book.objects.get_or_create(
                title=title,
                defaults={
                    "author": author,
                    "category": category,
                    "price": price,
                    "description": "Demo book. Delete it from the admin panel when you add your own.",
                    "pdf": ContentFile(make_pdf(title), name=f"{slugify(title)}.pdf"),
                },
            )
        self.stdout.write(self.style.SUCCESS(f"{len(DEMO_BOOKS)} demo books ready."))
