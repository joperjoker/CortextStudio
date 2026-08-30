@echo off
setlocal enabledelayedexpansion

echo ==============================================================================
echo   CORTEX STUDIO - PERSONAL SECOND BRAIN & AGENT WORKBENCH
echo ==============================================================================

:: 1. Check Python installation
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python 3.10+ is not installed or not in your PATH.
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/7] Python installation detected.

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

:: 4. Check Ollama & Local Models
echo [4/7] Inspecting Local LLM & Ollama Engine...
ollama --version >nul 2>&1
if %errorlevel% equ 0 (
    echo       [OK] Ollama binary is installed.
    echo       Installed models:
    ollama list 2>nul || echo       (Ollama background service is offline; start it anytime via Dashboard)
) else (
    echo       [INFO] Ollama not found in PATH.
    set /p INSTALL_OLLAMA="       Would you like to download & launch the Ollama Windows Installer? (Y/N): "
    if /i "!INSTALL_OLLAMA!"=="Y" (
        "%VENV_PYTHON%" scripts\download_installers.py --ollama
    ) else (
        echo       Skipped Ollama installation. You can configure Cloud APIs (Anthropic, OpenAI, Gemini) anytime in the Web Dashboard.
    )
)

:: 5. Check SeekDB & Vector Database
echo [5/7] Inspecting Vector Database & Memory Layer...
docker --version >nul 2>&1
if %errorlevel% equ 0 (
    echo       [OK] Docker detected. SeekDB container can be started via Dashboard GUI.
) else (
    echo       [INFO] Docker not detected. Zero-config Embedded Vector Memory Active.
    set /p INSTALL_DOCKER="       Would you like to download & launch the Docker Desktop Installer? (Y/N): "
    if /i "!INSTALL_DOCKER!"=="Y" (
        "%VENV_PYTHON%" scripts\download_installers.py --docker
    ) else (
        echo       Skipped Docker installation. Transactional vector memory active (memory\factory_vectors.json).
    )
)

:: 6. Setup Configuration File
if not exist ".env" (
    echo [6/7] Initializing default .env configuration...
    copy .env.example .env >nul
    echo       [OK] Created .env template. You can configure API keys in the Web Dashboard.
) else (
    echo [6/7] Configuration file .env is ready.
)

:: 7. Synchronize Hermes Agent Framework
echo [7/7] Synchronizing Hermes Agent Ecosystem (Profiles, Skills, AST Graph & Gateway)...
"%VENV_PYTHON%" src\core\engine\sync_engine.py

:: Run Verification Benchmarks
echo.
echo Running verification benchmark flywheel...
"%VENV_PYTHON%" tests\evals\run_evals.py

echo.
echo ==============================================================================
echo   INSTALLATION & PROVISIONING COMPLETE!
echo   
echo   To launch the Web Command Center & Configuration GUI:
echo      Run: start_dashboard.bat
echo      Open: http://127.0.0.1:8000
echo ==============================================================================
pause
