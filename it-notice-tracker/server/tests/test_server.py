import os
from datetime import date, timedelta

os.environ["ITN_NO_DEFAULT_APP"] = "1"
import pytest
from fastapi.testclient import TestClient

from app import config, digest
from app.main import create_app, create_firm


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "PDF_DIR", tmp_path / "pdfs")
    app = create_app(f"sqlite:///{tmp_path}/t.db", start_scheduler=False)
    engine = app.state.engine
    _, key = create_firm(engine, "Sharma & Co", "ca@example.com", "secret123")
    _, key2 = create_firm(engine, "Other Firm", "other@example.com", "secret123")
    client = TestClient(app)
    return client, key, key2, engine


def push(client, key, notices, pan="ABCDE1234F", status="ok", error=""):
    return client.post("/api/v1/sync", headers={"Authorization": f"Bearer {key}"},
                       json={"client": {"pan": pan, "name": "Ravi Kumar"}, "status": status, "error": error,
                             "helper_version": "test", "notices": notices})


def login(client, email="ca@example.com"):
    r = client.post("/login", data={"email": email, "password": "secret123"}, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/"


def test_auth_required(env):
    client, *_ = env
    assert client.post("/api/v1/sync", json={}).status_code == 401
    assert client.get("/api/v1/ping", headers={"Authorization": "Bearer nope"}).status_code == 401
    r = client.get("/", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/login"


def test_sync_upsert_and_dedupe(env):
    client, key, _, _ = env
    due = (date.today() + timedelta(days=3)).isoformat()
    n = {"din": "ITBA/AST/S/143(2)/2024-25/1051234567(1)", "section": "143(2)", "assessment_year": "2023-24",
         "due_date": due, "proceeding": "Scrutiny"}
    r = push(client, key, [n])
    assert r.status_code == 200, r.text
    assert r.json()["new_dins"] == [n["din"]] and r.json()["need_pdf"] == [n["din"]]
    r = push(client, key, [{**n, "portal_status": "Open"}])
    assert r.json()["new_dins"] == []
    login(client)
    page = client.get("/?view=due_soon").text
    assert "143(2)" in page and "Ravi Kumar" in page and "3 d left" in page


def test_bad_pan_rejected(env):
    client, key, *_ = env
    assert push(client, key, [], pan="BADPAN").status_code == 422


def test_pdf_upload_and_tenant_isolation(env):
    client, key, key2, _ = env
    din = "CPC/2324/A1/123456789"
    push(client, key, [{"din": din, "section": "143(1)"}])
    pdf = b"%PDF-1.4 fake"
    r = client.post("/api/v1/notices/pdf", headers={"Authorization": f"Bearer {key}"}, data={"din": din},
                    files={"file": ("n.pdf", pdf, "application/pdf")})
    assert r.status_code == 200, r.text
    # other firm can neither attach to nor see this DIN
    r = client.post("/api/v1/notices/pdf", headers={"Authorization": f"Bearer {key2}"}, data={"din": din},
                    files={"file": ("n.pdf", pdf, "application/pdf")})
    assert r.status_code == 404
    login(client, "other@example.com")
    assert din not in client.get("/?view=all").text
    assert client.get("/notices/1/pdf").status_code == 404
    client.cookies.clear()
    login(client)
    assert din in client.get("/?view=all").text
    r = client.get("/notices/1/pdf")
    assert r.status_code == 200 and r.content == pdf


def test_manual_login_status_and_digest(env, monkeypatch):
    client, key, _, engine = env
    push(client, key, [], pan="ZZZZZ9999Z", status="manual_login_required", error="Aadhaar OTP needed")
    past = (date.today() - timedelta(days=2)).isoformat()
    push(client, key, [{"din": "DIN-0001", "section": "148A", "due_date": past}])
    login(client)
    page = client.get("/").text
    assert "need attention" in page and "manual login required" in page
    sent = []
    monkeypatch.setattr(config, "SMTP_HOST", "smtp.test")
    monkeypatch.setattr(digest, "send_email", lambda to, s, b: sent.append((to, s, b)))
    assert digest.send_digest(engine, 1) is True
    assert digest.send_digest(engine, 1) is False  # once a day
    to, subject, body = sent[0]
    assert to == ["ca@example.com"] and "1 overdue" in subject and "148A" in body and "Aadhaar OTP" in body


def test_responded_toggle_needs_csrf(env):
    client, key, *_ = env
    push(client, key, [{"din": "DIN-0002", "section": "142(1)"}])
    login(client)
    assert client.post("/notices/1/responded", data={"csrf": "x"}).status_code == 400
    page = client.get("/").text
    csrf = page.split('name="csrf" value="')[1].split('"')[0]
    client.post("/notices/1/responded", data={"csrf": csrf, "back": "/"})
    assert "DIN-0002" not in client.get("/?view=open").text
    assert "DIN-0002" in client.get("/?view=responded").text
