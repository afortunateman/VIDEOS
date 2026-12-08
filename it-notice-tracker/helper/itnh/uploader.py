"""Talks to the central dashboard."""
from __future__ import annotations

import httpx

from . import __version__
from .secrets import get_secret


class ServerError(RuntimeError):
    pass


class Server:
    def __init__(self, base_url: str, api_key: str | None = None):
        if not base_url:
            raise ServerError("Server address is not set. Run setup first.")
        key = api_key or get_secret("api_key")
        if not key:
            raise ServerError("API key is not set. Run setup first.")
        self.http = httpx.Client(base_url=base_url.rstrip("/"), timeout=60,
                                 headers={"Authorization": f"Bearer {key}",
                                          "User-Agent": f"ITNoticeHelper/{__version__}"})

    def _check(self, r: httpx.Response) -> dict:
        if r.status_code == 401:
            raise ServerError("The server rejected the API key. Paste the current key from the dashboard.")
        if r.status_code >= 400:
            raise ServerError(f"Server error {r.status_code}: {r.text[:300]}")
        return r.json()

    def ping(self) -> dict:
        return self._check(self.http.get("/api/v1/ping"))

    def helper_config(self) -> dict:
        return self._check(self.http.get("/api/v1/helper/config"))

    def sync(self, pan: str, name: str, status: str, notices: list[dict], error: str = "") -> dict:
        payload = {
            "client": {"pan": pan, "name": name}, "status": status, "error": error[:2000],
            "helper_version": __version__,
            "notices": [{k: v for k, v in n.items() if k != "pdf_url"} for n in notices],
        }
        return self._check(self.http.post("/api/v1/sync", json=payload))

    def upload_pdf(self, din: str, data: bytes) -> None:
        self._check(self.http.post("/api/v1/notices/pdf", data={"din": din},
                                   files={"file": ("notice.pdf", data, "application/pdf")}))
