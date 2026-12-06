@echo off
title PharmaBot
cd /d "%~dp0"
echo.
echo   Starting PharmaBot...
echo.
where py >nul 2>nul
if %errorlevel%==0 (
  py run.py
  goto done
)
where python >nul 2>nul
if %errorlevel%==0 (
  python run.py
  goto done
)
echo   Python was not found on this computer.
echo   Install Python 3.8 or newer from https://www.python.org/downloads/
echo   and tick "Add Python to PATH" during installation, then run this file again.
:done
echo.
pause
