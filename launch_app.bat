@echo off
title Visual Progress Bar Desktop
cls

echo ===================================================
echo     CHRONOBAR DESKTOP - PORTABLE WINDOWS HUD
echo ===================================================
echo.
echo Launching ChronoBar Desktop in Standalone App Mode...
echo.

set "HTML_PATH=%~dp0index.html"

:: Try launching with Microsoft Edge in standalone app mode
start "" msedge --app="file:///%HTML_PATH:\=/%" --window-size=1280,800

if %errorlevel% neq 0 (
    echo Microsoft Edge not found, attempting Chrome...
    start "" chrome --app="file:///%HTML_PATH:\=/%" --window-size=1280,800
)

echo App launched successfully!
exit
