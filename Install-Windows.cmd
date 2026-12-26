@echo off
setlocal
set "dest=%USERPROFILE%\.agents\skills\astra-autoroute"
if exist "%dest%" (
  echo An installation already exists. No files were changed.
  pause
  exit /b 1
)
if not exist "%~dp0skills\astra-autoroute\SKILL.md" (
  echo Extract the complete release ZIP first.
  pause
  exit /b 1
)
xcopy "%~dp0skills\astra-autoroute" "%dest%\" /E /I /Q /H
if errorlevel 1 (
  echo Installation did not complete. Review the destination.
  pause
  exit /b 1
)
echo Installed Astra AutoRoute. Start a new Codex chat and use $astra-autoroute.
pause
