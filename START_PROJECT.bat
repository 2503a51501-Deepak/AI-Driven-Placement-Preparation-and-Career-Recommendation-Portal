@echo off
title Batch 51 Project - AI Placement Portal
echo ======================================================================
echo   BATCH 51 PROJECT: AI PLACEMENT PORTAL
echo ======================================================================
cd /d "%~dp0"

echo [1/2] Starting Python Backend on http://127.0.0.1:8000 ...
start "Backend (FastAPI)" cmd /k "cd /d "%~dp0backend" && python app.py"

echo [2/2] Starting React Frontend on http://localhost:5173 ...
start "Frontend (React)" cmd /k "cd /d "%~dp0frontend" && npm run dev"

echo.
echo Waiting 3 seconds for servers to initialize...
timeout /t 3 /nobreak >nul

echo Opening AI Placement Portal in your browser...
start http://localhost:5173

echo.
echo ======================================================================
echo   PROJECT IS RUNNING LIVE!
echo   Frontend Web Portal:  http://localhost:5173
echo   Backend API Swagger:  http://127.0.0.1:8000/docs
echo ======================================================================
echo   DEMO TEST ACCOUNTS:
echo   - Student:  student@placement.edu  / Student@123
echo   - Admin:    admin@placement.edu    / Admin@123
echo   - Employer: recruiter@tcs.com      / Employer@123
echo ======================================================================
echo (You can minimize this window. Keep the server windows open while using.)
pause
