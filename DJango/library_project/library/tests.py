import shutil
import tempfile

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Book, Category

TEMP_MEDIA = tempfile.mkdtemp()  # uploaded test PDFs go here, not into the real media folder


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class LibraryTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP_MEDIA, ignore_errors=True)

    def make_book(self, title, author, category, price):
        return Book.objects.create(
            title=title, author=author, category=category, price=price,
            pdf=SimpleUploadedFile(f"{title}.pdf", b"%PDF-1.4 fake", content_type="application/pdf"),
        )

    def setUp(self):
        self.prog = Category.objects.create(name="Programming")
        self.fiction = Category.objects.create(name="Fiction")
        self.b1 = self.make_book("Python Basics", "Alice", self.prog, 200)   # oldest
        self.b2 = self.make_book("Space Story", "Bob", self.fiction, 0)
        self.b3 = self.make_book("Django Guide", "Carol", self.prog, 500)    # newest

    def titles(self, **params):
        response = self.client.get(reverse("home"), params)
        self.assertEqual(response.status_code, 200)
        return [b.title for b in response.context["books"]]

    def test_home_is_public_and_shows_all_books(self):
        self.assertEqual(len(self.titles()), 3)

    def test_search_by_title_and_author(self):
        self.assertEqual(self.titles(q="django"), ["Django Guide"])
        self.assertEqual(self.titles(q="bob"), ["Space Story"])
        self.assertEqual(self.titles(q="nothing-matches"), [])

    def test_filter_by_category(self):
        self.assertCountEqual(self.titles(category=self.prog.id), ["Python Basics", "Django Guide"])
        self.assertEqual(self.titles(category=self.fiction.id), ["Space Story"])

    def test_sort_by_price(self):
        self.assertEqual(self.titles(sort="price_low"), ["Space Story", "Python Basics", "Django Guide"])
        self.assertEqual(self.titles(sort="price_high"), ["Django Guide", "Python Basics", "Space Story"])

    def test_newest_and_oldest(self):
        self.assertEqual(self.titles(sort="newest"), ["Django Guide", "Space Story", "Python Basics"])
        self.assertEqual(self.titles(sort="oldest"), ["Python Basics", "Space Story", "Django Guide"])

    def test_search_filter_and_sort_work_together(self):
        self.assertEqual(self.titles(category=self.prog.id, sort="price_high", q="a"),
                         ["Django Guide", "Python Basics"])

    def test_bad_sort_or_category_does_not_crash(self):
        self.assertEqual(len(self.titles(sort="hacked", category="abc")), 3)

    def test_book_page_shows_the_pdf(self):
        response = self.client.get(reverse("book_detail", args=[self.b1.pk]))
        self.assertContains(response, "Python Basics")
        self.assertContains(response, self.b1.pdf.url)

    def test_missing_book_gives_404(self):
        self.assertEqual(self.client.get(reverse("book_detail", args=[9999])).status_code, 404)

    def test_only_pdf_files_are_accepted(self):
        book = Book(title="Bad", author="X", category=self.prog, price=0,
                    pdf=SimpleUploadedFile("notes.txt", b"hello"))
        with self.assertRaises(ValidationError):
            book.full_clean()
