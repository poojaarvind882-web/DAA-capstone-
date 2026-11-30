@echo off
echo ======================================================================
echo    K.R. MANGALAM UNIVERSITY - DESIGN ^& ANALYSIS OF ALGORITHMS (ETCCDA302)
echo          MINI-COURIER PLANNER - INTERACTIVE BROWSER LAUNCHER
echo          Author: Shivam Kumar Roy ^| Faculty: Dr. Shweta Agarwal
echo ======================================================================
echo.
echo [1] Launching Interactive Browser Dashboard...
echo [2] If server does not start, opening web_dashboard.html directly in browser...
echo.

start "" "web_dashboard.html"
python server.py
if errorlevel 1 (
    echo.
    echo Server closed.
)
pause
