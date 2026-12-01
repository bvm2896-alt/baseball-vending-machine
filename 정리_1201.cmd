@echo off
chcp 65001 >nul
rem 12/1 one-time cleanup (run after the shorts build finishes)
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0cleanup_1201.ps1"
echo.
echo Then run gitsave so the other PC also drops the deleted files.
pause
