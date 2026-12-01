@echo off
chcp 65001 >nul
rem Build THIS series only (fetch data, wait for its episode, TTS, render)
cd /d "%~dp0.."
set SYS=
for /f "delims=" %%D in ('dir /b /ad') do if exist "%%D\run_daily.py" set SYS=%%D
if "%SYS%"=="" (echo run_daily.py not found & pause & exit /b)
cd /d "%SYS%"
set GITOK=0
if exist ".git" set GITOK=1
if exist "..\.git" set GITOK=1
if "%GITOK%"=="1" (git add -A & git commit -q -m "pc update" & (git pull -q --rebase -X theirs || git rebase --abort) & git push -q)
if exist "sync_assets.py" python -X utf8 sync_assets.py
python -X utf8 run_daily.py --now --no-shutdown  --series analysis %*
pause
