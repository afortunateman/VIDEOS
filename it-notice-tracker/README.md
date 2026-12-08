# IT Notice Tracker

Tracks Income-tax e-Filing portal notices for all of a CA firm's clients, the same way Jamku does it:

```
 Office PC (Windows)                                   Cloud
 ┌───────────────────────────────┐   notices only     ┌──────────────────────────────┐
 │ Local Helper (tray app)       │ ─────────────────▶ │ Dashboard + API (FastAPI)     │
 │  • drives Edge with Playwright│   HTTPS + API key  │  • notices by DIN (upsert)    │
 │  • logs in with PAN+password  │                    │  • PDFs, clients, sync log    │
 │  • reads e-Proceedings/       │                    │  • daily summary email        │
 │    Worklist JSON + page text  │                    │  • selector fixes + updates   │
 │  • passwords in Windows       │ ◀───────────────── │    pushed to every helper     │
 │    Credential Manager         │   which PDFs needed└──────────────────────────────┘
 └───────────────────────────────┘
```

The browser runs on the office PC, on the office internet connection. Portal passwords **never leave
that PC**: the server only receives PAN, client name and the notice details.

![Dashboard](docs/dashboard.png)

## Try it on your Windows PC (about 10 minutes)

1. **Get the helper.** On GitHub, open the repo's **Actions** tab → **IT Notice Helper (Windows build)** → the latest
   green run → download **ITNoticeHelper-windows** under *Artifacts*. Unzip it to get `ITNoticeHelper.exe`.
   Every push rebuilds it automatically. Windows may warn that the file is unsigned: click **More info → Run anyway**.
2. **Start the dashboard on the same PC.** Install Python from python.org (tick *Add python.exe to PATH*),
   download this repo (*Code → Download ZIP*), and double-click `it-notice-tracker\server\start_local.bat`.
   The first time, it asks for your firm name, email and a password, then prints an **API key**.
   The dashboard opens at http://localhost:8000.
3. **Connect the helper.** Run `ITNoticeHelper.exe`. In the window that opens, enter server address
   `http://localhost:8000` and paste the API key → **Save & test**.
4. **Add one client** (your own PAN is a good first test), select it and click **Sync selected (show browser)**.
   Watch Edge log in. Notices appear on the dashboard.

To check that the helper can start Edge, open Command Prompt in the folder and run
`ITNoticeHelper.exe selftest`. If the first real sync doesn't find your notices, see
[When the portal changes](#3-when-the-portal-changes).

Once you're happy, host the dashboard somewhere permanent (section 1) so the daily email works when your PC is off.

## What's here

| Folder | What it is |
|---|---|
| `server/` | FastAPI dashboard and API. SQLite by default, PostgreSQL via `DATABASE_URL`. Multi-firm. |
| `helper/` | The Local Helper: Python + Playwright, packaged as one `ITNoticeHelper.exe` with PyInstaller. |
| `helper/tests/mock_portal.py` | A stand-in for the e-Filing portal so the whole loop can be tested without the real site. |

## 1. Run the server

```bash
cd server
pip install -r requirements.txt
cp .env.example .env            # fill SECRET_KEY, PUBLIC_URL, SMTP_*
uvicorn app.main:app --port 8000
python -m app.cli create-firm "Sharma & Associates" ca@example.com 'a-strong-password'
```

`create-firm` prints the helper **API key** (shown once). Set `ALLOW_SIGNUP=1` instead to let firms sign up
at `/signup` themselves (SaaS mode).

Deploy anywhere that runs a container (`server/Dockerfile`): Render, Railway, Fly.io, a ₹500/month VPS.
Mount `/data` as a persistent volume (SQLite DB + PDFs), or point `DATABASE_URL` at Neon/Supabase Postgres.

**Daily email:** the server sends it at `DIGEST_TIME_IST` (default 08:00) through any SMTP service
(Resend, Amazon SES, Zoho, Gmail app password). It lists notices first seen in the last 24 h, notices due
in the next 7 days, overdue notices, clients that need a manual login, and clients that haven't synced for 2 days.
It goes out at most once per firm per day and is skipped when there is nothing to report. To use an external cron
instead, set `DIGEST_TIME_IST=` and run `python -m app.cli send-digests`.

### API used by the helper

| Call | Purpose |
|---|---|
| `POST /api/v1/sync` | One client's result: `{client:{pan,name}, status, error, notices:[{din, section, proceeding, assessment_year, issue_date, due_date, ...}]}`. Upserts on (firm, DIN). Returns `new_dins` and `need_pdf`. |
| `POST /api/v1/notices/pdf` | Multipart `din` + `file`: attach the notice PDF. |
| `GET /api/v1/helper/config` | Latest helper version, download URL, SHA-256, and selector overrides. |
| `GET /api/v1/ping` | Checks the key. |

All of them take `Authorization: Bearer <api key>`.

## 2. Build and install the helper (Windows)

On any Windows PC with Python 3.11+:

```bat
cd helper
build_exe.bat
```

This makes `dist\ITNoticeHelper.exe`. It doesn't bundle a browser: it drives the Microsoft Edge that ships
with Windows (Chrome as a fallback), so the .exe stays small and the browser looks like a normal user's.

On each office PC:

1. Run `ITNoticeHelper.exe`. A blue **IT** tray icon appears and the setup window opens.
2. Paste the server address and API key → **Save & test**.
3. Add clients (PAN, name, e-Filing password) or **Import CSV** with columns `pan,name,password`
   (then delete the CSV).
4. Tick **Start with Windows** (registers a Task Scheduler "at logon" task).

From then on it syncs at the times you set (default 10:00 and 16:00). If the PC was off at a sync time, it
catches up within a couple of minutes of being switched on. Tray menu: **Sync now**, **Sync now (show browser)**,
**Open dashboard**, **Clients & settings**, **Start with Windows**, **Quit**.

The command line works too (handy for testing):

```bat
ITNoticeHelper.exe setup --server https://notices.yourfirm.in
ITNoticeHelper.exe add-client ABCDE1234F --name "Ravi Kumar"
ITNoticeHelper.exe sync --show-browser --debug
```

### What one sync does, per client

1. Opens a fresh browser profile and goes to the login page. Fills in the PAN, ticks the secure-access
   message checkbox, enters the password (typed at human speed), and clicks "Login Here" if the portal says
   the account is logged in elsewhere.
2. **OTP / e-Verify / captcha:** in a scheduled (hidden) run, the client is marked
   **Manual login required** on the dashboard and in the email, and the run moves on.
   With **Sync now (show browser)**, it waits up to 5 minutes for someone to finish the login by hand.
   Wrong password, locked account and unregistered PAN are reported as **Login failed** with the reason.
3. Opens *Pending Actions → e-Proceedings* (and each *View Notices* drill-down) and *Worklist*. It records every
   JSON response the portal's Angular app loads and pulls out anything that looks like a notice (a DIN plus a
   section, date or notice field), whatever the field names are. It also reads DINs from the visible page text as
   a fallback. Results are merged by DIN.
