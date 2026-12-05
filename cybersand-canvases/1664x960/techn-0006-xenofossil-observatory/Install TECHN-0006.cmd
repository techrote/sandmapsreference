@echo off
setlocal
set "FILE=setup-techn-0006-xenofossil-observatory.json"
set "DEST=%APPDATA%\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench"
if not exist "%~dp0%FILE%" (
  echo Map file missing. Extract the whole map ZIP first.
  pause
  exit /b 1
)
if not exist "%DEST%" mkdir "%DEST%"
if exist "%DEST%\%FILE%" (
  echo A copy already exists; nothing was overwritten.
  echo Back up or rename the existing copy if you want to replace it.
  pause
  exit /b 1
)
copy "%~dp0%FILE%" "%DEST%\%FILE%" >nul
if errorlevel 1 (
  echo Installation failed. See README.md for manual instructions.
  pause
  exit /b 1
)
echo Installed TECHN-0006.
echo Open Workbench, enter techn-0006-xenofossil-observatory as the setup name, then click Load.
pause
