@echo off
setlocal
cd /d "%~dp0" || exit /b 1
python -I -B manage.py remove
set "result=%ERRORLEVEL%"
pause
exit /b %result%
