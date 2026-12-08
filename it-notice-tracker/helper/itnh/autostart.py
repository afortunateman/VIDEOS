"""Start the helper (tray mode) when the user logs on to Windows, via Task Scheduler."""
from __future__ import annotations

import subprocess
import sys

TASK = "ITNoticeHelper"


def _command() -> str:
    if getattr(sys, "frozen", False):
        return f'"{sys.executable}" tray'
    pyw = sys.executable.replace("python.exe", "pythonw.exe")
    return f'"{pyw}" -m itnh tray'


def install() -> str:
    if sys.platform != "win32":
        return "Autostart is only set up on Windows. On other systems add `python -m itnh tray` to your login items."
    r = subprocess.run(["schtasks", "/Create", "/F", "/SC", "ONLOGON", "/TN", TASK, "/TR", _command(),
                        "/RL", "LIMITED", "/DELAY", "0001:00"], capture_output=True, text=True)
    return r.stdout.strip() or r.stderr.strip()


def uninstall() -> str:
    if sys.platform != "win32":
        return "Nothing to remove."
    r = subprocess.run(["schtasks", "/Delete", "/F", "/TN", TASK], capture_output=True, text=True)
    return r.stdout.strip() or r.stderr.strip()


def installed() -> bool:
    if sys.platform != "win32":
        return False
    return subprocess.run(["schtasks", "/Query", "/TN", TASK], capture_output=True).returncode == 0