4. Sends the notices to the server, which replies with the DINs that still have no PDF. The helper fetches only
   those, using the logged-in session (a direct link if the JSON has one, otherwise by clicking the notice's
   View/Download button), and uploads them.
5. Logs out and waits 8–20 s before the next client.

### Saved sessions

`reuse_sessions` (in `%APPDATA%\ITNoticeHelper\config.json`) saves each client's cookies, encrypted with Windows DPAPI,
and tries them before logging in again. **It's off by default**, for two reasons: portal sessions expire after a short
idle time, so a twice-a-day sync rarely finds a live one; and leaving sessions open makes staff see the
"already logged in" dialog when they log in to that client themselves. Turn it on if you sync often.

## 3. When the portal changes

The portal will change its pages. All selectors are in one table, `DEFAULT_SELECTORS` in `helper/itnh/portal.py`.
To fix a breakage **without rebuilding or reinstalling**:

1. On one PC run `ITNoticeHelper.exe sync --pan <PAN> --show-browser --debug`. Every JSON response and a
   screenshot of any failure are saved to `%APPDATA%\ITNoticeHelper\debug\` (these contain client data, so
   delete them afterwards).
2. Write only the keys you need to change into a JSON file, e.g.
   `{"password_input": ["#newPasswordId"], "logged_in_url_contains": "dashboard"}`.
3. Put it on the server and set `HELPER_SELECTORS_FILE=/path/to/file.json`. Every helper picks it up at its next sync.
   (Or drop it on one PC as `%APPDATA%\ITNoticeHelper\selectors.json`.)

For code changes, publish a new .exe somewhere downloadable and set `HELPER_LATEST_VERSION`, `HELPER_DOWNLOAD_URL`
and `HELPER_SHA256` (which `build_exe.bat` prints). Helpers download it, check the SHA-256, swap the file and restart.
Bump `__version__` in `helper/itnh/__init__.py` for each release.

## Tests

```bash
pip install -r helper/requirements-dev.txt
cd server && python -m pytest -q          # API, upsert, tenant isolation, CSRF, digest
cd ../helper && python -m pytest -q       # extractor, scheduler, and the full end-to-end run
```

The end-to-end test starts the real server and the mock portal, and runs the helper in a real Chromium against them.
It covers three clients: one normal login (two notices; one PDF fetched from a link, one by clicking a button), one
OTP account (→ manual login required) and one wrong password (→ login failed). Set `ITNH_CHROMIUM_PATH` if your
Chromium is somewhere other than `/opt/pw-browsers/chromium`.

## Before you roll this out to other firms

* **Check against the real portal first.** The mock portal follows the real login flow, but the selectors and
  e-Proceedings JSON have not been tested against the live site. Expect to tune `DEFAULT_SELECTORS` during your
  first `--show-browser --debug` runs.
* **Captchas are solved by a person, not a solving service.** Automatically getting past the portal's captcha or OTP
  would defeat a security control on a government system, so the helper doesn't do it.
* **Code-sign the .exe.** Unsigned PyInstaller builds often trip Windows Defender / SmartScreen.
* **Client consent and the portal's terms.** You are storing clients' e-Filing passwords and logging in for them.
  Get written consent, keep the PC locked down, and keep sync frequency modest (twice a day is plenty).
  For clients who prefer it, the portal's Authorised Representative route avoids holding their password.
* The server stores notice PDFs, which contain taxpayer data. Use HTTPS (`COOKIE_SECURE=1`), back up `/data`,
  and limit who can reach the box.
