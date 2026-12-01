@echo off
chcp 65001 >nul
cd /d "%~dp0..\.."
set SYS=
for /f "delims=" %%D in ('dir /b /ad') do if exist "%%D\run_daily.py" set SYS=%%D
cd /d "%SYS%"
python -X utf8 tools\voice_only_1012.py
pause
