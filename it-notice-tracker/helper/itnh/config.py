"""Local settings and client list, kept in %APPDATA%\\ITNoticeHelper (or ~/.itnh elsewhere).

Only PAN + display name live in clients.json. Passwords go to Windows Credential Manager (see secrets.py).
"""
from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

PAN_RE = re.compile(r"^[A-Z]{5}[0-9]{4}[A-Z]$")
DEFAULT_PORTAL = "https://eportal.incometax.gov.in/iec/foservices/"


def app_dir() -> Path:
    override = os.environ.get("ITNH_HOME")
    if override:
        d = Path(override)
    elif sys.platform == "win32":
        d = Path(os.environ.get("APPDATA", Path.home())) / "ITNoticeHelper"
    else:
        d = Path.home() / ".itnh"
    d.mkdir(parents=True, exist_ok=True)
    return d


@dataclass
class Settings:
    server_url: str = ""
    portal_url: str = DEFAULT_PORTAL
    sync_times: list[str] = field(default_factory=lambda: ["10:00", "16:00"])  # local PC time
    browser_channel: str = "msedge"   # use the Edge that ships with Windows; "chrome" or "" (bundled) also work
    headless: bool = True
    pause_between_clients_s: list[int] = field(default_factory=lambda: [8, 20])
    download_pdfs: bool = True
    reuse_sessions: bool = True
    debug_capture: bool = False       # save every JSON response the portal sends, for fixing selectors

    @classmethod
    def load(cls) -> "Settings":
        p = app_dir() / "config.json"
        data = json.loads(p.read_text()) if p.exists() else {}
        known = {k: v for k, v in data.items() if k in cls.__dataclass_fields__}
        return cls(**known)

    def save(self) -> None:
        (app_dir() / "config.json").write_text(json.dumps(asdict(self), indent=2))


@dataclass
class Client:
    pan: str
    name: str = ""
    enabled: bool = True


def load_clients() -> list[Client]:
    p = app_dir() / "clients.json"
    if not p.exists():
        return []
    return [Client(**{k: v for k, v in c.items() if k in Client.__dataclass_fields__}) for c in json.loads(p.read_text())]


def save_clients(clients: list[Client]) -> None:
    clients = sorted(clients, key=lambda c: (c.name.lower(), c.pan))
    (app_dir() / "clients.json").write_text(json.dumps([asdict(c) for c in clients], indent=2))


def normalise_pan(pan: str) -> str:
    pan = pan.strip().upper()
    if not PAN_RE.match(pan):
        raise ValueError(f"'{pan}' is not a valid PAN (format ABCDE1234F)")
    return pan


def load_state() -> dict:
    p = app_dir() / "state.json"
    return json.loads(p.read_text()) if p.exists() else {}


def save_state(state: dict) -> None:
    (app_dir() / "state.json").write_text(json.dumps(state, indent=2))
