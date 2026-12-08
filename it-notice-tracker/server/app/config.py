"""Server settings, read from environment variables."""
import os
from pathlib import Path


def _env(name: str, default: str = "") -> str:
    return os.environ.get(name, default)


DATABASE_URL = _env("DATABASE_URL", "sqlite:///./data/notices.db")
# Postgres URLs from Render/Heroku/Supabase start with postgres://; SQLAlchemy wants postgresql+psycopg://
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = "postgresql+psycopg://" + DATABASE_URL[len("postgres://"):]
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = "postgresql+psycopg://" + DATABASE_URL[len("postgresql://"):]

SECRET_KEY = _env("SECRET_KEY", "dev-only-change-me")
PDF_DIR = Path(_env("PDF_DIR", "./data/pdfs"))
PUBLIC_URL = _env("PUBLIC_URL", "http://localhost:8000").rstrip("/")
COOKIE_SECURE = _env("COOKIE_SECURE", "0") == "1"

# Daily digest
SMTP_HOST = _env("SMTP_HOST")
SMTP_PORT = int(_env("SMTP_PORT", "587"))
SMTP_USER = _env("SMTP_USER")
SMTP_PASSWORD = _env("SMTP_PASSWORD")
SMTP_FROM = _env("SMTP_FROM", SMTP_USER or "notices@localhost")
SMTP_STARTTLS = _env("SMTP_STARTTLS", "1") == "1"
# "08:00" IST. Leave empty to disable the built-in scheduler (e.g. if you use an external cron).
DIGEST_TIME_IST = _env("DIGEST_TIME_IST", "08:00")
DUE_SOON_DAYS = int(_env("DUE_SOON_DAYS", "7"))

# Helper auto-update: where the latest helper .exe lives, and its version/sha256.
HELPER_LATEST_VERSION = _env("HELPER_LATEST_VERSION", "")
HELPER_DOWNLOAD_URL = _env("HELPER_DOWNLOAD_URL", "")
HELPER_SHA256 = _env("HELPER_SHA256", "")
# Optional JSON file with portal selector overrides pushed to every helper (fix breakages without a rebuild).
HELPER_SELECTORS_FILE = _env("HELPER_SELECTORS_FILE", "")
