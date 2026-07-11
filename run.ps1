# PowerShell Run Script for AI Smart Healthcare Assistant
Write-Host "===================================================" -ForegroundColor Green
Write-Host "  Starting AI Smart Healthcare Assistant..." -ForegroundColor Green
Write-Host "===================================================" -ForegroundColor Green

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $scriptPath

if (-not (Test-Path "venv")) {
    Write-Error "Virtual environment (venv) not found. Please ensure project setup is complete."
    Read-Host "Press Enter to exit..."
    Exit
}

# Activate virtual environment natively in PowerShell
. venv/Scripts/Activate.ps1

# Start Streamlit application
streamlit run app.py --server.port 8515
Read-Host "Press Enter to exit..."
