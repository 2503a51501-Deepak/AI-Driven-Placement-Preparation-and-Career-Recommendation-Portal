@echo off
echo ======================================================================
echo  LAUNCHING COMPLETE AI PLACEMENT PORTAL (FULL STACK)
echo ======================================================================
echo Starting Backend Server on http://127.0.0.1:8000 ...
start "Placement Portal Backend" cmd /k "cd /d "%~dp0backend" && python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload"

echo Starting Frontend Server on http://localhost:5173 ...
start "Placement Portal Frontend" cmd /k "cd /d "%~dp0frontend" && npm run dev"

echo.
echo ======================================================================
echo  SYSTEM LAUNCHED!
echo  Backend API Docs: http://127.0.0.1:8000/docs
echo  Frontend Web App: http://localhost:5173
echo ======================================================================
pause
