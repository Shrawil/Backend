# Library Archive (Django)

A simple online library. Anyone can open the website, browse all books, search / filter / sort them,
and click a book to read its PDF. There are no user accounts for visitors.
The librarian (you) adds books from the admin panel.

## Run it

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser      # your admin login
python manage.py runserver
```

- Website: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

(Optional) `python manage.py seed_demo` adds 5 demo books with tiny dummy PDFs so you can see how the site looks.

## Adding your books

1. Admin -> **Categories** -> add a few (Programming, Fiction, Science ...).
2. Admin -> **Books** -> **Add book**: title, author, category, price (0 = free), optional description, and upload the PDF.

Uploaded PDFs are saved in the `media/books/` folder.

## Home page

- **Search** by title or author
- **Category** filter
- **Sort**: newest, oldest, price low to high, price high to low
- Click a book -> its page opens with the PDF shown inside (and a link to open it in a new tab)

## Files worth knowing

- `library/models.py` - Category and Book
- `library/views.py` - `home` (search + filter + sort) and `book_detail`
- `library/admin.py` - the admin panel
- `library/templates/library/` - 3 simple HTML files
- `library/tests.py` - run with `python manage.py test`

## Good to know

- PDFs are served by Django only while `DEBUG = True` (in `settings.py`). That is fine for a practical or local use;
  a real deployment needs the web server to serve the `media/` folder.
- Only `.pdf` files are accepted in the upload field.
