@echo off
chcp 65001 >nul
rem 12/1 Claude runs the cut shorts without the Enter prompt (KBO_YES=1)
cd /d "%~dp0..\.."
set SYS=
for /f "delims=" %%D in ('dir /b /ad') do if exist "%%D\run_daily.py" set SYS=%%D
cd /d "%SYS%"
set KBO_YES=1
python -X utf8 tools\long_build.py --cuts %*
pause
