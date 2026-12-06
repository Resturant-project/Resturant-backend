"""Build Supabase PostgreSQL URLs for Django (pooler recommended on macOS)."""

import os
from urllib.parse import quote_plus


def resolve_database_url() -> str | None:
    explicit = (os.getenv('DATABASE_URL') or '').strip()
    if explicit and 'YOUR_' not in explicit and '[YOUR' not in explicit and 'PROJECT_REF' not in explicit:
        return explicit

    password = (os.getenv('SUPABASE_DB_PASSWORD') or '').strip()
    ref = (os.getenv('SUPABASE_PROJECT_REF') or '').strip()
    if not password or not ref:
        return None

    custom_host = (os.getenv('SUPABASE_DB_POOLER_HOST') or '').strip()
    if custom_host:
        port = (os.getenv('SUPABASE_DB_POOLER_PORT') or '6543').strip()
        user = (os.getenv('SUPABASE_DB_USER') or f'postgres.{ref}').strip()
        return (
            f'postgresql://{user}:{quote_plus(password)}'
            f'@{custom_host}:{port}/postgres?sslmode=require'
        )

    use_pooler = os.getenv('SUPABASE_DB_USE_POOLER', 'true').lower() in ('1', 'true', 'yes')
    if use_pooler:
        prefix = (os.getenv('SUPABASE_POOLER_PREFIX') or 'aws-1').strip()
        region = (os.getenv('SUPABASE_DB_REGION') or 'ap-southeast-1').strip()
        port = (os.getenv('SUPABASE_DB_POOLER_PORT') or '6543').strip()
        host = f'{prefix}-{region}.pooler.supabase.com'
        return (
            f'postgresql://postgres.{ref}:{quote_plus(password)}'
            f'@{host}:{port}/postgres?sslmode=require'
        )

    return (
        f'postgresql://postgres:{quote_plus(password)}'
        f'@db.{ref}.supabase.co:5432/postgres?sslmode=require'
    )