@echo off
REM Runs the dashboard on this PC at http://localhost:8000 so you can try everything without a server.
REM Needs Python 3.11+ from python.org (tick "Add python.exe to PATH" when installing).
cd /d "%~dp0"
if not exist .venv (
  echo Setting up, first run only...
  python -m venv .venv || goto :nopython
  call .venv\Scripts\activate
  pip install -q -r requirements.txt || goto :err
) else (
  call .venv\Scripts\activate
)
if not exist data mkdir data
if not exist data\secret_key.txt python -c "import secrets;print(secrets.token_urlsafe(48))" > data\secret_key.txt
set /p SECRET_KEY=<data\secret_key.txt
set PUBLIC_URL=http://localhost:8000
if not exist data\notices.db (
  echo.
  echo Create your firm's dashboard account:
  python -m app.cli create-firm || goto :err
  echo.
  echo Copy the API key above into the helper. Press a key to start the dashboard.
  pause >nul
)
echo Dashboard: http://localhost:8000   (keep this window open; Ctrl+C to stop)
start "" http://localhost:8000
uvicorn app.main:app --host 127.0.0.1 --port 8000
exit /b 0
:nopython
echo Python was not found. Install it from https://www.python.org/downloads/ and tick "Add python.exe to PATH".
pause
exit /b 1
:err
echo Something went wrong (see above).
pause
exit /b 1
