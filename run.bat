@echo off
title AI Smart Healthcare Assistant
echo ===================================================
echo   Starting AI Smart Healthcare Assistant...
echo ===================================================
cd /d "%~dp0"
if not exist venv (
    echo Error: Virtual environment (venv) not found.
    echo Please ensure the project setup is complete.
    pause
    exit /b
)
call venv\Scripts\activate.bat
streamlit run app.py --server.port 8515
pause
