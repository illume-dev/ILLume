@echo off
echo Starting AI Analytics Platform...
echo.

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Starting Analytics Engine on port 5000...
start "Analytics Engine" python analytics_api.py

echo.
echo Waiting for Analytics Engine to start...
timeout /t 5 /nobreak > nul

echo.
echo Starting React Development Server...
npm start

pause