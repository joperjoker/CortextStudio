@echo off
TITLE Antigravity Dashboard Launcher

echo.
echo =======================================================
echo     Launching Antigravity Analytics Dashboard...
echo     (Including AI OS Tabular DB, Event Broker,
echo      Hermes Gateway, and Knowledge Optimizer)
echo =======================================================
echo.

:: Ensure we are in the workspace directory
cd /d "%~dp0"

:: Activate virtual environment if present
if exist ".venv\Scripts\activate.bat" (
    call .\.venv\Scripts\activate.bat
)

:: Launch the python orchestrator (manages observers, dependencies, and servers)
python src\dashboard\launcher.py

pause
