"""Drives the Income-tax e-Filing portal in a real browser on the office PC.

Selectors are best guesses for the current portal and are kept in one table. They can be
overridden without a rebuild: from selectors.json in the helper's folder, or pushed by the
server (/api/v1/helper/config). Run `itnh sync --show-browser --debug` to watch a run and save
every JSON response the portal sends when something needs re-tuning.
"""
from __future__ import annotations

import copy
import json
import logging
import random
import re
import time
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlparse

from . import extract
from .config import app_dir

log = logging.getLogger("portal")

DEFAULT_SELECTORS: dict = {
    "login_route": "#/login",
    "user_id_input": ["#panAdhaarUserId", "input[name='panAdhaarUserId']", "input[formcontrolname='userId']",
                      "input[placeholder*='PAN' i]"],
    "continue_button": ["button:has-text('Continue')", "button.large-button-primary"],
    "secure_access_checkbox": ["#passwordCheckBox", "label[for='passwordCheckBox']",
                               "mat-checkbox:has-text('secure access')", "input[type='checkbox']"],
    "password_input": ["#loginPasswordField", "input[type='password']"],
    "login_here_button": ["button:has-text('Login Here')", "button:has-text('Login here')"],
    "logged_in_markers": ["text=/Pending Actions/i", "text=/Log\\s?out/i"],
    "logged_in_url_contains": "dashboard",
    "otp_markers": ["input[id*='otp' i]", "input[formcontrolname*='otp' i]", "text=/Enter (the )?OTP/i",
                    "text=/Aadhaar OTP/i", "text=/e-Verify|Generate EVC/i"],
    "captcha_markers": ["img[src*='captcha' i]", "input[id*='captcha' i]", "text=/enter.*captcha/i"],
    "error_markers": {
        "Wrong password": "text=/invalid password|incorrect password|password (is )?incorrect/i",
        "Account locked": "text=/account (is |has been )?locked|temporarily locked/i",
        "PAN not registered": "text=/does not exist|not registered|invalid (user ?id|pan)/i",
    },
    "notice_pages": [
        {"name": "e_proceedings", "menu": ["text=/^\\s*Pending Actions\\s*$/i", "text=/^\\s*e-Proceedings\\s*$/i"],
         "route": "#/dashboard/eproceeding",
         "expand": ["button:has-text('View Notices')", "a:has-text('View Notices')"]},
        {"name": "worklist", "menu": ["text=/^\\s*Pending Actions\\s*$/i", "text=/^\\s*Worklist\\s*$/i"],
         "route": "#/dashboard/worklist", "expand": []},
    ],
    "back_button": ["button:has-text('Back')", "a:has-text('Back')"],
    "notice_container": ["mat-card", "tr", "[class*='card' i]", "[class*='notice' i]", "li"],
    "pdf_button": ["a:has-text('View Notice')", "button:has-text('View Notice')", "a:has-text('Download')",
                   "button:has-text('Download')", "[title*='download' i]", "a[href$='.pdf' i]"],
    "logout": ["text=/^\\s*Log\\s?out\\s*$/i"],
    "profile_menu": ["#profileMenu", "button[aria-label*='profile' i]"],
}


def merged_selectors(remote: dict | None = None) -> dict:
    sel = copy.deepcopy(DEFAULT_SELECTORS)
    for src in (app_dir() / "selectors.json", app_dir() / "selectors.remote.json"):
        if src.exists():
            try:
                sel.update(json.loads(src.read_text()))
            except Exception:
                log.warning("ignoring bad %s", src)
    if remote:
        sel.update(remote)
    return sel


@dataclass
class ClientResult:
    pan: str
    status: str = "error"   # ok | login_failed | manual_login_required | error
    error: str = ""
    notices: list[dict] = field(default_factory=list)
    pdfs: dict = field(default_factory=dict)  # DIN -> PDF bytes


class Capture:
    """Keeps JSON and PDF responses that come from the portal's own host."""

    def __init__(self, host: str, debug_dir=None):
        self.host = host
        self.json: list[tuple[str, object]] = []
        self.pdfs: list[tuple[str, bytes]] = []
        self.debug_dir = debug_dir

    def on_response(self, response) -> None:
        try:
            if urlparse(response.url).hostname != self.host:
                return
            ctype = (response.headers.get("content-type") or "").lower()
            if "json" in ctype:
                body = response.json()
                self.json.append((response.url, body))
                if self.debug_dir:
                    n = len(self.json)
                    (self.debug_dir / f"{n:03d}.json").write_text(
                        json.dumps({"url": response.url, "body": body}, indent=1, default=str)[:2_000_000])
            elif "pdf" in ctype or response.url.lower().endswith(".pdf"):
                data = response.body()
                if data.startswith(b"%PDF"):
                    self.pdfs.append((response.url, data))
        except Exception:  # redirects, aborted requests, non-JSON bodies
            pass


