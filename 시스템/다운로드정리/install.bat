@echo off
schtasks /create /tn "YaguDownloadsCleanup" /sc minute /mo 5 /tr "wscript.exe \"%~dp0run_hidden.vbs\"" /f
if errorlevel 1 (
  echo.
  echo [FAIL] registration failed. Send this window to Claude.
) else (
  echo.
  echo [OK] registered. Runs every 5 minutes in the background. You can close this window.
  wscript.exe "%~dp0run_hidden.vbs"
)
pause
