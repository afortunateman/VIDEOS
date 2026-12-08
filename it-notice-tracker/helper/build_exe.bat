@echo off
REM Build ITNoticeHelper.exe on a Windows machine with Python 3.11+ installed.
REM The helper drives the Microsoft Edge that ships with Windows, so no browser is bundled (small .exe).
python -m venv .venv || goto :err
call .venv\Scripts\activate || goto :err
pip install -r requirements.txt pyinstaller || goto :err
pyinstaller --noconfirm --onefile --windowed --name ITNoticeHelper ^
  --collect-submodules keyring.backends ^
  --hidden-import pystray._win32 ^
  run_helper.py || goto :err
echo.
echo Built dist\ITNoticeHelper.exe
certutil -hashfile dist\ITNoticeHelper.exe SHA256
echo (Put that SHA256 in HELPER_SHA256 on the server when you publish this build for auto-update.)
exit /b 0
:err
echo Build failed
exit /b 1
