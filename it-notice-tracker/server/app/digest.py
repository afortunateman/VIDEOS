"""Daily summary email: new notices (last 24h), due soon, overdue, and clients needing a manual login."""
import html
import logging
import smtplib
import time
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage

from sqlalchemy import and_, insert, select
from sqlalchemy.exc import IntegrityError

from . import config
from .db import clients, digests, firms, notices, utcnow

log = logging.getLogger("digest")
IST = timezone(timedelta(hours=5, minutes=30))


def _rows(c, cond):
    return c.execute(select(notices, clients.c.pan, clients.c.name.label("client_name"))
                     .join(clients, clients.c.id == notices.c.client_id).where(cond)
                     .order_by(notices.c.due_date.is_(None), notices.c.due_date)).mappings().all()


def _table(title: str, rows, colour: str) -> str:
    if not rows:
        return ""
    trs = "".join(
        f"<tr><td>{html.escape(r['client_name'] or '')}<br><small>{r['pan']}</small></td>"
        f"<td>{html.escape(r['section'] or '')}<br><small>{html.escape(r['proceeding'] or '')}</small></td>"
        f"<td>{html.escape(r['assessment_year'] or '')}</td>"
        f"<td><b>{r['due_date'].strftime('%d %b %Y') if r['due_date'] else '-'}</b></td>"
        f"<td><small>{html.escape(r['din'])}</small></td></tr>" for r in rows)
    return (f"<h3 style='color:{colour};margin:24px 0 8px'>{title} ({len(rows)})</h3>"
            "<table cellpadding='6' cellspacing='0' border='1' style='border-collapse:collapse;border-color:#ddd;"
            "font-size:13px;width:100%'><tr style='background:#f5f5f5'><th align='left'>Client</th>"
            "<th align='left'>Section</th><th align='left'>AY</th><th align='left'>Due</th>"
            f"<th align='left'>DIN</th></tr>{trs}</table>")


def build_digest(engine, firm_id: int) -> tuple[str, str, int]:
    """Returns (subject, html_body, number_of_items)."""
    today = datetime.now(IST).date()
    with engine.connect() as c:
        firm = c.execute(select(firms).where(firms.c.id == firm_id)).mappings().one()
        open_ = and_(notices.c.firm_id == firm_id, notices.c.responded.is_(False))
        new = _rows(c, and_(notices.c.firm_id == firm_id, notices.c.first_seen_at >= utcnow() - timedelta(days=1)))
        overdue = _rows(c, and_(open_, notices.c.due_date < today))
        soon = _rows(c, and_(open_, notices.c.due_date >= today,
                             notices.c.due_date <= today + timedelta(days=config.DUE_SOON_DAYS)))
        attention = c.execute(select(clients).where(and_(clients.c.firm_id == firm_id,
                                                         clients.c.last_status.not_in(["ok", "never"])))).mappings().all()
        stale = c.execute(select(clients).where(and_(
            clients.c.firm_id == firm_id, clients.c.last_sync_at < utcnow() - timedelta(days=2)))).mappings().all()

    parts = [f"<div style='font-family:Arial,sans-serif;max-width:760px'>"
             f"<h2 style='margin:0'>Income-tax notices: {today.strftime('%d %b %Y')}</h2>"
             f"<p style='color:#555'>{html.escape(firm['name'])}: {len(new)} new, {len(soon)} due in "
             f"{config.DUE_SOON_DAYS} days, {len(overdue)} overdue.</p>",
             _table("New since yesterday", new, "#1d4ed8"),
             _table("Overdue", overdue, "#b91c1c"),
             _table(f"Due in the next {config.DUE_SOON_DAYS} days", soon, "#b45309")]
    if attention:
        items = "".join(f"<li>{html.escape(a['name'] or '')} ({a['pan']}): {a['last_status'].replace('_', ' ')}"
                        f"{' - ' + html.escape(a['last_error'][:160]) if a['last_error'] else ''}</li>"
                        for a in attention)
        parts.append(f"<h3 style='margin:24px 0 8px'>Clients that need you to log in by hand</h3><ul>{items}</ul>")
    if stale:
        parts.append(f"<p style='color:#b45309'>{len(stale)} client(s) have not synced for 2+ days. "
                     "Is the office PC with the helper switched on?</p>")
    parts.append(f"<p><a href='{config.PUBLIC_URL}/'>Open the dashboard</a></p></div>")
    subject = f"IT notices: {len(new)} new, {len(soon)} due soon, {len(overdue)} overdue"
    return subject, "".join(parts), len(new) + len(soon) + len(overdue) + len(attention)


def send_email(to: list[str], subject: str, body_html: str) -> None:
    if not config.SMTP_HOST:
        raise RuntimeError("SMTP_HOST is not set")
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, config.SMTP_FROM, ", ".join(to)
    msg.set_content("Open this email in an HTML-capable mail client, or visit " + config.PUBLIC_URL)
    msg.add_alternative(body_html, subtype="html")
    with smtplib.SMTP(config.SMTP_HOST, config.SMTP_PORT, timeout=30) as s:
        if config.SMTP_STARTTLS:
            s.starttls()
        if config.SMTP_USER:
            s.login(config.SMTP_USER, config.SMTP_PASSWORD)
        s.send_message(msg)


def send_digest(engine, firm_id: int, force: bool = False) -> bool:
    """Send today's digest once per firm per day (force=True ignores that and empty digests)."""
    today = datetime.now(IST).date()
    subject, body, items = build_digest(engine, firm_id)
    if not items and not force:
        return False
    if not force:
        try:  # claim the day first so two workers never double-send
            with engine.begin() as c:
                c.execute(insert(digests).values(firm_id=firm_id, day=today))
        except IntegrityError:
            return False
    with engine.connect() as c:
        firm = c.execute(select(firms).where(firms.c.id == firm_id)).mappings().one()
    to = [firm["email"]] + [e for e in firm["digest_emails"].split(",") if e]
    send_email(sorted(set(to)), subject, body)
    return True


def send_all(engine) -> None:
    with engine.connect() as c:
        ids = [r[0] for r in c.execute(select(firms.c.id))]
    for fid in ids:
        try:
            send_digest(engine, fid)
        except Exception:
            log.exception("digest failed for firm %s", fid)


def scheduler_loop(engine, stop) -> None:
    """Built-in daily scheduler: sends at DIGEST_TIME_IST. Safe with several workers (one send per firm per day)."""
    hh, mm = (int(x) for x in config.DIGEST_TIME_IST.split(":"))
    while not stop.is_set():
        now = datetime.now(IST)
        if (now.hour, now.minute) >= (hh, mm) and config.SMTP_HOST:
            send_all(engine)
        stop.wait(300)
