@echo off
setlocal

title GAME CROSS ROAD

cd /d "%~dp0"

echo.
echo Starting GAME CROSS ROAD...
echo.

where python >nul 2>nul

if not errorlevel 1 (
    python "GAME CROSS ROAD.py"
    goto END
)

where py >nul 2>nul

if not errorlevel 1 (
    py -3 "GAME CROSS ROAD.py"
    goto END
)

echo ERROR: Python was not found.
echo.
echo Install Python 3 and make sure it is available in PATH.
echo.

:END
echo.
pause
endlocal