class Portal:
    def __init__(self, browser, portal_url: str, selectors: dict, interactive: bool = False,
                 debug: bool = False, notify=None):
        self.browser = browser
        self.portal_url = portal_url if portal_url.endswith("/") else portal_url + "/"
        self.host = urlparse(self.portal_url).hostname
        self.sel = selectors
        self.interactive = interactive
        self.debug = debug
        self.notify = notify or (lambda msg: None)

    # ------------------------------------------------------------------ small helpers
    def _visible(self, page, selectors, timeout_ms: int = 0):
        """First visible element among candidate selectors, polling up to timeout_ms."""
        if isinstance(selectors, str):
            selectors = [selectors]
        deadline = time.monotonic() + timeout_ms / 1000
        while True:
            for s in selectors:
                try:
                    loc = page.locator(s).first
                    if loc.is_visible():
                        return loc
                except Exception:
                    continue
            if time.monotonic() >= deadline:
                return None
            page.wait_for_timeout(250)

    def _settle(self, page, ms: int = 1500) -> None:
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        page.wait_for_timeout(ms + random.randint(0, 600))

    def _human_type(self, loc, text: str) -> None:
        loc.click()
        loc.fill("")
        loc.press_sequentially(text, delay=random.randint(40, 90))

    def _logged_in(self, page) -> bool:
        if self.sel["logged_in_url_contains"] and self.sel["logged_in_url_contains"] in page.url:
            return self._visible(page, self.sel["logged_in_markers"]) is not None
        return False

    def _login_problem(self, page) -> tuple[str, str] | None:
        for msg, s in self.sel["error_markers"].items():
            if self._visible(page, s):
                return "login_failed", msg
        if self._visible(page, self.sel["otp_markers"]):
            return "manual_login_required", "Portal asked for an OTP / e-Verify (higher security login)"
        if self._visible(page, self.sel["captcha_markers"]):
            return "manual_login_required", "Portal showed a captcha"
        return None

    # ------------------------------------------------------------------ login
    def login(self, page, pan: str, password: str) -> tuple[str, str]:
        page.goto(urljoin(self.portal_url, self.sel["login_route"]), wait_until="domcontentloaded")
        self._settle(page, 800)
        if self._logged_in(page):
            return "ok", ""
        user = self._visible(page, self.sel["user_id_input"], 30000)
        if not user:
            return "error", "Login page did not load (user ID box not found)"
        self._human_type(user, pan)
        self._visible(page, self.sel["continue_button"], 5000).click()

        pwd = None
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline and not pwd:
            pwd = self._visible(page, self.sel["password_input"])
            if not pwd:
                problem = self._login_problem(page)
                if problem:
                    return self._maybe_wait_for_human(page, *problem)
                page.wait_for_timeout(400)
        if not pwd:
            return "error", "Password step did not appear"

        box = self._visible(page, self.sel["secure_access_checkbox"], 3000)
        if box:
            try:
                if not box.is_checked():
                    box.check()
            except Exception:
                box.click()
        self._human_type(pwd, password)
        page.wait_for_timeout(random.randint(300, 700))
        self._visible(page, self.sel["continue_button"], 5000).click()

        deadline = time.monotonic() + 45
        while time.monotonic() < deadline:
            if self._logged_in(page):
                return "ok", ""
            dual = self._visible(page, self.sel["login_here_button"])
            if dual:  # "You are already logged in elsewhere" dialog
                dual.click()
                self._settle(page, 500)
                continue
            problem = self._login_problem(page)
            if problem:
                return self._maybe_wait_for_human(page, *problem)
            page.wait_for_timeout(500)
        return "error", "Did not reach the dashboard after entering the password"

    def _maybe_wait_for_human(self, page, status: str, msg: str) -> tuple[str, str]:
        if status != "manual_login_required" or not self.interactive:
            return status, msg
        self.notify(f"{msg}. Please finish logging in in the browser window (5 minutes).")
        deadline = time.monotonic() + 300
        while time.monotonic() < deadline:
            if self._logged_in(page):
                return "ok", ""
            page.wait_for_timeout(1000)
        return status, msg + " (not completed in time)"

    def logout(self, page) -> None:
        try:
            btn = self._visible(page, self.sel["logout"])
            if not btn:
                menu = self._visible(page, self.sel["profile_menu"])
                if menu:
                    menu.click()
                    btn = self._visible(page, self.sel["logout"], 3000)
            if btn:
                btn.click()
                self._settle(page, 500)
        except Exception:
            pass

    # ------------------------------------------------------------------ notice pages
    def _open_notice_page(self, page, spec: dict) -> bool:
        clicked = True
        for step in spec.get("menu", []):
            loc = self._visible(page, step, 8000)
            if not loc:
                clicked = False
                break
            loc.click()
            page.wait_for_timeout(500)
        if not clicked and spec.get("route"):
            page.goto(urljoin(self.portal_url, spec["route"]), wait_until="domcontentloaded")
        self._settle(page)
        return self._logged_in(page) or self.sel["logged_in_url_contains"] in page.url

    def visit_notice_pages(self, page, on_view) -> None:
        """Open each notice screen (and each 'View Notices' drill-down) and call on_view(page) there."""
        dashboard = page.url
        for spec in self.sel["notice_pages"]:
            try:
                if not self._open_notice_page(page, spec):
                    continue
                on_view(page)
                expand = spec.get("expand") or []
                n = 0
                for s in expand:
                    n = page.locator(s).count()
                    if n:
                        break
                for i in range(min(n, 60)):
                    btns = page.locator(s)
                    if btns.count() <= i:
                        break
                    btns.nth(i).click()
                    self._settle(page, 800)
                    on_view(page)
                    back = self._visible(page, self.sel["back_button"])
                    if back:
                        back.click()
                    else:
                        page.go_back()
                    self._settle(page, 500)
            except Exception as e:
                log.warning("notice page %s failed: %s", spec.get("name"), e)
            finally:
                try:
                    page.goto(dashboard, wait_until="domcontentloaded")
                    self._settle(page, 300)
                except Exception:
                    pass

    def try_download_pdf(self, page, capture: Capture, notice: dict) -> bytes | None:
        """Get the notice PDF using the logged-in session: direct URL first, else click its button."""
        if notice.get("pdf_url"):
            try:
                r = page.context.request.get(urljoin(self.portal_url, notice["pdf_url"]))
                if r.ok and r.body().startswith(b"%PDF"):
                    return r.body()
            except Exception:
                pass
        din = notice["din"]
        for container in self.sel["notice_container"]:
            boxes = page.locator(container).filter(has_text=din)
            if not boxes.count():
                continue
            box = boxes.last  # innermost match
            for s in self.sel["pdf_button"]:
                btn = box.locator(s).first
                if not btn.count() or not btn.is_visible():
                    continue
                before = len(capture.pdfs)
                pages_before = list(page.context.pages)
                try:
                    with page.expect_download(timeout=20000) as dl:
                        btn.click()
                    path = dl.value.path()
                    data = open(path, "rb").read()
                    if data.startswith(b"%PDF"):
                        return data
                except Exception:
                    page.wait_for_timeout(1500)
                    if len(capture.pdfs) > before:  # opened inline instead of downloading
                        return capture.pdfs[-1][1]
                finally:
                    # close only tabs this click opened (PDF viewers); don't wait on them: on Windows Edge a
                    # waiting close() of a download tab can hang forever
                    for p in page.context.pages:
                        if p not in pages_before and p != page:
                            try:
                                p.close(run_before_unload=True)
                            except Exception:
                                pass
            return None
        return None

    # ------------------------------------------------------------------ one client end to end
    def sync_client(self, pan: str, password: str, saved_session: dict | None, upload=None,
                    keep_session: bool = False) -> tuple[ClientResult, dict | None]:
        """Log in, read notices, call upload(notices) -> list of DINs that still need a PDF,
        then fetch those PDFs. Returns (result, storage_state_to_save_or_None)."""
        result = ClientResult(pan=pan)
        debug_dir = None
        if self.debug:
            debug_dir = app_dir() / "debug" / pan / time.strftime("%Y%m%d-%H%M%S")
            debug_dir.mkdir(parents=True, exist_ok=True)
        capture = Capture(self.host, debug_dir)
        context = self.browser.new_context(storage_state=saved_session, accept_downloads=True,
                                           locale="en-IN", timezone_id="Asia/Kolkata",
                                           viewport={"width": 1366, "height": 850})
        context.set_default_timeout(30000)
        page = context.new_page()
        page.on("response", capture.on_response)
        state = None
        try:
            result.status, result.error = self.login(page, pan, password)
            if result.status != "ok":
                if debug_dir:
                    page.screenshot(path=str(debug_dir / "login_problem.png"))
                return result, None
            self._settle(page)
            texts: list[str] = []
            self.visit_notice_pages(page, lambda p: texts.append(p.inner_text("body")))

            records = []
            for url, body in capture.json:
                records += extract.from_json(body, source="api")
            for t in texts:
                records += extract.from_text(t)
            result.notices = extract.merge(records)

            if upload:
                need_pdf = set(upload(result))
                wanted = {n["din"]: n for n in result.notices if n["din"] in need_pdf}
                if wanted:
                    got: dict[str, bytes] = {}

                    def grab(p):
                        for din, n in wanted.items():
                            if din not in got and (n.get("pdf_url") or din in p.inner_text("body")):
                                data = self.try_download_pdf(p, capture, n)
                                if data:
                                    got[din] = data
                    # notices with direct links need no navigation
                    grab(page)
                    if len(got) < len(wanted):
                        self.visit_notice_pages(page, grab)
                    result.pdfs = got
            if keep_session:
                state = context.storage_state()
            else:
                self.logout(page)
            return result, state
        except Exception as e:
            log.exception("sync failed for %s", pan)
            result.status, result.error = "error", f"{type(e).__name__}: {e}"[:500]
            if debug_dir:
                try:
                    page.screenshot(path=str(debug_dir / "error.png"))
                except Exception:
                    pass
            return result, None
        finally:
            context.close()
