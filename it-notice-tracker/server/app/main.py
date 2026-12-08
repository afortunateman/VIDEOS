"""Central web dashboard + API that the local helpers push notices to."""
import csv
import io
import json
import os
import re
import secrets
import threading
from contextlib import asynccontextmanager
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import and_, func, insert, or_, select, update
from sqlalchemy.exc import IntegrityError

from . import config, digest, security
from .db import clients, firms, make_engine, notices, sync_runs, utcnow

PAN_RE = re.compile(r"^[A-Z]{5}[0-9]{4}[A-Z]$")
TEMPLATES = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))


def today_ist() -> date:
    return (datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)).date()


TEMPLATES.env.globals["today"] = today_ist


def create_app(database_url: str | None = None, start_scheduler: bool = True) -> FastAPI:
    engine = make_engine(database_url)
    config.PDF_DIR.mkdir(parents=True, exist_ok=True)

    @asynccontextmanager
    async def lifespan(app):
        stop = threading.Event()
        if start_scheduler and config.DIGEST_TIME_IST:
            threading.Thread(target=digest.scheduler_loop, args=(engine, stop), daemon=True).start()
        yield
        stop.set()

    app = FastAPI(title="IT Notice Tracker", lifespan=lifespan)
    app.state.engine = engine

    # ------------------------------------------------------------------ auth helpers
    def firm_from_api_key(authorization: str = Header(default="")) -> dict:
        key = authorization.removeprefix("Bearer ").strip()
        if not key:
            raise HTTPException(401, "Missing API key")
        with engine.connect() as c:
            row = c.execute(select(firms).where(firms.c.api_key_hash == security.hash_api_key(key))).mappings().first()
        if not row:
            raise HTTPException(401, "Invalid API key")
        return dict(row)

    def current_firm(request: Request) -> dict | None:
        firm_id = security.read_session(request.cookies.get(security.SESSION_COOKIE))
        if firm_id is None:
            return None
        with engine.connect() as c:
            row = c.execute(select(firms).where(firms.c.id == firm_id)).mappings().first()
        return dict(row) if row else None

    def require_firm(request: Request) -> dict:
        firm = current_firm(request)
        if not firm:
            raise HTTPException(303, headers={"Location": "/login"})
        return firm

    def check_csrf(request: Request, csrf: str) -> None:
        if not secrets.compare_digest(csrf or "", csrf_token(request)):
            raise HTTPException(400, "Bad form token, reload the page and try again")

    def csrf_token(request: Request) -> str:
        cookie = request.cookies.get(security.SESSION_COOKIE, "")
        return security._sign(("csrf:" + cookie).encode())[:32]

    def render(request: Request, name: str, **ctx):
        ctx.setdefault("firm", current_firm(request))
        ctx["csrf"] = csrf_token(request)
        return TEMPLATES.TemplateResponse(request, name, ctx)

    # ================================================================== helper API
    class NoticeIn(BaseModel):
        din: str = Field(min_length=3, max_length=120)
        section: str = ""
        proceeding: str = ""
        assessment_year: str = ""
        issue_date: date | None = None
        due_date: date | None = None
        description: str = ""
        portal_status: str = ""
        source: str = ""
        raw: dict = Field(default_factory=dict)

        @field_validator("issue_date", "due_date", mode="before")
        @classmethod
        def _blank_date(cls, v):
            return v or None

    class ClientIn(BaseModel):
        pan: str
        name: str = ""

        @field_validator("pan")
        @classmethod
        def _pan(cls, v):
            v = v.strip().upper()
            if not PAN_RE.match(v):
                raise ValueError("invalid PAN")
            return v

    class SyncIn(BaseModel):
        client: ClientIn
        status: str = "ok"  # ok | login_failed | manual_login_required | error
        error: str = ""
        helper_version: str = ""
        notices: list[NoticeIn] = Field(default_factory=list)

    @app.get("/api/v1/ping")
    def ping(firm: dict = Depends(firm_from_api_key)):
        return {"ok": True, "firm": firm["name"]}

    @app.get("/api/v1/helper/config")
    def helper_config(firm: dict = Depends(firm_from_api_key)):
        selectors = {}
        if config.HELPER_SELECTORS_FILE and os.path.exists(config.HELPER_SELECTORS_FILE):
            selectors = json.loads(Path(config.HELPER_SELECTORS_FILE).read_text())
        return {
            "latest_version": config.HELPER_LATEST_VERSION,
            "download_url": config.HELPER_DOWNLOAD_URL,
            "sha256": config.HELPER_SHA256,
            "selectors": selectors,
        }

    @app.post("/api/v1/sync")
    def sync(payload: SyncIn, firm: dict = Depends(firm_from_api_key)):
        now = utcnow()
        new_dins: list[str] = []
        with engine.begin() as c:
            client = c.execute(select(clients).where(and_(clients.c.firm_id == firm["id"],
                                                          clients.c.pan == payload.client.pan))).mappings().first()
            values = {"last_status": payload.status, "last_error": payload.error[:2000], "last_sync_at": now}
            if payload.client.name:
                values["name"] = payload.client.name
            if client:
                client_id = client["id"]
                c.execute(update(clients).where(clients.c.id == client_id).values(**values))
            else:
                client_id = c.execute(insert(clients).values(firm_id=firm["id"], pan=payload.client.pan,
                                                             **values)).inserted_primary_key[0]

            for n in payload.notices:
                din = n.din.strip()
                fields = {k: v for k, v in n.model_dump(exclude={"din", "raw"}).items() if v not in (None, "")}
                fields["raw"] = json.dumps(n.raw, default=str)[:20000]
                existing = c.execute(select(notices.c.id).where(and_(notices.c.firm_id == firm["id"],
                                                                     notices.c.din == din))).first()
                if existing:
                    c.execute(update(notices).where(notices.c.id == existing[0])
                              .values(last_seen_at=now, client_id=client_id, **fields))
                else:
                    try:
                        with c.begin_nested():
                            c.execute(insert(notices).values(firm_id=firm["id"], client_id=client_id, din=din,
                                                             first_seen_at=now, last_seen_at=now, **fields))
                        new_dins.append(din)
                    except IntegrityError:  # a concurrent sync inserted it first
                        c.execute(update(notices).where(and_(notices.c.firm_id == firm["id"], notices.c.din == din))
                                  .values(last_seen_at=now, **fields))

            c.execute(insert(sync_runs).values(firm_id=firm["id"], client_id=client_id, status=payload.status,
                                               notices_seen=len(payload.notices), notices_new=len(new_dins),
                                               helper_version=payload.helper_version, error=payload.error[:2000]))
            dins = [n.din.strip() for n in payload.notices]
            need_pdf = [r[0] for r in c.execute(select(notices.c.din).where(and_(
                notices.c.firm_id == firm["id"], notices.c.din.in_(dins), notices.c.pdf_path == "")))] if dins else []
        return {"new_dins": new_dins, "need_pdf": need_pdf}

    @app.post("/api/v1/notices/pdf")
    async def upload_pdf(din: str = Form(...), file: UploadFile = File(...), firm: dict = Depends(firm_from_api_key)):
        data = await file.read()
        if not data.startswith(b"%PDF"):
            raise HTTPException(400, "Not a PDF")
        if len(data) > 25 * 1024 * 1024:
            raise HTTPException(413, "PDF too large")
        with engine.begin() as c:
            row = c.execute(select(notices.c.id).where(and_(notices.c.firm_id == firm["id"],
                                                            notices.c.din == din))).first()
            if not row:
                raise HTTPException(404, "Unknown DIN, sync the notice first")
            folder = config.PDF_DIR / str(firm["id"])
            folder.mkdir(parents=True, exist_ok=True)
            rel = f"{firm['id']}/{row[0]}.pdf"
            (config.PDF_DIR / rel).write_bytes(data)
            c.execute(update(notices).where(notices.c.id == row[0]).values(pdf_path=rel))
        return {"ok": True}

    # ================================================================== dashboard
    @app.get("/login", response_class=HTMLResponse)
    def login_page(request: Request, error: str = ""):
        return render(request, "login.html", error=error, allow_signup=os.environ.get("ALLOW_SIGNUP") == "1")

    @app.post("/login")
    def login(email: str = Form(...), password: str = Form(...)):
        with engine.connect() as c:
            row = c.execute(select(firms).where(firms.c.email == email.strip().lower())).mappings().first()
        if not row or not security.verify_password(password, row["password_hash"]):
            return RedirectResponse("/login?error=Wrong+email+or+password", status_code=303)
        resp = RedirectResponse("/", status_code=303)
        resp.set_cookie(security.SESSION_COOKIE, security.make_session(row["id"]), max_age=security.SESSION_MAX_AGE,
                        httponly=True, samesite="lax", secure=config.COOKIE_SECURE)
        return resp

    @app.get("/signup", response_class=HTMLResponse)
    def signup_page(request: Request, error: str = ""):
        if os.environ.get("ALLOW_SIGNUP") != "1":
            raise HTTPException(404)
        return render(request, "signup.html", error=error)

    @app.post("/signup", response_class=HTMLResponse)
    def signup(request: Request, name: str = Form(...), email: str = Form(...), password: str = Form(...)):
        if os.environ.get("ALLOW_SIGNUP") != "1":
            raise HTTPException(404)
        if len(password) < 8:
            return render(request, "signup.html", error="Use at least 8 characters for the password")
        try:
            firm_id, api_key = create_firm(engine, name, email, password)
        except IntegrityError:
            return render(request, "signup.html", error="That email already has an account")
        resp = render(request, "api_key.html", api_key=api_key, firm={"name": name})
        resp.set_cookie(security.SESSION_COOKIE, security.make_session(firm_id), max_age=security.SESSION_MAX_AGE,
                        httponly=True, samesite="lax", secure=config.COOKIE_SECURE)
        return resp

    @app.post("/logout")
    def logout():
        resp = RedirectResponse("/login", status_code=303)
        resp.delete_cookie(security.SESSION_COOKIE)
        return resp

    def notice_query(firm_id: int, view: str, q: str, client_id: int | None):
        t = today_ist()
        cond = [notices.c.firm_id == firm_id]
        if view == "open":
            cond.append(notices.c.responded.is_(False))
        elif view == "overdue":
            cond += [notices.c.responded.is_(False), notices.c.due_date < t]
        elif view == "due_soon":
            cond += [notices.c.responded.is_(False), notices.c.due_date >= t,
                     notices.c.due_date <= t + timedelta(days=config.DUE_SOON_DAYS)]
        elif view == "new":
            cond.append(notices.c.first_seen_at >= utcnow() - timedelta(days=1))
        elif view == "responded":
            cond.append(notices.c.responded.is_(True))
        if client_id:
            cond.append(notices.c.client_id == client_id)
        if q:
            like = f"%{q.strip()}%"
            cond.append(or_(notices.c.din.ilike(like), notices.c.section.ilike(like), notices.c.proceeding.ilike(like),
                            notices.c.assessment_year.ilike(like), clients.c.pan.ilike(like),
                            clients.c.name.ilike(like)))
        return (select(notices, clients.c.pan, clients.c.name.label("client_name"))
                .join(clients, clients.c.id == notices.c.client_id).where(and_(*cond))
                # undated notices last, then soonest due first
                .order_by(notices.c.due_date.is_(None), notices.c.due_date, notices.c.first_seen_at.desc()))

    @app.get("/", response_class=HTMLResponse)
    def dashboard(request: Request, view: str = "open", q: str = "", client: int | None = None,
                  firm: dict = Depends(require_firm)):
        t = today_ist()
        with engine.connect() as c:
            rows = c.execute(notice_query(firm["id"], view, q, client)).mappings().all()
            base = and_(notices.c.firm_id == firm["id"], notices.c.responded.is_(False))
            counts = {
                "open": c.scalar(select(func.count()).where(base)),
                "overdue": c.scalar(select(func.count()).where(and_(base, notices.c.due_date < t))),
                "due_soon": c.scalar(select(func.count()).where(and_(
                    base, notices.c.due_date >= t, notices.c.due_date <= t + timedelta(days=config.DUE_SOON_DAYS)))),
                "new": c.scalar(select(func.count()).where(and_(notices.c.firm_id == firm["id"],
                                                                notices.c.first_seen_at >= utcnow() - timedelta(days=1)))),
            }
            attention = c.execute(select(clients).where(and_(
                clients.c.firm_id == firm["id"], clients.c.last_status.not_in(["ok", "never"])))).mappings().all()
            last_sync = c.scalar(select(func.max(clients.c.last_sync_at)).where(clients.c.firm_id == firm["id"]))
            client_name = None
            if client:
                client_name = c.scalar(select(clients.c.name).where(and_(clients.c.id == client,
                                                                         clients.c.firm_id == firm["id"])))
        return render(request, "dashboard.html", rows=rows, view=view, q=q, client=client, client_name=client_name,
                      counts=counts, attention=attention, last_sync=last_sync, due_soon_days=config.DUE_SOON_DAYS)

    @app.get("/export.csv")
    def export_csv(view: str = "all", q: str = "", client: int | None = None, firm: dict = Depends(require_firm)):
        with engine.connect() as c:
            rows = c.execute(notice_query(firm["id"], view, q, client)).mappings().all()
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["PAN", "Client", "DIN", "Section", "Proceeding", "AY", "Issued", "Due", "Portal status",
                    "Responded", "First seen"])
        for r in rows:
            w.writerow([r["pan"], r["client_name"], r["din"], r["section"], r["proceeding"], r["assessment_year"],
                        r["issue_date"] or "", r["due_date"] or "", r["portal_status"],
                        "yes" if r["responded"] else "no", r["first_seen_at"]])
        return Response(buf.getvalue(), media_type="text/csv",
                        headers={"Content-Disposition": "attachment; filename=notices.csv"})

    @app.get("/notices/{notice_id}/pdf")
    def notice_pdf(notice_id: int, firm: dict = Depends(require_firm)):
        with engine.connect() as c:
            row = c.execute(select(notices.c.pdf_path, notices.c.din).where(and_(
                notices.c.id == notice_id, notices.c.firm_id == firm["id"]))).first()
        if not row or not row[0]:
            raise HTTPException(404, "PDF not downloaded yet")
        path = (config.PDF_DIR / row[0]).resolve()
        if config.PDF_DIR.resolve() not in path.parents or not path.exists():
            raise HTTPException(404)
        safe = re.sub(r"[^A-Za-z0-9._-]+", "_", row[1])
        return FileResponse(path, media_type="application/pdf", filename=f"{safe}.pdf",
                            content_disposition_type="inline")

    @app.post("/notices/{notice_id}/responded")
    def toggle_responded(request: Request, notice_id: int, csrf: str = Form(""), back: str = Form("/"),
                         firm: dict = Depends(require_firm)):
        check_csrf(request, csrf)
        with engine.begin() as c:
            c.execute(update(notices).where(and_(notices.c.id == notice_id, notices.c.firm_id == firm["id"]))
                      .values(responded=~notices.c.responded))
        return RedirectResponse(back if back.startswith("/") and not back.startswith("//") else "/", status_code=303)

    @app.get("/clients", response_class=HTMLResponse)
    def clients_page(request: Request, firm: dict = Depends(require_firm)):
        t = today_ist()
        open_count = (select(func.count()).where(and_(notices.c.client_id == clients.c.id,
                                                      notices.c.responded.is_(False))).scalar_subquery())
        overdue = (select(func.count()).where(and_(notices.c.client_id == clients.c.id, notices.c.responded.is_(False),
                                                   notices.c.due_date < t)).scalar_subquery())
        with engine.connect() as c:
            rows = c.execute(select(clients, open_count.label("open"), overdue.label("overdue"))
                             .where(clients.c.firm_id == firm["id"]).order_by(clients.c.name)).mappings().all()
        return render(request, "clients.html", rows=rows)

    @app.get("/settings", response_class=HTMLResponse)
    def settings_page(request: Request, firm: dict = Depends(require_firm), new_key: str = "", msg: str = ""):
        with engine.connect() as c:
            runs = c.execute(select(sync_runs, clients.c.pan).join(clients, clients.c.id == sync_runs.c.client_id,
                                                                   isouter=True)
                             .where(sync_runs.c.firm_id == firm["id"]).order_by(sync_runs.c.at.desc())
                             .limit(30)).mappings().all()
        return render(request, "settings.html", runs=runs, new_key=new_key, msg=msg,
                      smtp_configured=bool(config.SMTP_HOST), public_url=config.PUBLIC_URL)

    @app.post("/settings/rotate-key", response_class=HTMLResponse)
    def rotate_key(request: Request, csrf: str = Form(""), firm: dict = Depends(require_firm)):
        check_csrf(request, csrf)
        key = rotate_api_key(engine, firm["id"])
        return settings_page(request, firm=current_firm(request), new_key=key)

    @app.post("/settings/digest")
    def save_digest(request: Request, csrf: str = Form(""), digest_emails: str = Form(""),
                    firm: dict = Depends(require_firm)):
        check_csrf(request, csrf)
        emails = ",".join(e.strip() for e in re.split(r"[,\s;]+", digest_emails) if "@" in e)
        with engine.begin() as c:
            c.execute(update(firms).where(firms.c.id == firm["id"]).values(digest_emails=emails))
        return RedirectResponse("/settings?msg=Saved", status_code=303)

    @app.post("/settings/send-digest")
    def send_digest_now(request: Request, csrf: str = Form(""), firm: dict = Depends(require_firm)):
        check_csrf(request, csrf)
        try:
            digest.send_digest(engine, firm["id"], force=True)
            msg = "Digest sent"
        except Exception as e:  # surface SMTP errors to the user
            msg = f"Could not send: {e}"
        return RedirectResponse("/settings?msg=" + msg.replace(" ", "+")[:300], status_code=303)

    @app.get("/digest-preview", response_class=HTMLResponse)
    def digest_preview(firm: dict = Depends(require_firm)):
        return HTMLResponse(digest.build_digest(engine, firm["id"])[1])

    return app


def create_firm(engine, name: str, email: str, password: str) -> tuple[int, str]:
    key = security.new_api_key()
    with engine.begin() as c:
        firm_id = c.execute(insert(firms).values(
            name=name.strip(), email=email.strip().lower(), digest_emails="",
            password_hash=security.hash_password(password), api_key_hash=security.hash_api_key(key),
            api_key_prefix=key[:10])).inserted_primary_key[0]
    return firm_id, key


def rotate_api_key(engine, firm_id: int) -> str:
    key = security.new_api_key()
    with engine.begin() as c:
        c.execute(update(firms).where(firms.c.id == firm_id).values(api_key_hash=security.hash_api_key(key),
                                                                    api_key_prefix=key[:10]))
    return key


app = create_app() if os.environ.get("ITN_NO_DEFAULT_APP") != "1" else None
