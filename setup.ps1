# Singapore Career Pulse - UV Setup Script (Windows PowerShell)
# This script automates the setup process using UV

$ErrorActionPreference = "Stop"

Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "  Singapore Career Pulse - Setup Script" -ForegroundColor Cyan
Write-Host "  Using UV for fast dependency management" -ForegroundColor Cyan
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host ""

# Check if UV is installed
try {
    $uvVersion = uv --version
    Write-Host "✅ UV is already installed: $uvVersion" -ForegroundColor Green
    Write-Host ""
} catch {
    Write-Host "❌ UV is not installed." -ForegroundColor Red
    Write-Host ""
    Write-Host "Installing UV..." -ForegroundColor Yellow

    try {
        # Install UV using the official installer
        irm https://astral.sh/uv/install.ps1 | iex

        Write-Host "✅ UV installed successfully!" -ForegroundColor Green
        Write-Host ""
    } catch {
        Write-Host "❌ Failed to install UV automatically" -ForegroundColor Red
        Write-Host ""
        Write-Host "Please install UV manually:" -ForegroundColor Yellow
        Write-Host "  pip install uv" -ForegroundColor Yellow
        Write-Host "Or visit: https://docs.astral.sh/uv/" -ForegroundColor Yellow
        exit 1
    }
}

# Sync dependencies
Write-Host "📦 Installing dependencies with UV..." -ForegroundColor Yellow
try {
    uv sync

    Write-Host "✅ Dependencies installed successfully!" -ForegroundColor Green
    Write-Host ""
} catch {
    Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
    exit 1
}

# Check if data file exists
if (-not (Test-Path "data\SGJobData.csv")) {
    Write-Host "⚠️  Warning: data\SGJobData.csv not found" -ForegroundColor Yellow
    Write-Host "   Please make sure the data file is in the data\ directory" -ForegroundColor Yellow
    Write-Host ""
}

Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "  Setup Complete! 🎉" -ForegroundColor Green
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Process the data:" -ForegroundColor White
Write-Host "   uv run python process_data.py" -ForegroundColor Yellow
Write-Host ""
Write-Host "2. Launch the dashboard:" -ForegroundColor White
Write-Host "   uv run streamlit run streamlit_app/app.py" -ForegroundColor Yellow
Write-Host ""
Write-Host "3. Or explore the notebook:" -ForegroundColor White
Write-Host "   uv run jupyter notebook notebooks/01_data_processing_and_eda.ipynb" -ForegroundColor Yellow
Write-Host ""
Write-Host "Tip: You can also activate the virtual environment:" -ForegroundColor White
Write-Host "   .venv\Scripts\activate" -ForegroundColor Yellow
Write-Host ""
Write-Host "==================================================" -ForegroundColor Cyan
