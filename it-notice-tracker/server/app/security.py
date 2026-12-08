"""Password hashing, API keys and signed session cookies (stdlib only)."""
import base64
import hashlib
import hmac
import json
import secrets
import time

from . import config


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    dk = hashlib.scrypt(password.encode(), salt=salt, n=2 ** 14, r=8, p=1, dklen=32)
    return "scrypt$" + base64.b64encode(salt).decode() + "$" + base64.b64encode(dk).decode()


def verify_password(password: str, stored: str) -> bool:
    try:
        _, salt_b64, dk_b64 = stored.split("$")
        dk = hashlib.scrypt(password.encode(), salt=base64.b64decode(salt_b64), n=2 ** 14, r=8, p=1, dklen=32)
        return hmac.compare_digest(dk, base64.b64decode(dk_b64))
    except Exception:
        return False


def new_api_key() -> str:
    return "itn_" + secrets.token_urlsafe(32)


def hash_api_key(key: str) -> str:
    return hashlib.sha256(key.encode()).hexdigest()


SESSION_COOKIE = "itn_session"
SESSION_MAX_AGE = 14 * 24 * 3600


def _sign(payload: bytes) -> str:
    return hmac.new(config.SECRET_KEY.encode(), payload, hashlib.sha256).hexdigest()


def make_session(firm_id: int) -> str:
    payload = base64.urlsafe_b64encode(json.dumps({"f": firm_id, "t": int(time.time())}).encode())
    return payload.decode() + "." + _sign(payload)


def read_session(cookie: str | None) -> int | None:
    if not cookie or "." not in cookie:
        return None
    payload, sig = cookie.rsplit(".", 1)
    if not hmac.compare_digest(sig, _sign(payload.encode())):
        return None
    try:
        data = json.loads(base64.urlsafe_b64decode(payload.encode()))
    except Exception:
        return None
    if time.time() - data.get("t", 0) > SESSION_MAX_AGE:
        return None
    return int(data["f"])
