@echo off
setlocal
set "DEST=%APPDATA%\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench"
if not exist "%DEST%" mkdir "%DEST%"
if not exist "%DEST%" goto fail
call :install setup-techn-0006-strata.json
if errorlevel 1 goto fail
call :install setup-techn-0006-compatible.json
if errorlevel 1 goto fail
echo Installed both Xenofossil variants. No different file was overwritten.
if /i not "%~1"=="--quiet" pause
exit /b 0
:install
if not exist "%~dp0workbench-saves\%~1" (
  echo Missing %~1. Extract the entire ZIP first.
  exit /b 1
)
if exist "%DEST%\%~1" (
  fc /b "%~dp0workbench-saves\%~1" "%DEST%\%~1" >nul
  if not errorlevel 1 exit /b 0
  echo Existing %~1 differs. Rename or back it up before reinstalling.
  exit /b 1
)
copy /b "%~dp0workbench-saves\%~1" "%DEST%\%~1" >nul
exit /b %errorlevel%
:fail
echo Installation stopped. See START HERE.md for the manual install path.
if /i not "%~1"=="--quiet" pause
exit /b 1
