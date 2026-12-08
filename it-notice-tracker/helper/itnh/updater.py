"""Self-update for the packaged .exe: the server says which version is current and where to get it."""
from __future__ import annotations

import hashlib
import json
import logging
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import httpx

from . import __version__
from .config import app_dir

log = logging.getLogger("updater")


def _v(s: str) -> tuple:
    return tuple(int(x) for x in s.split(".") if x.isdigit())


def apply_remote_config(cfg: dict) -> str | None:
    """Store pushed selector overrides; start an update if a newer helper is published.
    Returns a message for the user, or None."""
    sel = cfg.get("selectors")
    path = app_dir() / "selectors.remote.json"
    if sel:
        path.write_text(json.dumps(sel, indent=2))
    elif path.exists():
        path.unlink()

    latest, url, sha = cfg.get("latest_version") or "", cfg.get("download_url") or "", cfg.get("sha256") or ""
    if not latest or not url or _v(latest) <= _v(__version__):
        return None
    if not getattr(sys, "frozen", False):
        return f"Helper {latest} is available (running from source, not auto-updating)"
    if not sha:
        return "Update available but the server gave no checksum; not installing it"
    return _download_and_swap(url, sha.lower(), latest)


def _download_and_swap(url: str, sha: str, latest: str) -> str:
    exe = Path(sys.executable)
    tmp = exe.with_suffix(".new.exe")
    h = hashlib.sha256()
    with httpx.stream("GET", url, follow_redirects=True, timeout=300) as r:
        r.raise_for_status()
        with open(tmp, "wb") as f:
            for chunk in r.iter_bytes():
                h.update(chunk)
                f.write(chunk)
    if h.hexdigest() != sha:
        tmp.unlink(missing_ok=True)
        return "Downloaded update failed its checksum; not installing it"
    # The running .exe cannot overwrite itself on Windows: a small script waits for us to exit, swaps, restarts.
    bat = Path(tempfile.gettempdir()) / "itnh_update.bat"
    bat.write_text(
        "@echo off\r\n"
        f"for /l %%i in (1,1,30) do (move /y \"{tmp}\" \"{exe}\" >nul 2>&1 && goto ok & timeout /t 1 >nul)\r\n"
        "exit /b 1\r\n:ok\r\n"
        f"start \"\" \"{exe}\" tray\r\n")
    subprocess.Popen(["cmd", "/c", str(bat)], creationflags=0x08000000)  # CREATE_NO_WINDOW
    log.info("updating to %s", latest)
    os._exit(0)
