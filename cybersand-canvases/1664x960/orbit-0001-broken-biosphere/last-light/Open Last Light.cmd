@echo off
setlocal DisableDelayedExpansion
set "KIT=%~1"
if not defined KIT if exist "%~dp0Godot_v4.7-stable_win64_console.exe" set "KIT=%~dp0"
if not defined KIT (
  echo Paste the extracted Strata 004 evaluator folder and press Enter.
  set /p "KIT=Evaluator folder: "
)
if not defined KIT goto bad
set "KIT=%KIT:"=%"
if not exist "%KIT%\Open Workbench.cmd" goto bad
if not exist "%KIT%\Godot_v4.7-stable_win64_console.exe" goto bad
if not exist "%KIT%\evaluation-manifest.json" goto bad
findstr /I /C:"3af38ea9635445c4e415fef8acd688859fd26649" "%KIT%\evaluation-manifest.json" >nul
if errorlevel 1 goto bad
if not exist "%~dp0setup-orbit-0001-biosphere-last-light.json" goto bad
pushd "%KIT%" || goto bad
set "KIT=%CD%"
set "APPDATA=%KIT%\userdata\roaming"
set "LOCALAPPDATA=%KIT%\userdata\local"
set "XDG_DATA_HOME=%APPDATA%"
set "CYBERSAND_SOURCE_REVISION=3af38ea9635445c4e415fef8acd688859fd26649"
set "SAVE=setup-orbit-0001-biosphere-last-light.json"
set "DEST=%APPDATA%\Godot\app_userdata\Cyber Sand Reference Sandbox\workbench"
if not exist "%DEST%" mkdir "%DEST%"
if not exist "%DEST%" goto stop_kit
if not exist "%DEST%\%SAVE%" goto put
fc /b "%~dp0%SAVE%" "%DEST%\%SAVE%" >nul
if not errorlevel 1 goto import
echo A different save with this name already exists. It was not overwritten.
echo Back it up before reinstalling, or use Load inside Workbench to open your existing save.
goto stop_kit
:put
copy /b "%~dp0%SAVE%" "%DEST%\%SAVE%" >nul
if errorlevel 1 goto stop_kit
:import
echo Preparing project scripts and native extensions...
"%KIT%\Godot_v4.7-stable_win64_console.exe" --headless --audio-driver Dummy --path "%KIT%\godot" --editor --import
if errorlevel 1 goto stop_kit
if not exist "%KIT%\godot\.godot\extension_list.cfg" goto stop_kit
"%KIT%\Godot_v4.7-stable_win64_console.exe" --path "%KIT%\godot" --rendering-method gl_compatibility --rendering-driver opengl3 --script "%~dp0launch-biosphere.gd" -- --workbench
set "CODE=%ERRORLEVEL%"
popd
if "%CODE%"=="0" exit /b 0
goto stop
:stop_kit
popd
:stop
echo Biosphere did not start. See the earlier message for details.
pause
exit /b 1
:bad
echo Choose the complete extracted Strata 004 evaluator at revision 3af38ea9.
echo Extract the entire Biosphere ZIP before running this launcher. See README.md.
pause
exit /b 1
