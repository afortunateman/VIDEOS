"""Start the helper (tray mode) when the user logs on to Windows, via Task Scheduler."""
from __future__ import annotations

import subprocess
import sys

TASK = "ITNoticeHelper"
NO_WINDOW = {"creationflags": 0x08000000} if sys.platform == "win32" else {}  # CREATE_NO_WINDOW
_cache: dict = {}


def _command() -> str:
    if getattr(sys, "frozen", False):
        return f'"{sys.executable}" tray'
    pyw = sys.executable.replace("python.exe", "pythonw.exe")
    return f'"{pyw}" -m itnh tray'


def install() -> str:
    _cache.clear()
    if sys.platform != "win32":
        return "Autostart is only set up on Windows. On other systems add `python -m itnh tray` to your login items."
    r = subprocess.run(["schtasks", "/Create", "/F", "/SC", "ONLOGON", "/TN", TASK, "/TR", _command(),
                        "/RL", "LIMITED", "/DELAY", "0001:00"], capture_output=True, text=True, **NO_WINDOW)
    return r.stdout.strip() or r.stderr.strip()


def uninstall() -> str:
    _cache.clear()
    if sys.platform != "win32":
        return "Nothing to remove."
    r = subprocess.run(["schtasks", "/Delete", "/F", "/TN", TASK], capture_output=True, text=True, **NO_WINDOW)
    return r.stdout.strip() or r.stderr.strip()


def installed() -> bool:
    """Cached for 30 s: the tray menu asks every time it is drawn."""
    import time
    if sys.platform != "win32":
        return False
    if time.time() - _cache.get("at", 0) > 30:
        _cache["v"] = subprocess.run(["schtasks", "/Query", "/TN", TASK], capture_output=True, **NO_WINDOW).returncode == 0
        _cache["at"] = time.time()
    return _cache["v"]
