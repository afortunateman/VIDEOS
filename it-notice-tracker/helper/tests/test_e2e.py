"""Full loop: helper logs into the mock portal in a real Chromium, pushes to the real server."""
import os
import socket
import sys
import threading
import time
from pathlib import Path

import pytest
import uvicorn

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CHROMIUM = os.environ.get("ITNH_CHROMIUM_PATH", "/opt/pw-browsers/chromium")


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def serve(app, port):
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning"))
    threading.Thread(target=server.run, daemon=True).start()
    for _ in range(100):
        if server.started:
            return server
        time.sleep(0.05)
    raise RuntimeError("server did not start")


HAVE_CHROMIUM = os.path.exists(CHROMIUM)


@pytest.mark.skipif(not HAVE_CHROMIUM and sys.platform != "win32", reason="needs Chromium, or Edge on Windows")
def test_full_sync(tmp_path, monkeypatch):
    monkeypatch.setenv("ITNH_HOME", str(tmp_path / "helper"))
    if HAVE_CHROMIUM:
        monkeypatch.setenv("ITNH_CHROMIUM_PATH", CHROMIUM)
    monkeypatch.setenv("ITN_NO_DEFAULT_APP", "1")
    import itnh.secrets as sec
    monkeypatch.setattr(sec, "_INSECURE", True)

    sys.path.insert(0, str(ROOT / "server"))
    from app import config as server_config
    from app.main import create_app, create_firm
    monkeypatch.setattr(server_config, "PDF_DIR", tmp_path / "pdfs")
    app = create_app(f"sqlite:///{tmp_path}/srv.db", start_scheduler=False)
    _, key = create_firm(app.state.engine, "Test CA", "ca@test.in", "secret123")
    srv_port, portal_port = free_port(), free_port()
    serve(app, srv_port)
    sys.path.insert(0, str(HERE))
    import mock_portal
    serve(mock_portal.app, portal_port)

    from itnh import secrets
    from itnh.config import Client, Settings, save_clients
    from itnh.runner import run_sync
    st = Settings(server_url=f"http://127.0.0.1:{srv_port}", portal_url=f"http://127.0.0.1:{portal_port}/iec/foservices/",
                  browser_channel="" if HAVE_CHROMIUM else "msedge", pause_between_clients_s=[0, 0], reuse_sessions=False)
    st.save()
    secrets.set_secret("api_key", key)
    save_clients([Client("ABCDE1234F", "Ravi Kumar"), Client("OTPPP1234P", "OTP Person"), Client("WRONG1234W", "Bad Pwd")])
    for pan in ("ABCDE1234F", "OTPPP1234P", "WRONG1234W"):
        secrets.set_password(pan, "Right#123")

    summary = run_sync(st, progress=print)
    assert summary["ok"] == 1 and summary["new"] == 2, summary

    from sqlalchemy import select
    from app.db import clients, notices
    with app.state.engine.connect() as c:
        ns = {r["din"]: r for r in c.execute(select(notices)).mappings()}
        cs = {r["pan"]: r for r in c.execute(select(clients)).mappings()}
    a = ns["ITBA/AST/S/143(2)/2025-26/1081234567(1)"]
    b = ns["ITBA/AST/F/142(1)/2025-26/1089999999(1)"]
    assert a["section"] == "143(2)" and str(a["due_date"]) == "2026-01-01" and a["assessment_year"] == "2024-25"
    assert a["proceeding"].startswith("Assessment Proceedings") and str(a["issue_date"]) == "2025-11-15"
    assert str(b["due_date"]) == "2025-12-20"
    assert a["pdf_path"] and b["pdf_path"], "both PDFs fetched (one by click, one by direct URL)"
    assert (tmp_path / "pdfs" / a["pdf_path"]).read_bytes().startswith(b"%PDF")
    assert cs["OTPPP1234P"]["last_status"] == "manual_login_required"
    assert cs["WRONG1234W"]["last_status"] == "login_failed" and "Wrong password" in cs["WRONG1234W"]["last_error"]
    assert cs["ABCDE1234F"]["last_status"] == "ok"

    # second run: nothing new, no PDF re-download
    summary = run_sync(st, only_pan="ABCDE1234F", progress=print)
    assert summary["ok"] == 1 and summary["new"] == 0
