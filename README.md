# Masso

Simple Django project.

## Requirements

- Python 3.8+ (3.10+ recommended)
- pip

## Setup (virtual environment)

Choose one of the platform-specific options below.

### macOS / Linux / WSL
### how to create a .venv folder
```bash
python3 -m venv .venv
source venv/bin/activate
```
To deactivate the environment:

```bash
deactivate
```

## Install dependencies

With the virtual environment active:

```bash
pip install -r requirements.txt
```

## Database

This project uses SQLite by default (the file `db.sqlite3` is present in the repository root).

Run migrations before starting the server:

```bash
python manage.py migrate
```

Optionally create an admin user:

```bash
python manage.py createsuperuser
```

## Run development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Tests

Run the Django test suite:

```bash
python manage.py test
```

## Notes

- Project settings live in `masso/settings.py`.
- Main Django app is `core/`.


