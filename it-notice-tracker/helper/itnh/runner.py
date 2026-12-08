"""One sync run: every enabled client, one at a time, in a fresh browser context each."""
from __future__ import annotations

import logging
import os
import random
import sys
import time
from datetime import datetime

from . import secrets
from .config import Settings, app_dir, load_clients, load_state, save_state
from .portal import Portal, merged_selectors
from .uploader import Server, ServerError

log = logging.getLogger("runner")


class AlreadyRunning(RuntimeError):
    pass


class RunLock:
    """Stops two syncs (tray schedule + 'Sync now') from running at once."""

    def __init__(self):
        self.path = app_dir() / "sync.lock"

    def __enter__(self):
        if self.path.exists() and time.time() - self.path.stat().st_mtime < 3 * 3600:
            raise AlreadyRunning("A sync is already running")
        self.path.write_text(str(os.getpid()))
        return self

    def __exit__(self, *exc):
        self.path.unlink(missing_ok=True)


def launch_browser(pw, settings: Settings, headless: bool):
    channels = [settings.browser_channel] if settings.browser_channel else []
    channels += [c for c in ("msedge", "chrome") if c not in channels] if sys.platform == "win32" else []
    exe = os.environ.get("ITNH_CHROMIUM_PATH")  # dev/testing: explicit browser binary
    if exe:
        return pw.chromium.launch(executable_path=exe, headless=headless)
    for ch in channels:
        try:
            return pw.chromium.launch(channel=ch, headless=headless,
                                      args=["--disable-blink-features=AutomationControlled"])
        except Exception as e:
            log.info("browser channel %s unavailable: %s", ch, e)
    return pw.chromium.launch(headless=headless)  # bundled Chromium, if installed


def run_sync(settings: Settings | None = None, only_pan: str | None = None, show_browser: bool = False,
             debug: bool = False, notify=None, progress=None) -> dict:
    """Returns a summary dict. notify(msg) shows a desktop notification; progress(msg) for status text."""
    from playwright.sync_api import sync_playwright

    settings = settings or Settings.load()
    notify = notify or (lambda m: None)
    progress = progress or (lambda m: log.info(m))
    server = Server(settings.server_url)
    remote_selectors = None
    try:
        remote_selectors = server.helper_config().get("selectors") or None
    except ServerError:
        raise  # bad key / server down: stop before logging into anything
    except Exception as e:
        log.warning("could not fetch helper config: %s", e)

    clients = [c for c in load_clients() if c.enabled and (not only_pan or c.pan == only_pan)]
    summary = {"started": datetime.now().isoformat(timespec="seconds"), "ok": 0, "failed": [], "new": 0}
    if not clients:
        progress("No clients to sync. Add clients first.")
        return summary

    with RunLock(), sync_playwright() as pw:
        browser = launch_browser(pw, settings, headless=settings.headless and not show_browser)
        portal = Portal(browser, settings.portal_url, merged_selectors(remote_selectors),
                        interactive=show_browser, debug=debug or settings.debug_capture, notify=notify)
        try:
            for i, client in enumerate(clients):
                if i:
                    time.sleep(random.uniform(*settings.pause_between_clients_s))
                progress(f"[{i + 1}/{len(clients)}] {client.name or client.pan}")
                password = secrets.get_password(client.pan)
                if not password:
                    server.sync(client.pan, client.name, "login_failed", [], "No password saved in the helper")
                    summary["failed"].append((client.pan, "no password saved"))
                    continue
                saved = secrets.load_session(client.pan) if settings.reuse_sessions else None

                def upload(result, client=client):
                    resp = server.sync(client.pan, client.name, result.status, result.notices, result.error)
                    summary["new"] += len(resp.get("new_dins", []))
                    return resp.get("need_pdf", []) if settings.download_pdfs else []

                result, state = portal.sync_client(client.pan, password, saved, upload=upload,
                                                   keep_session=settings.reuse_sessions)
                if result.status == "ok":
                    summary["ok"] += 1
                    for din, data in result.pdfs.items():
                        try:
                            server.upload_pdf(din, data)
                        except ServerError as e:
                            log.warning("pdf upload failed for %s: %s", din, e)
                    progress(f"    {len(result.notices)} notice(s), {len(result.pdfs)} PDF(s)")
                else:
                    # tell the dashboard so it can show "manual login required" etc.
                    server.sync(client.pan, client.name, result.status, [], result.error)
                    summary["failed"].append((client.pan, result.error))
                    progress(f"    {result.status}: {result.error}")
                    if saved:
                        secrets.clear_session(client.pan)
                if state:
                    secrets.save_session(client.pan, state)
        finally:
            browser.close()

    state = load_state()
    state["last_run"] = summary
    state["last_run_at"] = time.time()
    save_state(state)
    msg = f"Notice sync done: {summary['ok']} ok, {len(summary['failed'])} need attention, {summary['new']} new notice(s)"
    notify(msg)
    progress(msg)
    return summary
