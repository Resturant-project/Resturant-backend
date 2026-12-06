"""
Optional Supabase HTTP client (Storage, Admin API). Django ORM uses PostgreSQL via DATABASE_URL.
Install: pip install supabase
"""

import os

_client = None


def get_supabase_client():
    global _client
    if _client is not None:
        return _client

    url = os.getenv('SUPABASE_URL', '')
    key = os.getenv('SUPABASE_SECRET_KEY') or os.getenv('SUPABASE_SERVICE_ROLE_KEY', '')
    if not url or not key:
        return None

    try:
        from supabase import create_client
    except ImportError:
        return None

    _client = create_client(url, key)
    return _client