@echo off
chcp 65001 >nul
rem 12/1 one-time: finish the rejected GitHub save (keep both PCs files on conflict)
cd /d "%~dp0"
set GIT_EDITOR=true
git pull --rebase -X theirs
if not errorlevel 1 goto push
set N=0
:again
set /a N+=1
git add -A
git -c core.editor=true rebase --continue
if not errorlevel 1 goto push
if %N% LSS 6 goto again
echo.
echo [FAIL] conflict still left. Do not close - tell Claude.
git status
pause
exit /b
:push
git push
echo.
git log --oneline -3
echo.
echo [OK] GitHub save done.
pause
