#!/bin/bash
set -e

# Antigravity Dashboard Launcher for macOS / Linux

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

echo "======================================================="
echo "    Launching Antigravity Analytics Dashboard..."
echo "======================================================="

# Activate virtual environment if present
if [ -f ".venv/bin/activate" ]; then
    source .venv/bin/activate
fi

# Launch the python orchestrator
python3 src/dashboard/launcher.py
