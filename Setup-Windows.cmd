@echo off
setlocal
cd /d "%~dp0" || exit /b 1
python -I -B manage.py
set "result=%ERRORLEVEL%"
if not "%result%"=="0" echo Setup requires Python 3.10 or later. For a simple install, use Install-Windows.cmd.
pause
exit /b %result%
