@echo off
setlocal DisableDelayedExpansion
set "KIT=%~1"
if not defined KIT if exist "%~dp0Godot_v4.7-stable_win64_console.exe" set "KIT=%~dp0"
if not defined KIT (
  echo Paste the path to the extracted matching evaluator folder and press Enter.
  set /p "KIT=Evaluator folder: "
)
if not defined KIT goto bad
set "KIT=%KIT:"=%"
if not exist "%KIT%\Godot_v4.7-stable_win64_console.exe" goto bad
if not exist "%KIT%\godot\scripts\depth\workbench_layer_document.gd" goto bad
call "%~dp0Install Xenofossil maps.cmd" --quiet
if errorlevel 1 goto stop
pushd "%KIT%"
"%KIT%\Godot_v4.7-stable_win64_console.exe" --path "%KIT%\godot" --rendering-method gl_compatibility --rendering-driver opengl3 --script "%~dp0launch-xenofossil.gd" -- --workbench
set "CODE=%ERRORLEVEL%"
popd
if "%CODE%"=="0" exit /b 0
:stop
echo Xenofossil did not start. See the load error above.
pause
exit /b 1
:bad
echo Pick the extracted STRATA evaluator folder containing Open Workbench.cmd, Godot and godot\.
echo For a build without STRATA, use the techn-0006-compatible named setup.
pause
exit /b 1
