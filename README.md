# Resturant-backend

Django REST Framework API for the QR-based restaurant ordering platform (Supabase PostgreSQL).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Fill SUPABASE_DB_PASSWORD and keys in .env
python manage.py migrate
python manage.py runserver
```