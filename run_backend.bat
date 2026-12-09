@echo off
echo ======================================================================
echo  STARTING AI PLACEMENT PORTAL BACKEND (FASTAPI)
echo ======================================================================
cd /d "%~dp0backend"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
pause
