@echo off
setlocal enabledelayedexpansion

echo ==============================================================================
echo   CORTEX STUDIO - HASSLE-FREE 1-CLICK AUTOMATED INSTALLER
echo ==============================================================================

:: 1. Check Python installation
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python 3.10+ is not installed or not in your PATH.
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/7] Python installation detected: 
python --version

:: 2. Create virtual environment if missing
if not exist ".venv" (
    echo [2/7] Creating Python virtual environment (.venv)...
    python -m venv .venv
) else (
    echo [2/7] Virtual environment (.venv) already exists.
)

:: Set python path to dedicated virtual environment binary
set "VENV_PYTHON=.venv\Scripts\python.exe"
if not exist "%VENV_PYTHON%" set "VENV_PYTHON=python"

:: 3. Install dependencies
echo [3/7] Installing core dependencies from requirements.txt...
"%VENV_PYTHON%" -m pip install --upgrade pip --quiet
"%VENV_PYTHON%" -m pip install -r requirements.txt --quiet

:: 4. Auto-Provision Ollama Local LLM Engine
echo [4/7] Auto-checking Ollama Engine...
ollama --version >nul 2>&1
if %errorlevel% equ 0 (
    echo       [OK] Ollama binary is installed and ready.
) else (
    echo       [AUTO-INSTALL] Ollama missing from PATH. Launching automatic setup...
    "%VENV_PYTHON%" scripts\download_installers.py --ollama
)

:: 5. Auto-Provision Docker & Vector Database
echo [5/7] Auto-checking Docker & SeekDB Container Engine...
docker --version >nul 2>&1
if %errorlevel% equ 0 (
    echo       [OK] Docker engine is installed and ready.
) else (
    echo       [AUTO-INSTALL] Docker missing. Launching automatic setup...
    "%VENV_PYTHON%" scripts\download_installers.py --docker
)

:: 6. Auto-Provision Hermes Agent Framework
echo [6/7] Auto-checking Hermes Agent Framework...
wsl /home/eugene_teo/.local/bin/hermes --version >nul 2>&1
if %errorlevel% equ 0 (
    echo       [OK] Hermes Agent framework detected in WSL2.
) else (
    echo       [AUTO-INSTALL] Provisioning Hermes Agent framework...
    "%VENV_PYTHON%" scripts\download_installers.py --hermes
)

:: 7. Setup Configuration File & Engine Synchronization
if not exist ".env" (
    echo [7/7] Initializing default .env configuration file...
    copy .env.example .env >nul
    echo       [OK] Created default .env configuration.
) else (
    echo [7/7] Configuration file .env is ready.
)

:: Run Verification Benchmarks
echo.
echo Running automatic system verification flywheel...
if exist "tests\evals\run_evals.py" (
    "%VENV_PYTHON%" tests\evals\run_evals.py
)

echo.
echo ==============================================================================
echo   🎉 HASSLE-FREE INSTALLATION & PROVISIONING COMPLETE!
echo   
echo   To launch the Web Command Center & Configuration Dashboard:
echo      1. Double-click: start_dashboard.bat
echo      2. Open Browser: http://127.0.0.1:8000
echo ==============================================================================
pause
