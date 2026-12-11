@echo off
cd /d "%~dp0\.."
python tools\daily_health_check.py --sync-github
echo.
echo Done! Press any key to close...
pause >nul
