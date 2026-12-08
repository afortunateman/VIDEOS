"""Command line. Double-clicking the .exe with no arguments opens the tray app."""
from __future__ import annotations

import argparse
import getpass
import logging
import os
import sys

from . import __version__, autostart, secrets
from .config import Client, Settings, app_dir, load_clients, normalise_pan, save_clients


def _fix_windowed_streams() -> None:
    """The .exe is built --windowed (no console flash for the tray app), so stdout/stderr are None.
    When started from a Command Prompt, attach to it so CLI output shows; otherwise discard output."""
    if sys.stdout is not None and sys.stderr is not None:
        return
    attached = False
    if sys.platform == "win32":
        import ctypes
        attached = bool(ctypes.windll.kernel32.AttachConsole(-1))  # ATTACH_PARENT_PROCESS
    if attached:
        sys.stdout = open("CONOUT$", "w", buffering=1, encoding="utf-8", errors="replace")
        sys.stderr = sys.stdout
        sys.stdin = open("CONIN$", "r")
        print()
    else:
        sys.stdout = sys.stderr = open(os.devnull, "w")


def main(argv: list[str] | None = None) -> int:
    _fix_windowed_streams()
    p = argparse.ArgumentParser(prog="itnh", description="IT Notice Helper " + __version__)
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("setup", help="connect to your dashboard")
    s.add_argument("--server", required=True); s.add_argument("--api-key")
    s.add_argument("--portal-url", help="override the e-Filing portal address (testing)")
    a = sub.add_parser("add-client"); a.add_argument("pan"); a.add_argument("--name", default="")
    a.add_argument("--password", help="omit to be prompted (safer)")
    r = sub.add_parser("remove-client"); r.add_argument("pan")
    sub.add_parser("list-clients")
    i = sub.add_parser("import-csv", help="CSV with columns pan,name,password"); i.add_argument("path")
    y = sub.add_parser("sync", help="sync now")
    y.add_argument("--pan"); y.add_argument("--show-browser", action="store_true")
    y.add_argument("--debug", action="store_true", help="save portal JSON + screenshots in the helper folder")
    sub.add_parser("tray"); sub.add_parser("gui")
    sub.add_parser("selftest", help="check that a browser can be started (exit code 0 = ok)")
    au = sub.add_parser("autostart"); au.add_argument("state", choices=["on", "off"])
    args = p.parse_args(argv)

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s",
                        handlers=[logging.FileHandler(app_dir() / "helper.log", encoding="utf-8"),
                                  logging.StreamHandler(sys.stderr)])

    if args.cmd is None:
        args.cmd = "tray" if getattr(sys, "frozen", False) else None
        if args.cmd is None:
            p.print_help(); return 1

    if args.cmd == "setup":
        st = Settings.load()
        st.server_url = args.server.rstrip("/")
        if args.portal_url:
            st.portal_url = args.portal_url
        st.save()
        secrets.set_secret("api_key", args.api_key or getpass.getpass("API key from the dashboard: "))
        from .uploader import Server
        print("Connected to:", Server(st.server_url).ping()["firm"])
    elif args.cmd == "add-client":
        pan = normalise_pan(args.pan)
        pwd = args.password or getpass.getpass(f"e-Filing password for {pan}: ")
        save_clients([c for c in load_clients() if c.pan != pan] + [Client(pan, args.name)])
        secrets.set_password(pan, pwd)
        print("Saved", pan)
    elif args.cmd == "remove-client":
        pan = normalise_pan(args.pan)
        save_clients([c for c in load_clients() if c.pan != pan])
        secrets.delete_password(pan); secrets.clear_session(pan)
        print("Removed", pan)
    elif args.cmd == "list-clients":
        for c in load_clients():
            print(f"{c.pan}  {'on ' if c.enabled else 'off'}  {'pwd' if secrets.get_password(c.pan) else '---'}  {c.name}")
    elif args.cmd == "import-csv":
        from .gui import import_clients_csv
        added, bad = import_clients_csv(args.path)
        print(f"Imported {added}. Skipped: {bad or 'none'}. Delete the CSV now, it has plain-text passwords.")
    elif args.cmd == "sync":
        from . import updater
        from .runner import run_sync
        from .uploader import Server
        st = Settings.load()
        msg = updater.apply_remote_config(Server(st.server_url).helper_config())
        if msg:
            print(msg)
        summary = run_sync(st, only_pan=args.pan and normalise_pan(args.pan), show_browser=args.show_browser,
                           debug=args.debug, progress=print)
        return 0 if not summary["failed"] else 2
    elif args.cmd == "tray":
        from .tray import main as tray_main
        tray_main()
    elif args.cmd == "gui":
        from .gui import main as gui_main
        gui_main()
    elif args.cmd == "selftest":
        from playwright.sync_api import sync_playwright
        from .runner import launch_browser
        with sync_playwright() as pw:
            browser = launch_browser(pw, Settings.load(), headless=True)
            page = browser.new_page()
            page.set_content("<h1 id=x>ok</h1>")
            ok = page.inner_text("#x") == "ok"
            print("Browser:", browser.browser_type.name, browser.version, "OK" if ok else "FAILED")
            browser.close()
        (app_dir() / "selftest.txt").write_text("ok" if ok else "failed")
        return 0 if ok else 1
    elif args.cmd == "autostart":
        print(autostart.install() if args.state == "on" else autostart.uninstall())
    return 0
