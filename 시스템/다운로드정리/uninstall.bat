@echo off
schtasks /delete /tn "YaguDownloadsCleanup" /f
echo.
echo [OK] removed.
pause
