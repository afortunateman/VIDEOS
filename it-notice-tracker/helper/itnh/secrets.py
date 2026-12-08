"""Secret storage.

* Portal passwords and the server API key -> Windows Credential Manager via `keyring`.
* Saved browser sessions (cookies) -> files encrypted with Windows DPAPI, so only this Windows
  user on this PC can read them.

For development on Linux/macOS without a keyring backend set ITNH_INSECURE_FILE_SECRETS=1 to keep
secrets in a plain file (never do this on a real office PC).
"""
from __future__ import annotations

import ctypes
import json
import os
import sys

from .config import app_dir

SERVICE = "ITNoticeHelper"
_INSECURE = os.environ.get("ITNH_INSECURE_FILE_SECRETS") == "1"


def _file_store() -> dict:
    p = app_dir() / "INSECURE_secrets.json"
    return json.loads(p.read_text()) if p.exists() else {}


def _file_save(d: dict) -> None:
    (app_dir() / "INSECURE_secrets.json").write_text(json.dumps(d))


def set_secret(name: str, value: str) -> None:
    if _INSECURE:
        d = _file_store(); d[name] = value; _file_save(d); return
    import keyring
    keyring.set_password(SERVICE, name, value)


def get_secret(name: str) -> str | None:
    if _INSECURE:
        return _file_store().get(name)
    import keyring
    return keyring.get_password(SERVICE, name)


def delete_secret(name: str) -> None:
    if _INSECURE:
        d = _file_store(); d.pop(name, None); _file_save(d); return
    import keyring
    try:
        keyring.delete_password(SERVICE, name)
    except keyring.errors.PasswordDeleteError:
        pass


def set_password(pan: str, password: str) -> None:
    set_secret(f"pan:{pan}", password)


def get_password(pan: str) -> str | None:
    return get_secret(f"pan:{pan}")


def delete_password(pan: str) -> None:
    delete_secret(f"pan:{pan}")


# ----------------------------------------------------------------- DPAPI for session files
if sys.platform == "win32":
    from ctypes import wintypes

    class _BLOB(ctypes.Structure):
        _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]

    def _blob(data: bytes) -> _BLOB:
        buf = ctypes.create_string_buffer(data, len(data))
        return _BLOB(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))

    def _crypt(fn, data: bytes) -> bytes:
        out = _BLOB()
        if not fn(ctypes.byref(_blob(data)), None, None, None, None, 0, ctypes.byref(out)):
            raise ctypes.WinError()
        try:
            return ctypes.string_at(out.pbData, out.cbData)
        finally:
            ctypes.windll.kernel32.LocalFree(out.pbData)

    def protect(data: bytes) -> bytes:
        return _crypt(ctypes.windll.crypt32.CryptProtectData, data)

    def unprotect(data: bytes) -> bytes:
        return _crypt(ctypes.windll.crypt32.CryptUnprotectData, data)
else:  # dev machines only
    def protect(data: bytes) -> bytes:
        return data

    def unprotect(data: bytes) -> bytes:
        return data


def _session_path(pan: str):
    d = app_dir() / "sessions"
    d.mkdir(exist_ok=True)
    return d / f"{pan}.bin"


def save_session(pan: str, storage_state: dict) -> None:
    _session_path(pan).write_bytes(protect(json.dumps(storage_state).encode()))


def load_session(pan: str) -> dict | None:
    p = _session_path(pan)
    if not p.exists():
        return None
    try:
        return json.loads(unprotect(p.read_bytes()))
    except Exception:
        p.unlink(missing_ok=True)
        return None


def clear_session(pan: str) -> None:
    _session_path(pan).unlink(missing_ok=True)
