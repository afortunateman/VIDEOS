"""System-tray app: runs scheduled syncs in the background and offers 'Sync now'."""
from __future__ import annotations

import logging
import subprocess
import sys
import threading
import time
import webbrowser
from datetime import datetime

from . import autostart, schedule, updater
from .config import Settings, load_state
from .runner import AlreadyRunning, run_sync
from .uploader import Server

log = logging.getLogger("tray")


def _icon_image(busy: bool = False):
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((2, 2, 62, 62), radius=12, fill=(180, 83, 9) if busy else (29, 78, 216))  # amber while syncing
    try:
        font = ImageFont.truetype("arialbd.ttf", 28)
    except OSError:
        font = ImageFont.load_default()
    d.text((32, 32), "IT", fill="white", font=font, anchor="mm")
    return img


def open_gui() -> None:
    cmd = [sys.executable, "gui"] if getattr(sys, "frozen", False) else [sys.executable, "-m", "itnh", "gui"]
    subprocess.Popen(cmd)


class TrayApp:
    def __init__(self):
        import pystray
        self.pystray = pystray
        self.busy = threading.Lock()
        self.status = "Idle"
        self.stop = threading.Event()
        self.icon = pystray.Icon("ITNoticeHelper", _icon_image(), "IT Notice Helper", menu=self._menu())

    def _menu(self):
        item, Menu = self.pystray.MenuItem, self.pystray.Menu
        return Menu(
            item(lambda _: self.status, None, enabled=False),
            Menu.SEPARATOR,
            item("Sync now", lambda: self.sync_async(False), default=True),
            item("Sync now (show browser, for OTP/captcha)", lambda: self.sync_async(True)),
            item("Open dashboard", lambda: webbrowser.open(Settings.load().server_url or "about:blank")),
            item("Clients & settings…", open_gui),
            item("Start with Windows", self._toggle_autostart, checked=lambda _: autostart.installed()),
            Menu.SEPARATOR,
            item("Quit", self._quit),
        )

    def notify(self, msg: str) -> None:
        try:
            self.icon.notify(msg, "IT Notice Helper")
        except Exception:
            pass

    def _set_status(self, msg: str) -> None:
        self.status = msg[:120]
        self.icon.title = "IT Notice Helper\n" + self.status[:100]
        self.icon.update_menu()

    def sync_async(self, show_browser: bool) -> None:
        threading.Thread(target=self._sync, args=(show_browser,), daemon=True).start()

    def _sync(self, show_browser: bool) -> None:
        if not self.busy.acquire(blocking=False):
            self.notify("A sync is already running")
            return
        self.icon.icon = _icon_image(busy=True)
        try:
            settings = Settings.load()
            try:
                msg = updater.apply_remote_config(Server(settings.server_url).helper_config())
                if msg:
                    self.notify(msg)
            except Exception as e:
                log.warning("update check failed: %s", e)
            s = run_sync(settings, show_browser=show_browser, notify=self.notify, progress=self._set_status)
            self._set_status(f"Last sync {datetime.now():%d %b %H:%M}: {s['ok']} ok, {len(s['failed'])} need attention")
        except AlreadyRunning:
            self.notify("A sync is already running")
        except Exception as e:
            log.exception("sync failed")
            self._set_status(f"Sync failed: {e}")
            self.notify(f"Sync failed: {e}")
        finally:
            self.icon.icon = _icon_image()
            self.busy.release()

    def _scheduler(self) -> None:
        self.stop.wait(90)  # let the PC finish starting up
        while not self.stop.is_set():
            settings = Settings.load()
            if settings.server_url and schedule.is_due(datetime.now(), settings.sync_times,
                                                       load_state().get("last_run_at")):
                self._sync(False)
            self.stop.wait(60)

    def _toggle_autostart(self, *_):
        self.notify(autostart.uninstall() if autostart.installed() else autostart.install())

    def _quit(self, *_):
        self.stop.set()
        self.icon.stop()

    def run(self) -> None:
        if not Settings.load().server_url:
            open_gui()
        threading.Thread(target=self._scheduler, daemon=True).start()
        self.icon.run()


def main() -> None:
    TrayApp().run()
