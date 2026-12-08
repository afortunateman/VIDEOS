"""Database schema (SQLAlchemy Core). Works on SQLite (default) and PostgreSQL."""
from datetime import datetime, timezone

from sqlalchemy import (Boolean, Column, Date, DateTime, ForeignKey, Integer, MetaData, String, Table, Text,
                        UniqueConstraint, create_engine, event)

from . import config

metadata = MetaData()


def utcnow() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


firms = Table(
    "firms", metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(200), nullable=False),
    Column("email", String(200), nullable=False, unique=True),       # dashboard login + digest recipient
    Column("digest_emails", Text, nullable=False, default=""),       # extra comma-separated recipients
    Column("password_hash", String(300), nullable=False),
    Column("api_key_hash", String(128), nullable=False, unique=True),  # sha256 of the helper API key
    Column("api_key_prefix", String(16), nullable=False),
    Column("created_at", DateTime, default=utcnow),
)

clients = Table(
    "clients", metadata,
    Column("id", Integer, primary_key=True),
    Column("firm_id", ForeignKey("firms.id"), nullable=False, index=True),
    Column("pan", String(10), nullable=False),
    Column("name", String(200), nullable=False, default=""),
    # ok | login_failed | manual_login_required | error
    Column("last_status", String(40), nullable=False, default="never"),
    Column("last_error", Text, nullable=False, default=""),
    Column("last_sync_at", DateTime),
    UniqueConstraint("firm_id", "pan", name="uq_client_firm_pan"),
)

notices = Table(
    "notices", metadata,
    Column("id", Integer, primary_key=True),
    Column("firm_id", ForeignKey("firms.id"), nullable=False, index=True),
    Column("client_id", ForeignKey("clients.id"), nullable=False, index=True),
    Column("din", String(120), nullable=False),
    Column("section", String(80), nullable=False, default=""),
    Column("proceeding", String(300), nullable=False, default=""),
    Column("assessment_year", String(20), nullable=False, default=""),
    Column("issue_date", Date),
    Column("due_date", Date, index=True),
    Column("description", Text, nullable=False, default=""),
    Column("portal_status", String(80), nullable=False, default=""),
    Column("source", String(40), nullable=False, default=""),  # e_proceedings | worklist | dom ...
    Column("pdf_path", String(400), nullable=False, default=""),
    Column("responded", Boolean, nullable=False, default=False),  # ticked by the firm in the dashboard
    Column("first_seen_at", DateTime, default=utcnow, index=True),
    Column("last_seen_at", DateTime, default=utcnow),
    Column("raw", Text, nullable=False, default=""),
    UniqueConstraint("firm_id", "din", name="uq_notice_firm_din"),
)

sync_runs = Table(
    "sync_runs", metadata,
    Column("id", Integer, primary_key=True),
    Column("firm_id", ForeignKey("firms.id"), nullable=False, index=True),
    Column("client_id", ForeignKey("clients.id")),
    Column("at", DateTime, default=utcnow, index=True),
    Column("status", String(40), nullable=False),
    Column("notices_seen", Integer, nullable=False, default=0),
    Column("notices_new", Integer, nullable=False, default=0),
    Column("helper_version", String(40), nullable=False, default=""),
    Column("error", Text, nullable=False, default=""),
)

digests = Table(
    "digests", metadata,
    Column("id", Integer, primary_key=True),
    Column("firm_id", ForeignKey("firms.id"), nullable=False),
    Column("day", Date, nullable=False),
    Column("sent_at", DateTime, default=utcnow),
    UniqueConstraint("firm_id", "day", name="uq_digest_firm_day"),
)


def make_engine(url: str | None = None):
    url = url or config.DATABASE_URL
    kwargs = {}
    if url.startswith("sqlite"):
        kwargs["connect_args"] = {"check_same_thread": False}
        path = url.split("///", 1)[-1]
        if path and path != ":memory:":
            from pathlib import Path
            Path(path).parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(url, pool_pre_ping=True, **kwargs)
    if url.startswith("sqlite"):
        @event.listens_for(engine, "connect")
        def _fk_on(dbapi_conn, _):
            dbapi_conn.execute("PRAGMA foreign_keys=ON")
            dbapi_conn.execute("PRAGMA journal_mode=WAL")
    metadata.create_all(engine)
    return engine
